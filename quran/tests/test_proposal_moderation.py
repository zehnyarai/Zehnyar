import os
import sqlite3
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from fastapi import HTTPException
from pydantic import ValidationError

import main


class ProposalModerationTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = str(Path(self.temp_dir.name) / "proposals.sqlite3")
        self.previous_db = os.environ.get("ZEHNYAR_DB_PATH")
        self.previous_token = os.environ.get("ZEHNYAR_ADMIN_TOKEN")
        os.environ["ZEHNYAR_DB_PATH"] = self.db_path
        os.environ["ZEHNYAR_ADMIN_TOKEN"] = "unit-test-admin-token"

    def tearDown(self):
        if self.previous_db is None:
            os.environ.pop("ZEHNYAR_DB_PATH", None)
        else:
            os.environ["ZEHNYAR_DB_PATH"] = self.previous_db
        if self.previous_token is None:
            os.environ.pop("ZEHNYAR_ADMIN_TOKEN", None)
        else:
            os.environ["ZEHNYAR_ADMIN_TOKEN"] = self.previous_token
        self.temp_dir.cleanup()

    def test_proposals_require_admin_review_before_publication_and_can_be_edited_or_deleted(self):
        proposal = main.VerseProposalCreate(
            verse_id="1:1",
            kind="notes",
            claim="الله نامِ آفریننده و پروردگارِ مهربانی است.",
            witness="الله",
        )
        created = main.submit_verse_proposal(proposal)
        self.assertEqual(created["status"], "pending")
        self.assertEqual(main.public_verse_proposals()["proposals"], [])

        with self.assertRaises(HTTPException) as denied:
            main.admin_verse_proposals(authorization="Bearer wrong-token")
        self.assertEqual(denied.exception.status_code, 401)

        auth = "Bearer unit-test-admin-token"
        pending = main.admin_verse_proposals(authorization=auth)["proposals"]
        self.assertEqual(len(pending), 1)
        proposal_id = pending[0]["id"]
        revised = main.VerseProposalModeration(
            claim="الله در آغازِ این آیه به‌عنوان نامِ پروردگار آمده است.",
            witness="الله",
            status="approved",
        )
        updated = main.moderate_verse_proposal(proposal_id, revised, authorization=auth)
        self.assertEqual(updated["proposal"]["status"], "approved")
        self.assertEqual(len(main.public_verse_proposals()["proposals"]), 1)

        main.delete_verse_proposal(proposal_id, authorization=auth)
        self.assertEqual(main.public_verse_proposals()["proposals"], [])

    def test_admin_routes_fail_closed_without_a_configured_token(self):
        os.environ.pop("ZEHNYAR_ADMIN_TOKEN", None)
        with self.assertRaises(HTTPException) as unavailable:
            main.admin_verse_proposals(authorization=None)
        self.assertEqual(unavailable.exception.status_code, 503)

    def test_research_proposals_are_supported_and_existing_database_is_migrated(self):
        with sqlite3.connect(self.db_path) as connection:
            connection.execute("""CREATE TABLE verse_proposals (
                id TEXT PRIMARY KEY, verse_id TEXT NOT NULL,
                kind TEXT NOT NULL CHECK(kind IN ('notes','messages','principles')),
                claim TEXT NOT NULL, witness TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','approved','rejected')),
                submitted_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )""")
            connection.execute(
                "INSERT INTO verse_proposals (id, verse_id, kind, claim, witness) VALUES (?, ?, ?, ?, ?)",
                ("legacy-1", "1:1", "notes", "یادداشت قدیمی", "الله"),
            )
        with main.proposal_connection():
            pass
        created = main.submit_verse_proposal(main.VerseProposalCreate(
            verse_id="1:1", kind="research",
            claim="پژوهش واژه الرحمن در این آیه و نسبت آن با رحمت",
            witness="الرَّحْمَٰنِ",
            research_field="overview",
        ))
        self.assertEqual(created["status"], "pending")
        with main.proposal_connection() as connection:
            schema = connection.execute("SELECT sql FROM sqlite_master WHERE name='verse_proposals'").fetchone()["sql"]
            rows = connection.execute("SELECT id, kind, deletion_token, research_field FROM verse_proposals ORDER BY id").fetchall()
        self.assertIn("research", schema)
        self.assertIn("research_field", schema)
        self.assertCountEqual([(row["id"], row["kind"]) for row in rows], [("legacy-1", "notes"), (created["id"], "research")])
        self.assertTrue(all(row["deletion_token"] and len(row["deletion_token"]) >= 40 for row in rows))
        self.assertEqual(next(row["research_field"] for row in rows if row["id"] == created["id"]), "overview")

    def test_submission_retention_is_returned_idempotently_and_owner_can_delete_early(self):
        request = main.VerseProposalCreate(
            submission_id="verse-delete-test-0001",
            verse_id="1:1",
            kind="notes",
            claim="الله نامِ آفریننده و پروردگارِ مهربانی است.",
            witness="الله",
            retention_days=90,
        )
        created = main.submit_verse_proposal(request)
        self.assertEqual(created["retention_days"], 90)
        self.assertNotEqual(created["deletion_token"], request.submission_id)
        self.assertGreaterEqual(len(created["deletion_token"]), 40)
        expiry = datetime.strptime(created["expires_at"], "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
        remaining = expiry - datetime.now(timezone.utc)
        self.assertGreater(remaining, timedelta(days=89))
        self.assertLessEqual(remaining, timedelta(days=90))

        retry = main.submit_verse_proposal(main.VerseProposalCreate(
            submission_id=request.submission_id,
            verse_id=request.verse_id,
            kind=request.kind,
            claim=request.claim,
            witness=request.witness,
            retention_days=30,
        ))
        self.assertEqual(retry["id"], created["id"])
        self.assertEqual(retry["retention_days"], 90, "a retry must preserve the original retention choice")
        with self.assertRaises(ValidationError):
            main.VerseProposalCreate(
                verse_id="1:1", kind="notes", claim=request.claim, witness="الله", retention_days=60
            )

        deleted = main.delete_own_verse_proposal(main.SubmissionDeletion(deletion_token=created["deletion_token"]))
        self.assertEqual(deleted.status_code, 204)
        self.assertEqual(main.admin_verse_proposals(authorization="Bearer unit-test-admin-token")["proposals"], [])
        repeated = main.delete_own_verse_proposal(main.SubmissionDeletion(deletion_token=created["deletion_token"]))
        self.assertEqual(repeated.status_code, 204, "deletion should be safe to retry")

    def test_approved_verse_proposals_stop_publishing_and_expire(self):
        created = main.submit_verse_proposal(main.VerseProposalCreate(
            submission_id="verse-expiry-test-0001",
            verse_id="1:1",
            kind="notes",
            claim="الله نامِ آفریننده و پروردگارِ مهربانی است.",
            witness="الله",
            retention_days=30,
        ))
        main.moderate_verse_proposal(
            created["id"],
            main.VerseProposalModeration(
                claim="الله نامِ آفریننده و پروردگارِ مهربانی است.", witness="الله", status="approved"
            ),
            authorization="Bearer unit-test-admin-token",
        )
        with main.proposal_connection() as connection:
            connection.execute("UPDATE verse_proposals SET expires_at=datetime('now', '-1 seconds') WHERE id=?", (created["id"],))
        self.assertEqual(main.public_verse_proposals()["proposals"], [])
        self.assertEqual(main.admin_verse_proposals(authorization="Bearer unit-test-admin-token")["proposals"], [])

    def test_expired_legacy_verse_records_are_migrated_then_purged(self):
        with sqlite3.connect(self.db_path) as connection:
            connection.execute("""CREATE TABLE verse_proposals (
                id TEXT PRIMARY KEY, verse_id TEXT NOT NULL,
                kind TEXT NOT NULL CHECK(kind IN ('notes','messages','principles')),
                claim TEXT NOT NULL, witness TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','approved','rejected')),
                submitted_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )""")
            connection.execute(
                "INSERT INTO verse_proposals (id, verse_id, kind, claim, witness, submitted_at) "
                "VALUES (?, ?, ?, ?, ?, datetime('now', '-60 days'))",
                ("legacy-expired", "1:1", "notes", "یادداشت قدیمی", "الله"),
            )
        with main.proposal_connection() as connection:
            remaining = connection.execute("SELECT COUNT(*) AS count FROM verse_proposals").fetchone()["count"]
            self.assertEqual(remaining, 0)
        with main.proposal_connection() as connection:
            migrated_columns = {row["name"] for row in connection.execute("PRAGMA table_info(verse_proposals)")}
        self.assertTrue({"client_id", "deletion_token", "retention_days", "expires_at"} <= migrated_columns)
        with main.proposal_connection() as connection:
            token = connection.execute("SELECT deletion_token FROM verse_proposals WHERE id='legacy-expired'").fetchone()
        self.assertIsNone(token, "expired legacy rows should be removed even if a deletion token was backfilled")

    def test_proposals_need_an_exact_verse_witness_and_relevant_word_overlap(self):
        with self.assertRaises(HTTPException) as invalid:
            main.submit_verse_proposal(main.VerseProposalCreate(
                verse_id="1:1", kind="messages",
                claim="این ادعای طولانی اما بی‌ارتباط است.", witness="شاهدی بیرون از آیه",
            ))
        self.assertEqual(invalid.exception.status_code, 422)


if __name__ == "__main__":
    unittest.main()
