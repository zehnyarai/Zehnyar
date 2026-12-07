"""Source-balance floor: every verse of the rewritten ranges must cite Shia
commentaries, contemporary Muslim-world scholarship and modern academic work."""
import importlib.util, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("audit_source_balance", ROOT / "tools" / "audit_source_balance.py")
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)
VERSES = json.loads((ROOT / "static" / "verse-dossier-extended-fields.json").read_text(encoding="utf-8"))["verses"]
FATIHA = [f"1:{n}" for n in range(1, 8)]


def test_each_fatiha_verse_has_shia_islamic_modern_and_western_academic_sources():
    for vid in FATIHA:
        c = audit.count(VERSES[vid])
        assert c["shia"] >= 4, (vid, c)
        assert c["islamic_modern"] >= 2, (vid, c)
        assert c["western_academic"] >= 1, (vid, c)
        assert c["sunni_classical"] >= 1, (vid, c)


def test_fatiha_sunni_classical_does_not_dominate():
    totals = {n: 0 for n in audit.NAMES}
    for vid in FATIHA:
        for n, v in audit.count(VERSES[vid]).items():
            totals[n] += v
    classified = sum(totals[n] for n in audit.NAMES[:-1])
    assert totals["sunni_classical"] / classified < 0.5, totals
    assert totals["shia"] >= totals["sunni_classical"] * 0.4, totals


def test_shia_sources_cited_with_dataset_provenance_and_no_forbidden_works():
    blob = " ".join(it["cite"] for v in FATIHA for _, it in audit.verse_entries(VERSES[v]))
    for forbidden in ("التفسير الميسر", "تفسير نور", "قرائتی"):
        assert forbidden not in blob
    assert "app-furqan/quran-app-data" in blob


def test_source_balance_tool_classifies_known_cites():
    assert audit.bucket("الطباطبائي، الميزان في تفسير القرآن") == "shia"
    assert audit.bucket("ناصر مکارم شیرازی، تفسیر نمونه") == "shia"
    assert audit.bucket("Angelika Neuwirth, Scripture, Poetry … Oxford: OUP") == "western_academic"
    assert audit.bucket("ابن عاشور، التحرير والتنوير") == "islamic_modern"
    assert audit.bucket("الطبري، جامع البيان") == "sunni_classical"


BAQARA = [f"2:{n}" for n in range(1, 21)]


def test_baqara_opening_verses_each_have_shia_islamic_modern_and_academic_sources():
    # حدِ پایین برای بقره ۲:۱–۱۱ (هر آیه): دست‌کم ۲ مدخل شیعی، ۱ مدخل معاصرِ اسلامی،
    # ۱ پژوهشِ دانشگاهی و ۱ منبع سنیِ کهن.
    for vid in BAQARA:
        c = audit.count(VERSES[vid])
        assert c["shia"] >= 2, (vid, c)
        assert c["islamic_modern"] >= 1, (vid, c)
        assert c["western_academic"] >= 1, (vid, c)
        assert c["sunni_classical"] >= 1, (vid, c)


def test_baqara_opening_verses_have_no_forbidden_works_or_invented_urls():
    blob = " ".join(it["cite"] for v in BAQARA for _, it in audit.verse_entries(VERSES[v]))
    for forbidden in ("التفسير الميسر", "تفسير نور", "قرائتی", "tafsir.app"):
        assert forbidden not in blob
    assert "app-furqan/quran-app-data" in blob
