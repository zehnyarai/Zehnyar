import os
import tempfile
import unittest
from pathlib import Path

from fastapi import HTTPException
from pydantic import ValidationError

import main


class TopicProposalModerationTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.previous_db = os.environ.get("ZEHNYAR_DB_PATH")
        self.previous_token = os.environ.get("ZEHNYAR_ADMIN_TOKEN")
        os.environ["ZEHNYAR_DB_PATH"] = str(Path(self.temp_dir.name) / "proposals.sqlite3")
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

    def test_three_distinct_topics_are_saved_pending_until_admin_approval(self):
        submission = main.TopicProposalCreate(
            submission_id="browser-submission-001",
            topics=[
                "سیاقِ خطابی در سوره‌های مدنی",
                "معناشناسیِ واژگانِ عدالت در قرآن",
                "نقدِ متنِ روایت‌های تفسیریِ منتخب",
            ],
        )
        created = main.submit_topic_proposal(submission)
        self.assertEqual(created["status"], "pending")
        self.assertEqual(main.public_topic_proposals()["proposals"], [])

        auth = "Bearer unit-test-admin-token"
        pending = main.admin_topic_proposals(authorization=auth)["proposals"]
        self.assertEqual(len(pending), 1)
        self.assertEqual(pending[0]["topics"], submission.topics)
        with self.assertRaises(HTTPException) as denied:
            main.admin_topic_proposals(authorization="Bearer wrong-token")
        self.assertEqual(denied.exception.status_code, 401)

        approved = main.moderate_topic_proposal(
            created["id"], main.TopicProposalModeration(status="approved"), authorization=auth
        )
        self.assertEqual(approved["proposal"]["status"], "approved")
        self.assertEqual(main.public_topic_proposals()["proposals"][0]["topics"], submission.topics)

        duplicate_request = main.submit_topic_proposal(submission)
        self.assertEqual(duplicate_request["id"], created["id"], "retrying a client submission must not duplicate it")
        self.assertEqual(len(main.admin_topic_proposals(authorization=auth)["proposals"]), 1)

        main.delete_topic_proposal(created["id"], authorization=auth)
        self.assertEqual(main.public_topic_proposals()["proposals"], [])

    def test_selected_retention_is_idempotent_and_submitter_can_delete_topic_suggestions(self):
        submission_id = "topic-delete-test-0001"
        topics = [
            "سیاقِ خطابی در سوره‌های مدنی",
            "معناشناسیِ واژگانِ عدالت در قرآن",
            "نقدِ متنِ روایت‌های تفسیریِ منتخب",
        ]
        created = main.submit_topic_proposal(main.TopicProposalCreate(
            submission_id=submission_id, topics=topics, retention_days=365
        ))
        self.assertEqual(created["retention_days"], 365)
        self.assertNotEqual(created["deletion_token"], submission_id)
        self.assertGreaterEqual(len(created["deletion_token"]), 40)
        retry = main.submit_topic_proposal(main.TopicProposalCreate(
            submission_id=submission_id, topics=topics, retention_days=30
        ))
        self.assertEqual(retry["id"], created["id"])
        self.assertEqual(retry["retention_days"], 365)

        deleted = main.delete_own_topic_proposal(main.SubmissionDeletion(deletion_token=created["deletion_token"]))
        self.assertEqual(deleted.status_code, 204)
        self.assertEqual(main.admin_topic_proposals(authorization="Bearer unit-test-admin-token")["proposals"], [])
        with self.assertRaises(ValidationError):
            main.TopicProposalCreate(submission_id="topic-delete-test-0002", topics=topics, retention_days=45)

    def test_approved_topic_proposals_expire_and_disappear_from_public_and_admin_lists(self):
        created = main.submit_topic_proposal(main.TopicProposalCreate(
            submission_id="topic-expiry-test-0001",
            topics=[
                "سیاقِ خطابی در سوره‌های مدنی",
                "معناشناسیِ واژگانِ عدالت در قرآن",
                "نقدِ متنِ روایت‌های تفسیریِ منتخب",
            ],
            retention_days=30,
        ))
        main.moderate_topic_proposal(
            created["id"], main.TopicProposalModeration(status="approved"),
            authorization="Bearer unit-test-admin-token",
        )
        with main.proposal_connection() as connection:
            connection.execute("UPDATE topic_proposals SET expires_at=datetime('now', '-1 seconds') WHERE id=?", (created["id"],))
        self.assertEqual(main.public_topic_proposals()["proposals"], [])
        self.assertEqual(main.admin_topic_proposals(authorization="Bearer unit-test-admin-token")["proposals"], [])

    def test_public_and_admin_topic_lists_have_no_fixed_result_ceiling(self):
        with main.proposal_connection() as connection:
            connection.executemany(
                "INSERT INTO topic_proposals (id, client_id, topics_json, status) VALUES (?, ?, ?, 'approved')",
                [
                    (f"proposal-{index:04d}", f"client-{index:04d}", '["عنوان پژوهشی برای سنجشِ سیاق"]')
                    for index in range(1001)
                ],
            )
        public = main.public_topic_proposals()["proposals"]
        admin = main.admin_topic_proposals(authorization="Bearer unit-test-admin-token")["proposals"]
        self.assertEqual(len(public), 1001)
        self.assertEqual(len(admin), 1001)

    def test_submission_requires_three_to_ten_distinct_nontrivial_topics(self):
        with self.assertRaises(ValidationError):
            main.TopicProposalCreate(submission_id="browser-submission-002", topics=["فقط یک عنوان"])
        with self.assertRaises(ValidationError):
            main.TopicProposalCreate(
                submission_id="browser-submission-003",
                topics=["عنوان پژوهشیِ تکراری", "عنوان پژوهشیِ تکراری", "موضوعِ سومِ متفاوت"],
            )
        with self.assertRaises(ValidationError):
            main.TopicProposalCreate(
                submission_id="browser-submission-004",
                topics=["کوتاه", "موضوعِ دومِ معتبر و مستقل", "موضوعِ سومِ معتبر و مستقل"],
            )


if __name__ == "__main__":
    unittest.main()
