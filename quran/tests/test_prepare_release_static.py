import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from tools.prepare_release_static import _has_unreviewed_source_data, _load_registry, prepare_release_static


class PrepareReleaseStaticTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.source = self.root / "source"
        self.source.mkdir()
        self.destination = self.root / "release-static"
        (self.source / "tafsir").mkdir()
        (self.source / "verse-study").mkdir()

        def write_json(relative, value):
            path = self.source / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")

        (self.source / "index.html").write_text("<!doctype html>", encoding="utf-8")
        write_json("offline-corpus.json", {"verses": [[1, 1, "بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ"]]})
        write_json("tafsir-sources.json", {
            "version": 1,
            "sources": [
                {
                    "id": "ar_tabari_qurancom", "title": "Unlicensed Source", "licenseStatus": "review-needed",
                    "file": "static/tafsir/unlicensed.json", "preload": True, "localAvailable": True,
                },
                {
                    "id": "ar_qurtubi_qurancom", "title": "Cleared Source", "licenseStatus": "redistribution-approved",
                    "file": "static/tafsir/cleared.json", "preload": False, "localAvailable": False,
                },
            ],
        })
        write_json("tafsir-catalog.json", {
            "version": 1,
            "collections": [
                {"id": "current-cited", "items": [{"id": "unlicensed", "excerpt": "must not ship"}]},
                {"id": "ten-major-tafsirs", "items": [{
                    "id": "shia-tibyan", "sourceUrl": "https://example.test/", "excerpt": "must not ship",
                }]},

            ],
        })
        write_json("tafsir/unlicensed.json", {"verses": {"1:1": "uncleared text"}})
        write_json("tafsir/cleared.json", {"verses": {"1:1": "explicitly cleared text"}})
        write_json("verse-dossiers.json", {"version": 2, "verses": {"1:1": {"quote": "uncleared"}}})
        write_json("surah-dossiers.json", {
            "version": 2,
            "surahs": {"1": {"name": "فاتحه", "revelation": "مکی", "verseCount": 7, "overview": [{"quote": "uncleared"}]}},
        })
        write_json("verse-dossier-extended-fields.json", {
            "schemaVersion": 1, "title": "Fields", "fields": [{"id": "context"}], "verses": {"1:1": {"quote": "uncleared"}},
        })
        write_json("verse-dossier-extended-fields-2.json", {"verses": {"1:1": {"excerpt": "uncleared"}}})
        write_json("verse-study-annotations.json", {
            "schemaVersion": 1,
            "shards": ["static/verse-study/001.json"],
        })
        write_json("verse-study/001.json", {
            "verses": {
                "1:1": {
                    "notes": [
                        {"sourceId": "unlicensed", "text": "source note", "quote": "uncleared direct quotation"},
                        {"cite": "Unlicensed Source, page 1", "text": "citation-bound excerpt"},
                        {"sourceExcerpt": "uncleared text under a compound field name"},
                        {"text": "An original editorial observation without a source citation."},
                    ]
                },
                "1:2": {"notes": [{"text": "An original editorial observation without a source citation."}]},
                "1:3": {"notes": [{"sourceId": "cleared", "cite": "Cleared Source", "text": "licensed source note"}]},
                "1:4": {"notes": [{"sourceId": "cleared", "sourceExcerpt": "quotes remain excluded even after approval"}]},
                "1:5": {"notes": [{"classicalCite": "Work, p. 4", "text": "citation without an approved source id"}]},
            }
        })
        for name, payload in {
            "scholar-application.json": {"verses": {"1:1": {"quote": "restricted"}}},
            "scholar-bank.json": {"topics": ["restricted"], "anchors": [{"cite": "unapproved"}]},
            "scholar-pilot.json": {"verses": {"1:1": {"classical": "restricted"}}},
            "verse-scholar-layer.json": {"anchors": {"1:1": ["restricted"]}, "pilot": ["1:1"]},
        }.items():
            write_json(name, payload)
        draft_icon = self.source / "icons" / "zehnyar-icon-candidate.png"
        draft_icon.parent.mkdir(parents=True)
        draft_icon.write_bytes(b"draft")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_release_copy_excludes_all_tafsir_text_and_keeps_external_links(self):
        stats = prepare_release_static(self.source, self.destination)

        self.assertEqual(stats["skipped_tafsir_files"], 2)
        self.assertEqual(stats["sanitized_verse_study_shards"], 1)
        self.assertEqual(stats["omitted_source_bound_records"], 4)
        self.assertEqual(stats["restricted_source_payloads"], 4)
        self.assertEqual(stats["skipped_draft_assets"], 1)
        self.assertFalse((self.destination / "tafsir/unlicensed.json").exists())
        self.assertFalse((self.destination / "tafsir/cleared.json").exists())
        self.assertFalse((self.destination / "icons/zehnyar-icon-candidate.png").exists())
        self.assertTrue((self.destination / ".zehnyar-publication-assets").is_file())

        sources = json.loads((self.destination / "tafsir-sources.json").read_text(encoding="utf-8"))["sources"]
        by_id = {item["id"]: item for item in sources}
        for source in by_id.values():
            self.assertNotIn("file", source)
            self.assertNotIn("licenseStatus", source)
            self.assertFalse(source["preload"])
            self.assertFalse(source["localAvailable"])
            self.assertEqual(source["releaseTextStatus"], "publisher-choice-link-only")

        catalog = json.loads((self.destination / "tafsir-catalog.json").read_text(encoding="utf-8"))
        self.assertEqual([item["id"] for item in catalog["collections"]], ["ten-major-tafsirs"])
        self.assertIn("https://example.test/", json.dumps(catalog, ensure_ascii=False))
        self.assertNotIn("must not ship", json.dumps(catalog, ensure_ascii=False))

        dossiers = json.loads((self.destination / "verse-dossiers.json").read_text(encoding="utf-8"))
        self.assertEqual(dossiers["verses"], {})
        study_manifest = json.loads((self.destination / "verse-study-annotations.json").read_text(encoding="utf-8"))
        self.assertEqual(study_manifest["shards"], ["static/verse-study/001.json"])
        study = json.loads((self.destination / "verse-study/001.json").read_text(encoding="utf-8"))
        self.assertNotIn("1:1", study["verses"])
        self.assertNotIn("1:4", study["verses"])
        self.assertNotIn("1:3", study["verses"])
        self.assertNotIn("1:5", study["verses"])
        self.assertIn("An original editorial observation", study["verses"]["1:2"]["notes"][0]["text"])

        application = json.loads((self.destination / "scholar-application.json").read_text(encoding="utf-8"))
        bank = json.loads((self.destination / "scholar-bank.json").read_text(encoding="utf-8"))
        pilot = json.loads((self.destination / "scholar-pilot.json").read_text(encoding="utf-8"))
        scholar_layer = json.loads((self.destination / "verse-scholar-layer.json").read_text(encoding="utf-8"))
        self.assertEqual(application["verses"], {})
        self.assertEqual(bank["anchors"], [])
        self.assertEqual(pilot["verses"], {})
        self.assertEqual(scholar_layer["anchors"], {})
        self.assertIn("مستقل از وضعیتِ مجوز", application["notice"])

        for path in self.destination.rglob("*.json"):
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertNotIn('"quote": "uncleared', json.dumps(data, ensure_ascii=False))
            self.assertNotIn('"excerpt": "must not ship', json.dumps(data, ensure_ascii=False))

    def test_refuses_to_overwrite_an_unmarked_existing_destination(self):
        self.destination.mkdir()
        (self.destination / "keep.txt").write_text("do not delete", encoding="utf-8")
        with self.assertRaises(RuntimeError):
            prepare_release_static(self.source, self.destination)
        self.assertTrue((self.destination / "keep.txt").is_file())

    def test_initializes_an_empty_output_directory_created_by_the_build_tool(self):
        self.destination.mkdir()
        prepare_release_static(self.source, self.destination)
        self.assertTrue((self.destination / ".zehnyar-publication-assets").is_file())

    def test_repository_release_bundle_is_fail_closed_and_retains_attribution(self):
        repository_static = Path(__file__).resolve().parents[1] / "static"
        release = self.root / "repository-release"
        stats = prepare_release_static(repository_static, release)

        # The public source tree may contain no local tafsir payload at all;
        # synthetic fixtures above verify that any registered payload is excluded.
        self.assertEqual(stats["restricted_source_payloads"], 4)
        self.assertTrue((release / "licenses/CC-BY-SA-4.0.txt").is_file())
        self.assertTrue((release / "privacy.html").is_file())
        self.assertTrue((release / "community-report.js").is_file())
        self.assertTrue((release / "quran-root-search.js").is_file())
        morphology_path = release / "quranic-corpus-morphology-0.4.txt"
        self.assertTrue(morphology_path.is_file())
        self.assertEqual(hashlib.sha256(morphology_path.read_bytes()).hexdigest(), "a1d12923815341face765083805d2148ed2d9f5cc3f7d6665219d887675d8c46")
        self.assertIn("حریم خصوصی قرآن پژوهه", (release / "privacy.html").read_text(encoding="utf-8"))
        corpus = json.loads((release / "offline-corpus.json").read_text(encoding="utf-8"))
        self.assertEqual(len(corpus["verses"]), 6236)
        self.assertIn("non-commercial use only", corpus["translation"]["license"])

        self.assertFalse((release / "tafsir").exists())
        release_sources = json.loads((release / "tafsir-sources.json").read_text(encoding="utf-8"))
        release_sources_by_id = {source["id"]: source for source in release_sources["sources"]}
        self.assertEqual(
            release_sources_by_id["ar_tabari_qurancom"]["verseUrlTemplate"],
            "https://quran.com/{surah}:{ayah}/tafsirs/ar-tafsir-al-tabari",
        )
        self.assertEqual(
            release_sources_by_id["ar_qurtubi_qurancom"]["verseUrlTemplate"],
            "https://quran.com/{surah}:{ayah}/tafsirs/ar-tafseer-al-qurtubi",
        )
        self.assertEqual(
            release_sources_by_id["fa_mizan_furqan"]["studyUrl"],
            "https://lib.eshia.ir/50081/1/5",
        )
        for source in release_sources["sources"]:
            self.assertNotIn("file", source)
            self.assertNotIn("licenseStatus", source)
            self.assertFalse(source["preload"])
            self.assertFalse(source["localAvailable"])
            self.assertEqual(source["releaseTextStatus"], "publisher-choice-link-only")
        release_catalog = json.loads((release / "tafsir-catalog.json").read_text(encoding="utf-8"))
        self.assertEqual([item["id"] for item in release_catalog["collections"]], ["ten-major-tafsirs"])
        study_items = release_catalog["collections"][0]["items"]
        self.assertEqual(len(study_items), 10)
        self.assertTrue(all(item.get("libraryUrl") or item.get("verseUrlTemplate") for item in study_items))
        surah_dossier_payload = json.loads((release / "surah-dossiers.json").read_text(encoding="utf-8"))
        surah_dossiers = surah_dossier_payload["surahs"]
        self.assertEqual(len(surah_dossiers), 114)
        self.assertTrue(all(dossier["overview"] for dossier in surah_dossiers.values()))
        self.assertTrue(all(dossier["publicationMode"] == "quran-text-and-links-only" for dossier in surah_dossiers.values()))
        self.assertTrue(all(dossier["themes"] and dossier["vocabulary"] and dossier["reflections"] for dossier in surah_dossiers.values()))
        serialized_surah_dossiers = json.dumps(surah_dossier_payload, ensure_ascii=False)
        self.assertNotIn("uncleared", serialized_surah_dossiers)
        self.assertNotIn("excerpt", serialized_surah_dossiers)
        self.assertNotIn("quote", serialized_surah_dossiers)
        sources, markers = _load_registry(repository_static)
        for shard_path in (release / "verse-study").glob("*.json"):
            shard = json.loads(shard_path.read_text(encoding="utf-8"))
            self.assertTrue(
                all(not _has_unreviewed_source_data(record, sources, markers) for record in shard["verses"].values())
            )
        for name, field in (
            ("scholar-application.json", "verses"),
            ("scholar-pilot.json", "verses"),
            ("verse-scholar-layer.json", "anchors"),
        ):
            payload = json.loads((release / name).read_text(encoding="utf-8"))
            self.assertEqual(payload[field], {})

    def test_fails_closed_for_unreviewed_static_data(self):
        (self.source / "experimental-data.json").write_text('{"excerpt": "not reviewed"}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "not on the release allowlist"):
            prepare_release_static(self.source, self.destination)

    def test_fails_closed_for_unknown_tafsir_registry_sources_and_catalogs(self):
        registry_path = self.source / "tafsir-sources.json"
        registry_text = registry_path.read_text(encoding="utf-8")
        registry = json.loads(registry_text)
        registry["sources"].append({"id": "unreviewed-source", "title": "Unreviewed source"})
        registry_path.write_text(json.dumps(registry), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Unknown tafsir source id"):
            prepare_release_static(self.source, self.destination)

        registry_path.write_text(registry_text, encoding="utf-8")
        catalog_path = self.source / "tafsir-catalog.json"
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
        catalog["collections"].append({"id": "unreviewed-collection", "items": []})
        catalog_path.write_text(json.dumps(catalog), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Unknown collection in the tafsir source catalog"):
            prepare_release_static(self.source, self.destination)

    def test_fails_closed_for_unregistered_tafsir_payloads(self):
        (self.source / "tafsir" / "new-draft.json").write_text('{"text": "unreviewed"}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Unregistered tafsir input"):
            prepare_release_static(self.source, self.destination)

    def test_fails_closed_for_invalid_or_unlisted_verse_study_inputs(self):
        manifest_path = self.source / "verse-study-annotations.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["shards"].append("https://example.test/unreviewed.json")
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Unknown verse-study manifest input"):
            prepare_release_static(self.source, self.destination)

        manifest["shards"] = ["static/verse-study/115.json"]
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "not on the release allowlist"):
            prepare_release_static(self.source, self.destination)

    def test_special_file_names_cannot_bypass_path_allowlists(self):
        nested = self.source / "unreviewed" / "verse-dossiers.json"
        nested.parent.mkdir()
        nested.write_text('{"verses": {}}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Unreviewed JSON is not on the release allowlist"):
            prepare_release_static(self.source, self.destination)


if __name__ == "__main__":
    unittest.main()
