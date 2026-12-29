import json
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ResearchTopicBankTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bank = json.loads((ROOT / "static/research-topic-bank.json").read_text(encoding="utf-8"))
        cls.html = (ROOT / "static/index.html").read_text(encoding="utf-8")
        cls.app = (ROOT / "static/app.js").read_text(encoding="utf-8")
        cls.service_worker = (ROOT / "static/sw.js").read_text(encoding="utf-8")

    def test_bank_has_one_hundred_distinct_actionable_topics_across_ten_even_categories(self):
        topics = self.bank["topics"]
        categories = self.bank["categories"]
        self.assertEqual(len(topics), 100)
        self.assertEqual(len(categories), 10)
        self.assertEqual(len({item["id"] for item in topics}), 100)
        self.assertEqual(len({item["title"] for item in topics}), 100)
        self.assertEqual(Counter(item["category"] for item in topics), {item["id"]: 10 for item in categories})
        self.assertTrue(all(item.get("question", "").strip() and item.get("approach", "").strip() for item in topics))
        self.assertEqual({item["category"] for item in topics}, {item["id"] for item in categories})

    def test_search_shortcuts_merge_overlapping_inputs_and_homepage_links_to_bank(self):
        self.assertIn('id="open-research-bank"', self.html)
        self.assertIn("بانک موضوعات پژوهشی", self.html)
        self.assertIn('id="research-bank-screen"', self.html)
        self.assertIn("هم‌معنا یا مترادف", self.html)
        self.assertNotIn('id="topic-query"', self.html)
        self.assertNotIn('id="synonym-query"', self.html)
        self.assertIn("موضوع/مفهومِ واژه‌نامه", self.app)
        self.assertIn("هم‌معنا/مترادفِ واژه‌نامه", self.app)

    def test_at_least_three_user_topics_are_required_and_bank_is_cached_for_offline_use(self):
        self.assertIn('minlength="12"', self.html)
        self.assertIn('id="add-research-topic"', self.html)
        self.assertIn('id="research-topic-proposal-form"', self.html)
        self.assertIn("topics.length < 3", self.app)
        self.assertIn("topicProposalApiUrl(\"topic-proposals\")", self.app)
        self.assertIn("localStorage.setItem(TOPIC_PROPOSALS_KEY", self.app)
        self.assertIn('appPath("/static/research-topic-bank.json")', self.service_worker)


if __name__ == "__main__":
    unittest.main()
