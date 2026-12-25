"""Regression checks for the compiled Tawbah notes included in the test APK."""
from __future__ import annotations

import json
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHARD = ROOT / "static" / "verse-study" / "009.json"
EXPECTED_SOURCES = Counter(
    {"mizan": 1, "ar_tusi_tibyan": 1, "tabari": 1, "saadi": 1}
)


class TawbahNotesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.verses = json.loads(SHARD.read_text(encoding="utf-8"))["verses"]

    def test_completed_range_has_four_balanced_cited_notes_per_verse(self) -> None:
        for ayah in range(1, 115):
            verse_id = f"9:{ayah}"
            with self.subTest(verse=verse_id):
                row = self.verses[verse_id]
                self.assertEqual(
                    Counter(note.get("sourceId") for note in row["notes"]),
                    EXPECTED_SOURCES,
                )
                for note in row["notes"]:
                    self.assertTrue(note.get("text", "").strip())
                    self.assertTrue(note.get("evidence", "").strip())
                    self.assertTrue(note.get("quote", "").strip())
                    self.assertEqual(note.get("cite"), note.get("evidence"))
                    self.assertIn(note["quote"], note["evidence"])
                    self.assertTrue(
                        "احراز نشده" in note["evidence"]
                        or "ثابت نمی‌کند" in note["evidence"]
                    )

    def test_range_is_still_marked_as_editorial_draft(self) -> None:
        for ayah in range(1, 115):
            with self.subTest(verse=ayah):
                self.assertIn("پیش‌نویس", self.verses[f"9:{ayah}"].get("status", ""))

    def test_unmodified_tail_of_surah_remains_present(self) -> None:
        self.assertIn("9:115", self.verses)
        self.assertIn("9:129", self.verses)
        self.assertEqual(len(self.verses["9:115"]["notes"]), 5)
        self.assertEqual(len(self.verses["9:129"]["notes"]), 5)


if __name__ == "__main__":
    unittest.main()
