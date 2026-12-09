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
ANN = json.loads((ROOT / "static" / "verse-study-annotations.json").read_text(encoding="utf-8"))["verses"]
FORBIDDEN = ("المیسر", "الميسر", "تفسیر نور", "قرائتی", "تفسیر معاصر مختصر")
TAFSIR_DIR = Path(os.environ.get("TAFSIR_API_DIR", "/tmp/tapi/tafsir"))
GROUNDED = {vid: [n for n in v["notes"] if n.get("kind") == "source-grounded-note"] for vid, v in ANN.items()}
GROUNDED = {k: v for k, v in GROUNDED.items() if v}
SLUG = {"tabari": "ar-tafsir-al-tabari", "kathir": "ar-tafsir-ibn-kathir", "qurtubi": "ar-tafseer-al-qurtubi", "saadi": "ar-tafsir-as-saadi"}


def test_fatiha_notes_are_source_grounded_and_capped():
    for n in range(1, 8):
        vid = f"1:{n}"
        notes = ANN[vid]["notes"]
        assert 1 <= len(notes) <= 4, vid
        assert len(GROUNDED[vid]) == len(notes), vid


def test_grounded_notes_have_quote_inside_evidence_and_no_forbidden_sources():
    for vid, notes in GROUNDED.items():
        assert len(notes) <= 4, vid
        texts = [" ".join(n["text"].split()) for n in notes]
        assert len(texts) == len(set(texts)), vid
        for n in notes:
            assert n["sourceId"] in SLUG, (vid, n["sourceId"])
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
            text = json.loads((TAFSIR_DIR / SLUG[n["sourceId"]] / s / f"{a}.json").read_text(encoding="utf-8"))["text"]
            assert n["quote"] in text, (vid, n["sourceId"], n["quote"][:40])
