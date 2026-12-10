"""Field «نکات» (notes): at most 4 source-grounded notes per verse.

A source-grounded note carries `sourceId` and a verbatim Arabic `quote` taken from that
source's text for the verse; the quote is also shown inside `evidence`. If a local
tafsir clone is available (env TAFSIR_API_DIR, default /tmp/tapi/tafsir) the quote is
checked against the real source text; otherwise only the structure is checked.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "notes_field"))
sys.path.insert(0, str(ROOT / "tools"))
import annotations_store  # noqa: E402
ANN = annotations_store.load()["verses"]
FORBIDDEN = ("المیسر", "الميسر", "تفسیر نور", "قرائتی", "تفسیر معاصر مختصر")
TAFSIR_DIR = Path(os.environ.get("TAFSIR_API_DIR", "/tmp/tapi/tafsir"))
from source_text import text_of
SHIA_DB_AVAILABLE = (Path(os.environ.get("SHIA_DIR", "/tmp/shia")) / "tafsir_namouneh.db").exists()
GROUNDED = {vid: [n for n in v["notes"] if n.get("kind") == "source-grounded-note"] for vid, v in ANN.items()}
GROUNDED = {k: v for k, v in GROUNDED.items() if v}
SHIA = {"mizan", "namuneh", "safi", "majma"}
EXTRA = {"zamakhshari", "razi"}  # sunni sources read from Sayedfares/tasmee3_books and OpenITI (see README)
SLUG = {"tabari": "ar-tafsir-al-tabari", "kathir": "ar-tafsir-ibn-kathir", "qurtubi": "ar-tafseer-al-qurtubi", "saadi": "ar-tafsir-as-saadi", "tahrir": "ar-tafseer-tahrir-al-tanwir"}


def test_fatiha_notes_are_source_grounded_and_capped():
    for n in range(1, 8):
        vid = f"1:{n}"
        notes = ANN[vid]["notes"]
        assert 1 <= len(notes) <= 4, vid
        assert len(GROUNDED[vid]) == len(notes) == 4, vid


def test_four_note_verses_are_balanced_two_shia_two_sunni():
    for vid, notes in GROUNDED.items():
        if len(notes) == 4:
            assert sum(n["tradition"] == "shia" for n in notes) == 2, vid
            assert sum(n["tradition"] == "sunni" for n in notes) == 2, vid
        else:
            traditions = {n["tradition"] for n in notes}
            assert len(notes) < 4 and traditions, vid


def test_maida_5_28_36_has_four_balanced_notes_and_preserves_source_rights():
    for ayah in range(28, 37):
        vid = f"5:{ayah}"
        notes = GROUNDED[vid]
        assert len(notes) == 4, vid
        assert sum(n["tradition"] == "shia" for n in notes) == 2, vid
        assert sum(n["tradition"] == "sunni" for n in notes) == 2, vid
        for note in notes:
            assert len(note["quote"].split()) >= 6, (vid, note["sourceId"])
            assert note["quote"] in note["evidence"], (vid, note["sourceId"])
            if note["sourceId"] in {"majma", "razi"}:
                assert "CC BY-NC-SA 4.0" in note["cite"], (vid, note["sourceId"])


def test_grounded_notes_have_quote_inside_evidence_and_no_forbidden_sources():
    for vid, notes in GROUNDED.items():
        assert len(notes) <= 4, vid
        texts = [" ".join(n["text"].split()) for n in notes]
        assert len(texts) == len(set(texts)), vid
        for n in notes:
            assert n["sourceId"] in SLUG or n["sourceId"] in SHIA or n["sourceId"] in EXTRA, (vid, n["sourceId"])
            assert n["tradition"] == ("shia" if n["sourceId"] in SHIA else "sunni"), vid
            assert n["quote"] and n["quote"] in n["evidence"], vid
            assert len(n["text"].split()) >= 12, vid
            for bad in FORBIDDEN:
                assert bad not in n["text"] + n["evidence"], (vid, bad)


def test_grounded_quotes_are_verbatim_in_local_source_when_available():
    if not TAFSIR_DIR.exists():
        import pytest
        pytest.skip("local tafsir clone not available")
    for vid, notes in GROUNDED.items():
        s, a = vid.split(":")
        for n in notes:
            if n["sourceId"] in EXTRA or n["sourceId"] == "majma":
                try:
                    text = text_of(n["sourceId"], int(s), int(a))
                except (OSError, KeyError):
                    continue  # OpenITI / Kashshaf files not available locally
            elif n["sourceId"] in SHIA:
                if not SHIA_DB_AVAILABLE:
                    continue
                text = text_of(n["sourceId"], int(s), int(a))
            else:
                text = json.loads((TAFSIR_DIR / SLUG[n["sourceId"]] / s / f"{a}.json").read_text(encoding="utf-8"))["text"]
            assert n["quote"] in text, (vid, n["sourceId"], n["quote"][:40])
