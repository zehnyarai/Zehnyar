import json
from pathlib import Path
import struct
import unittest
import xml.etree.ElementTree as ET

from main import health


ROOT = Path(__file__).resolve().parents[1]
STATIC = ROOT / "static"
ANDROID = ROOT / "mobile" / "android" / "app"
ANDROID_NS = "{http://schemas.android.com/apk/res/android}"


def function_body(source: str, signature: str, next_signature: str) -> str:
    return source.split(signature, 1)[1].split(next_signature, 1)[0]


class PrivacyDisclosureTests(unittest.TestCase):
    def test_privacy_policy_is_discoverable_inside_app_and_as_a_public_standalone_page(self):
        html = (STATIC / "index.html").read_text(encoding="utf-8")
        app = (STATIC / "app.js").read_text(encoding="utf-8")
        policy = STATIC / "privacy.html"
        policy_text = policy.read_text(encoding="utf-8")

        self.assertIn('id="open-privacy"', html)
        self.assertIn('aria-controls="privacy-dialog"', html)
        self.assertIn('id="privacy-dialog"', html)
        self.assertIn('aria-labelledby="privacy-title"', html)
        self.assertIn('id="privacy-community-consent" type="checkbox"', html)
        self.assertIn('href="static/privacy.html"', html)
        self.assertIn("COMMUNITY_CONSENT_VERSION", app)
        self.assertIn("localStorage.setItem(COMMUNITY_CONSENT_KEY, COMMUNITY_CONSENT_VERSION)", app)
        self.assertIn('$("#privacy-community-consent").addEventListener("change"', app)
        self.assertIn('$("#open-privacy").addEventListener("click", openPrivacyDialog)', app)

        for disclosure in (
            "متنِ جست‌وجو",
            "IP و زمان",
            "۳۰، ۹۰ یا ۳۶۵ روز",
            "پاک‌سازیِ امنِ فیزیکی",
            "ssadra635@gmail.com",
            "ai.zehnyar.reader",
        ):
            self.assertIn(disclosure, policy_text)

    def test_community_calls_require_consent_and_a_compatible_api_contract(self):
        app = (STATIC / "app.js").read_text(encoding="utf-8")
        api = (ROOT / "main.py").read_text(encoding="utf-8")
        refresh_verses = function_body(app, "async function refreshPublicProposals()", "function isSaved(")
        transmit_verse = function_body(app, "async function transmitVerseProposal(", "async function submitVerseProposal(")
        transmit_topic = function_body(app, "async function transmitTopicSubmission(", "async function syncTopicProposalQueue(")
        sync_topics = function_body(app, "async function syncTopicProposalQueue(", "async function sendLocalTopicSubmission(")
        refresh_topics = function_body(app, "async function refreshApprovedTopicProposals(", "function addBankTopicToProposal(")
        delete_submission = function_body(app, "async function deleteServerSubmission(", "async function transmitTopicSubmission(")

        self.assertIn("if (!state.communityConsent) return;", refresh_verses)
        self.assertIn("await ensureCommunityApiContract()", refresh_verses)
        self.assertIn("item.consentVersion === COMMUNITY_CONSENT_VERSION", refresh_verses)
        self.assertIn("topicProposalApiUrl(\"proposals\")", refresh_verses)
        self.assertIn("if (!state.communityConsent || proposal.consentVersion !== COMMUNITY_CONSENT_VERSION)", transmit_verse)
        self.assertIn("await ensureCommunityApiContract()", transmit_verse)
        self.assertIn("if (!state.communityConsent || submission.consentVersion !== COMMUNITY_CONSENT_VERSION)", transmit_topic)
        self.assertIn("await ensureCommunityApiContract()", transmit_topic)
        self.assertIn("if (!state.communityConsent || !navigator.onLine) return;", sync_topics)
        self.assertIn("item.consentVersion === COMMUNITY_CONSENT_VERSION", sync_topics)
        self.assertIn("await ensureCommunityApiContract()", sync_topics)
        self.assertIn("if (!state.communityConsent) return;", refresh_topics)
        self.assertIn("await ensureCommunityApiContract()", refresh_topics)
        self.assertIn("requireConsent: false", delete_submission)
        self.assertIn('fetch(topicProposalApiUrl("health")', app)
        self.assertIn('Number(payload.community_api_version) !== COMMUNITY_API_VERSION', app)
        self.assertNotIn('fetch("/api/proposals"', app)
        self.assertIn('"community_api_version": 3', api)
        self.assertEqual(health()["community_api_version"], 3)

        verse_submit = app.split("async function submitVerseProposal(", 1)[1].split("async function sendLocalVerseProposal(", 1)[0]
        topic_submit = app.split("async function submitResearchTopicProposals(", 1)[1].split("function resolveConcept(", 1)[0]
        self.assertIn("if (!state.communityConsent) {", verse_submit)
        self.assertIn("if (!state.communityConsent) {", topic_submit)
        self.assertIn("delete item.consentVersion", app)

    def test_public_community_content_has_a_clear_report_path_and_privacy_disclosure(self):
        html = (STATIC / "index.html").read_text(encoding="utf-8")
        app = (STATIC / "app.js").read_text(encoding="utf-8")
        report = (STATIC / "community-report.js").read_text(encoding="utf-8")
        policy = (STATIC / "privacy.html").read_text(encoding="utf-8")
        activity = (ANDROID / "src/main/java/ai/zehnyar/mobile/MainActivity.java").read_text(encoding="utf-8")
        topic_render = function_body(app, "function renderResearchTopicBank()", "function addResearchTopicInput(")
        verse_render = function_body(app, 'function proposalForm(verse, kind, researchField = "")', "function updateLocalVerseProposalActions(")
        public_topics = function_body(app, "async function refreshApprovedTopicProposals()", "function addBankTopicToProposal(")

        self.assertIn('id="community-report-dialog"', html)
        self.assertIn('id="community-report-form"', html)
        self.assertIn('id="community-report-reason"', html)
        self.assertIn('value="copyright"', html)
        self.assertIn("هیچ پیامی خودکار فرستاده نمی‌شود", html)
        self.assertIn("نشانیِ فرستنده", html)
        self.assertIn('communityReportButton("verse", item.id, item.verseId)', verse_render)
        self.assertIn('communityReportButton("topic",', topic_render)
        self.assertIn("communityProposalId: proposal.id", public_topics)
        self.assertIn("ZehnyarCommunityReport.reportButton", app)
        self.assertIn("ZehnyarCommunityReport.mailto", app)
        self.assertIn("mailto:${REPORT_EMAIL}", report)
        self.assertIn("window.location.href = mailto", app)
        self.assertIn("گزارش محتوای مشارکتی", policy)
        self.assertIn("هیچ گزارشِ ایمیلی در پایگاهِ مشارکت ذخیره نمی‌شود", policy)

        self.assertIn("Intent.ACTION_SENDTO", activity)
        self.assertIn("Intent.createChooser(emailIntent", activity)
        self.assertIn('REPORT_EMAIL = "ssadra635@gmail.com"', activity)
        self.assertIn("ActivityNotFoundException", activity)
        self.assertIn("APP_ASSET_HOST.equalsIgnoreCase(uri.getHost())", activity)
        self.assertIn("Do not let links or", activity)

    def test_retention_and_self_service_deletion_match_the_server_routes(self):
        html = (STATIC / "index.html").read_text(encoding="utf-8")
        app = (STATIC / "app.js").read_text(encoding="utf-8")
        api = (ROOT / "main.py").read_text(encoding="utf-8")
        for period in ("30", "90", "365"):
            self.assertTrue(f'<option value="{period}">' in html or f'<option value="{period}">' in app)
        self.assertIn('name="retentionDays"', html)
        self.assertIn("retention_days: normalizeRetentionDays", app)
        self.assertIn('method: "DELETE"', app)
        self.assertIn('deleteServerSubmission("proposals/submissions"', app)
        self.assertIn('deleteServerSubmission("topic-proposals/submissions"', app)
        self.assertIn('@app.delete("/api/proposals/submissions"', api)
        self.assertIn('@app.delete("/api/topic-proposals/submissions"', api)
        self.assertIn("deletion_token: str", api)
        self.assertIn("۳۰، ۹۰ یا ۳۶۵ روز", html)
        self.assertIn('class="host-log-retention"', html)
        self.assertIn("بیانیهٔ عمومیِ", html)
        self.assertIn("سقف ثابتِ ۱۲ماهه", html)
        self.assertIn("تنظیماتِ این میزبان‌ها هنوز تأیید نشده‌اند", html)
        self.assertIn("تا تأییدِ تنظیمات، این سقف تضمین‌شده نیست", html)
        self.assertIn("ثبتِ access log برنامه را خاموش می‌کند", html)
        render_config = (ROOT / "render.yaml").read_text(encoding="utf-8")
        self.assertIn("--no-access-log", render_config)
        self.assertNotIn("support@myket.ir", html)

    def test_product_stays_free_with_optional_card_support(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        mobile_readme = (ROOT / "mobile" / "README.md").read_text(encoding="utf-8")
        terms = (ROOT / "data" / "TRANSLATION_SOURCE.json").read_text(encoding="utf-8")
        html = (STATIC / "index.html").read_text(encoding="utf-8")
        self.assertIn("گزینهٔ حمایت مالی از راه واریز به کارت، کاملاً داوطلبانه است", readme)
        self.assertIn("حمایت مالی از راه واریز به کارت کاملاً اختیاری است", mobile_readme)
        self.assertIn("voluntary card contribution", terms)
        self.assertIn("هیچ دسترسی یا قابلیتی را فعال نمی‌کند", readme)
        self.assertIn("واریز کاملاً اختیاری است.", html)

    def test_android_requests_only_internet_and_disables_system_backup(self):
        manifest = ET.parse(ANDROID / "src/main/AndroidManifest.xml").getroot()
        permissions = [node.attrib[f"{ANDROID_NS}name"] for node in manifest.findall("uses-permission")]
        application = manifest.find("application")
        self.assertEqual(permissions, ["android.permission.INTERNET"])
        self.assertIsNotNone(application)
        self.assertEqual(application.attrib[f"{ANDROID_NS}allowBackup"], "false")
        self.assertEqual(application.attrib[f"{ANDROID_NS}usesCleartextTraffic"], "false")
        gradle = (ANDROID / "build.gradle").read_text(encoding="utf-8")
        self.assertIn("applicationId 'ai.zehnyar.reader'", gradle)
        self.assertIn("versionCode 32", gradle)
        self.assertIn("versionName '1.21.6'", gradle)

    def test_selected_brand_mark_matches_android_pwa_and_header(self):
        html = (STATIC / "index.html").read_text(encoding="utf-8")
        worker = (STATIC / "sw.js").read_text(encoding="utf-8")
        web_manifest = json.loads((STATIC / "manifest.webmanifest").read_text(encoding="utf-8"))
        android_manifest = ET.parse(ANDROID / "src/main/AndroidManifest.xml").getroot()
        android_application = android_manifest.find("application")
        android_resource = ANDROID / "src/main/res/drawable-nodpi/ic_zehnyar.png"
        svg = ET.parse(STATIC / "icons/zehnyar-icon.svg").getroot()

        def png_size(path):
            data = path.read_bytes()
            self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
            return struct.unpack(">II", data[16:24])

        self.assertIn("پژوهش · تدبر · دانش", html)
        self.assertIn('src="static/icons/zehnyar-192.png"', html)
        self.assertIn('content="#3b35b8"', html)
        self.assertEqual(web_manifest["theme_color"], "#3b35b8")
        self.assertEqual(png_size(STATIC / "icons/zehnyar-192.png"), (192, 192))
        self.assertEqual(png_size(STATIC / "icons/zehnyar-512.png"), (512, 512))
        self.assertEqual(png_size(android_resource), (512, 512))
        self.assertEqual((STATIC / "icons/zehnyar-512.png").read_bytes(), android_resource.read_bytes())
        self.assertEqual(svg.attrib["viewBox"], "0 0 512 512")
        self.assertEqual(android_application.attrib[f"{ANDROID_NS}icon"], "@drawable/ic_zehnyar")
        self.assertEqual(android_application.attrib[f"{ANDROID_NS}roundIcon"], "@drawable/ic_zehnyar")
        self.assertIn('appPath("/static/icons/zehnyar-192.png")', worker)
        self.assertIn('appPath("/static/icons/zehnyar-512.png")', worker)
        self.assertIn("zehnyar-shell-v136", worker)

    def test_mobile_privacy_and_license_assets_are_available_offline(self):
        html = (STATIC / "index.html").read_text(encoding="utf-8")
        worker = (STATIC / "sw.js").read_text(encoding="utf-8")
        license_file = STATIC / "licenses" / "CC-BY-SA-4.0.txt"
        mobile_script = STATIC / "mobile-release.js"
        policy_page = STATIC / "privacy.html"
        sanitizer = (ROOT / "tools" / "prepare_release_static.py").read_text(encoding="utf-8")

        self.assertIn('href="static/licenses/CC-BY-SA-4.0.txt"', html)
        self.assertTrue(license_file.is_file())
        self.assertEqual(license_file.read_bytes(), (ROOT / "data" / "LICENSE-quran-json-CC-BY-SA-4.0.txt").read_bytes())
        self.assertIn('script src="static/mobile-release.js"', html)
        self.assertTrue(mobile_script.is_file())
        self.assertTrue(policy_page.is_file())
        self.assertIn('"privacy.html"', sanitizer)
        self.assertIn('appPath("/static/mobile-release.js")', worker)
        self.assertIn('appPath("/static/community-report.js")', worker)
        self.assertIn('script src="static/community-report.js" defer', html)
        self.assertLess(html.index('src="static/community-report.js"'), html.index('src="static/app.js"'))
        self.assertIn('appPath("/static/privacy.html")', worker)
        self.assertIn('appPath("/static/licenses/CC-BY-SA-4.0.txt")', worker)
        self.assertIn("zehnyar-shell-v136", worker)


if __name__ == "__main__":
    unittest.main()
