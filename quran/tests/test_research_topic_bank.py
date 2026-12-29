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
        cls.api = (ROOT / "main.py").read_text(encoding="utf-8")

    def test_open_bank_exceeds_one_hundred_and_has_twelve_axes_plus_current_issue_prompts(self):
        topics = self.bank["topics"]
        today_topics = self.bank["todayTopics"]
        categories = self.bank["categories"]
        self.assertGreaterEqual(len(topics), 200)
        self.assertEqual(len(categories), 12)
        self.assertGreaterEqual(len(today_topics), 16)
        all_ids = [item["id"] for item in topics + today_topics]
        all_titles = [item["title"] for item in topics + today_topics]
        self.assertEqual(len(set(all_ids)), len(all_ids))
        self.assertEqual(len(set(all_titles)), len(all_titles))
        category_ids = {item["id"] for item in categories}
        self.assertEqual({item["category"] for item in topics}, category_ids)
        self.assertTrue(all(count > 0 for count in Counter(item["category"] for item in topics).values()))
        self.assertTrue(all(item.get("question", "").strip() and item.get("approach", "").strip() for item in topics + today_topics))
        self.assertIn("جعل عمیق و بحرانِ «دیدن، باور کردن است»", {item["title"] for item in today_topics})
        self.assertIn("معیار عرضه حدیث بر قرآن: مقایسه کاربست محدثان متقدم و مفسران معاصر", {item["title"] for item in topics})
        self.assertIn("سقفِ عددی ندارد", self.bank["notice"])

    def test_open_file_link_reflection_workshop_and_dynamic_bank_controls_are_wired(self):
        self.assertIn('id="open-research-bank"', self.html)
        self.assertIn("بانک موضوعات پژوهشی", self.html)
        self.assertIn('id="research-bank-screen"', self.html)
        self.assertIn('id="topic-design-prompts"', self.html)
        self.assertIn('id="research-topic-load-more"', self.html)
        self.assertIn('href="static/research-topic-bank.json"', self.html)
        self.assertIn("باز کردن فایلِ بازِ بانک (JSON)", self.html)
        self.assertIn("state.researchTopicShown += RESEARCH_BANK_PAGE_SIZE", self.app)
        self.assertIn("bank.todayTopics", self.app)
        self.assertIn("شروع با این ایده", self.app)
        self.assertNotIn("۱۰۰ ایدهٔ قرآنی و حدیثی", self.html)
        self.assertNotIn("ده حوزه", self.html)

    def test_bank_is_cached_offline_and_public_topic_lists_are_not_truncated(self):
        self.assertIn('appPath("/static/research-topic-bank.json")', self.service_worker)
        self.assertIn("researchBankTopics()", self.app)
        verse_route = self.api.split('def public_verse_proposals', 1)[1].split('@app.post("/api/proposals"', 1)[0]
        self.assertIn("LIMIT 1000", verse_route)  # The topic bank is separately unbounded.
        topic_route = self.api.split('def public_topic_proposals', 1)[1].split('@app.post("/api/topic-proposals"', 1)[0]
        admin_route = self.api.split('def admin_topic_proposals', 1)[1].split('@app.patch("/api/admin/topic-proposals/', 1)[0]
        self.assertNotIn("LIMIT", topic_route)
        self.assertNotIn("LIMIT", admin_route)

    def test_users_can_submit_at_least_three_distinct_topics_and_offline_queue_is_persistent(self):
        self.assertIn('minlength="12"', self.html)
        self.assertIn('id="add-research-topic"', self.html)
        self.assertIn('id="research-topic-proposal-form"', self.html)
        self.assertIn("topics.length < 3", self.app)
        self.assertIn("topicProposalApiUrl(\"topic-proposals\")", self.app)
        self.assertIn("localStorage.setItem(TOPIC_PROPOSALS_KEY", self.app)


if __name__ == "__main__":
    unittest.main()
