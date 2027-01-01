import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
QURAN = ROOT / "quran"


class MyketReleaseWorkflowTests(unittest.TestCase):
    def test_release_build_requires_a_persistent_signing_key(self):
        gradle = (QURAN / "mobile/android/app/build.gradle").read_text(encoding="utf-8")
        for setting in (
            "QURAN_RELEASE_KEYSTORE_PATH",
            "QURAN_RELEASE_KEYSTORE_TYPE",
            "QURAN_RELEASE_KEYSTORE_PASSWORD",
            "QURAN_RELEASE_KEY_ALIAS",
            "QURAN_RELEASE_KEY_PASSWORD",
        ):
            self.assertIn(setting, gradle)
        self.assertIn("gradle.taskGraph.whenReady", gradle)
        self.assertIn("task.name.toLowerCase().endsWith('release')", gradle)
        self.assertIn("Release APK/AAB builds require the persistent QURAN_RELEASE_* signing environment.", gradle)
        self.assertIn("signingConfig signingConfigs.release", gradle)
        self.assertIn("minifyEnabled false", gradle)
        self.assertIn("applicationId 'ai.zehnyar.reader'", gradle)

    def test_myket_workflow_is_manual_confirmed_and_artifact_only(self):
        workflow_path = ROOT / ".github/workflows/quran-pajoohe-release.yml"
        self.assertTrue(workflow_path.is_file())
        workflow = workflow_path.read_text(encoding="utf-8")

        self.assertIn("workflow_dispatch:", workflow)
        self.assertIn("confirm_release", workflow)
        self.assertIn("if: ${{ inputs.confirm_release }}", workflow)
        self.assertNotIn("\n  push:", workflow)
        self.assertIn("contents: read", workflow)
        self.assertIn("assembleRelease", workflow)
        self.assertNotIn("--print-certs", workflow)
        self.assertIn("ai.zehnyar.reader", workflow)
        self.assertIn("quran-pajoohe-release-apk", workflow)
        self.assertIn("quran-pajoohe-release-artifact", workflow)
        self.assertIn("${{ runner.temp }}", workflow)
        self.assertNotIn("quran/release/", workflow)
        self.assertIn("actions/upload-artifact@v4", workflow)
        self.assertIn("retention-days: 30", workflow)
        self.assertNotIn("git push", workflow)
        self.assertNotIn("gh release", workflow)
        self.assertNotIn("actions/deploy-pages", workflow)

        for secret_name in (
            "ANDROID_RELEASE_KEYSTORE_BASE64",
            "ANDROID_RELEASE_KEYSTORE_PASSWORD",
            "ANDROID_RELEASE_KEY_ALIAS",
            "ANDROID_RELEASE_KEY_PASSWORD",
        ):
            self.assertIn(secret_name, workflow)

    def test_myket_guide_warns_about_key_handling_and_new_app_identity(self):
        guide = (QURAN / "MYKET_RELEASE.md").read_text(encoding="utf-8")
        self.assertIn("ai.visayar.app", guide)
        self.assertIn("ai.zehnyar.reader", guide)
        self.assertIn("ANDROID_RELEASE_KEYSTORE_BASE64", guide)
        self.assertIn("کلید", guide)
        self.assertIn("بارگذاری نمی‌کند", guide)
        self.assertIn("حقوق محتوا", guide)
        self.assertIn("https://zehnyar-research-api.onrender.com/static/privacy.html", guide)
        self.assertIn("community_api_version: 2", guide)

    def test_release_workflow_runs_the_full_suite_and_checks_offline_policy_assets(self):
        workflow = (ROOT / ".github/workflows/quran-pajoohe-release.yml").read_text(encoding="utf-8")
        self.assertIn("python3 -m unittest discover -s tests -v", workflow)
        self.assertIn("node --check static/app.js", workflow)
        self.assertIn("node --check static/community-report.js", workflow)
        self.assertIn("node --test tests/test_community_report.js", workflow)
        self.assertIn("assets/static/community-report.js", workflow)
        self.assertIn("assets/static/privacy.html", workflow)
        self.assertIn("assets/static/licenses/CC-BY-SA-4.0.txt", workflow)
        self.assertIn("tafsir_payloads", workflow)
        self.assertIn("aapt\" dump permissions", workflow)

    def test_release_version_is_newer_than_the_previously_built_apk(self):
        gradle = (QURAN / "mobile/android/app/build.gradle").read_text(encoding="utf-8")
        self.assertIn("versionCode 31", gradle)
        self.assertIn("versionName '1.21.5'", gradle)

    def test_android_manifest_requests_only_internet_and_does_not_back_up_app_data(self):
        import xml.etree.ElementTree as ET

        manifest = ET.parse(QURAN / "mobile/android/app/src/main/AndroidManifest.xml").getroot()
        android_ns = "{http://schemas.android.com/apk/res/android}"
        permissions = [node.attrib[f"{android_ns}name"] for node in manifest.findall("uses-permission")]
        application = manifest.find("application")
        self.assertEqual(permissions, ["android.permission.INTERNET"])
        self.assertEqual(application.attrib[f"{android_ns}allowBackup"], "false")
        self.assertEqual(application.attrib[f"{android_ns}usesCleartextTraffic"], "false")


if __name__ == "__main__":
    unittest.main()
