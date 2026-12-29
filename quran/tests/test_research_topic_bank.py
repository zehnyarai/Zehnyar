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

    def test_bank_has_expanded_multilingual_research_axes_and_current_issue_prompts(self):
        topics = self.bank["topics"]
        today_topics = self.bank["todayTopics"]
        categories = self.bank["categories"]
        self.assertGreaterEqual(len(topics), 260)
        self.assertGreaterEqual(len(categories), 16)
        self.assertGreaterEqual(len(today_topics), 16)
        all_ids = [item["id"] for item in topics + today_topics]
        all_titles = [item["title"] for item in topics + today_topics]
        self.assertEqual(len(set(all_ids)), len(all_ids))
        self.assertEqual(len(set(all_titles)), len(all_titles))
        category_ids = {item["id"] for item in categories}
        self.assertEqual({item["category"] for item in topics}, category_ids)
        self.assertTrue(all(count > 0 for count in Counter(item["category"] for item in topics).values()))
        self.assertTrue(all(item.get("question", "").strip() and item.get("approach", "").strip() for item in topics + today_topics))
        self.assertGreaterEqual(sum(bool(item.get("titleAr") and item.get("titleEn")) for item in topics), 60)
        self.assertIn("جعل عمیق و بحرانِ «دیدن، باور کردن است»", {item["title"] for item in today_topics})
        self.assertIn("معیار عرضه حدیث بر قرآن: مقایسه کاربست محدثان متقدم و مفسران معاصر", {item["title"] for item in topics})
        self.assertEqual({item["language"] for item in self.bank["researchSources"]} >= {"فارسی", "العربية", "English"}, True)
        self.assertTrue(all(item["url"].startswith("https://") for item in self.bank["researchSources"]))
        self.assertIn("پیشینه", self.bank["notice"])

    def test_bank_hides_data_file_links_and_keeps_multilingual_search_and_paging(self):
        self.assertIn('id="open-research-bank"', self.html)
        self.assertIn("بانک موضوعات پژوهشی", self.html)
        self.assertIn('id="research-bank-screen"', self.html)
        self.assertIn('id="topic-design-prompts"', self.html)
        self.assertIn('id="research-topic-load-more"', self.html)
        self.assertIn('id="research-bank-source-list"', self.html)
        self.assertNotIn('href="static/research-topic-bank.json"', self.html)
        self.assertNotIn("باز کردن فایلِ بازِ بانک", self.html)
        self.assertNotIn("دریافت فایلِ JSON", self.html)
        self.assertNotIn("فایلِ دادهٔ مستقل", self.html)
        self.assertIn("state.researchTopicShown += RESEARCH_BANK_PAGE_SIZE", self.app)
        self.assertIn("RESEARCH_BANK_PAGE_SIZE = 8", self.app)
        self.assertIn("research-topic-details", self.app)
        self.assertIn("<summary>پرسش و مسیرِ پژوهش</summary>", self.app)
        self.assertIn("bank.todayTopics", self.app)
        self.assertIn("topic.titleAr, topic.titleEn", self.app)
        self.assertIn("renderResearchBankSources()", self.app)
        self.assertIn("شروع با این ایده", self.app)
        self.assertNotIn("۱۰۰ ایدهٔ قرآنی و حدیثی", self.html)
        self.assertNotIn("ده حوزه", self.html)

    def test_visible_copy_hides_implementation_notes_and_graph_jargon(self):
        visible_copy = self.html + self.app
        for phrase in (
            "باز کردن فایلِ بازِ بانک (JSON)",
            "دریافت فایلِ JSON",
            "پیکرهٔ محلی",
            "توکنِ مدیر",
            "عملیات مدل",
            "پیش‌نویسِ الگوریتمی",
            "گرهٔ کانونی",
            "یال به آیهٔ شاهد",
            "مرکزیت بینابینی",
            "هم‌آیی",
            "سطحِ core",
            "فیلدهای پایه",
        ):
            with self.subTest(phrase=phrase):
                self.assertNotIn(phrase, visible_copy)

    def test_visible_copy_keeps_local_note_storage_clear_and_uses_plain_wording(self):
        self.assertIn("یادداشت فقط روی همین دستگاه ذخیره شد.", self.app)
        self.assertIn("یادداشت فقط روی همین دستگاه برای مطالعهٔ بعدی نگه داشته می‌شود.", self.app)
        self.assertIn("متن پیشنهاد را دست‌کم ۱۸ حرف بنویسید.", self.app)
        self.assertNotIn("نویسه داشته باشد", self.app)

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
