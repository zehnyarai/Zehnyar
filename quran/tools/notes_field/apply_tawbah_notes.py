#!/usr/bin/env python3
"""Apply the completed Tawbah notes (9:1–114) to the existing surah shard.

The source snapshots used to verify quotes must be available locally through the
TAFSIR_API_DIR, SHIA_DIR, and OPENITI_TUSI environment variables. This script
updates only the ``notes`` field; all other surah-9 fields and verses are kept.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
STATIC = ROOT / "static"
SHARD = STATIC / "verse-study" / "009.json"
sys.path.insert(0, str(HERE))

import notes_lib  # noqa: E402
import tawbah_data  # noqa: E402

EXPECTED_SOURCES = Counter(
    {"mizan": 1, "ar_tusi_tibyan": 1, "tabari": 1, "saadi": 1}
)


def main() -> None:
    payload = json.loads(SHARD.read_text(encoding="utf-8"))
    verses = payload.get("verses")
    if not isinstance(verses, dict):
        raise SystemExit(f"Invalid surah shard: {SHARD}")

    drafted = tawbah_data.batch(1, 114)
    expected_ids = {f"9:{ayah}" for ayah in range(1, 115)}
    if set(drafted) != expected_ids:
        raise SystemExit("The source draft must cover exactly Tawbah 9:1–114.")
    if not expected_ids.issubset(verses):
        raise SystemExit("The existing surah-9 shard is missing one or more target verses.")

    rendered: dict[str, list[dict]] = {}
    errors: list[str] = []
    for verse_id, notes in drafted.items():
        if Counter(note["src"] for note in notes) != EXPECTED_SOURCES:
            errors.append(f"{verse_id}: expected one note from each of four sources")
            continue
        for note in notes:
            if (note["s"], note["a"]) != (9, int(verse_id.split(":")[1])):
                errors.append(f"{verse_id}: note reference does not match its key")
                continue
            if not notes_lib.resolve(note):
                errors.append(f"{verse_id}: quote could not be matched to {note['src']}")
                continue
            if note["quote"] not in notes_lib.text_of(
                notes_lib.text_source(note), note["s"], note["a"]
            ):
                errors.append(f"{verse_id}: quote is not an exact source substring")
                continue
        if any(error.startswith(f"{verse_id}:") for error in errors):
            continue
        rendered[verse_id] = [notes_lib.entry(note) for note in notes]

    if errors:
        raise SystemExit("\n".join(errors))
    if len(rendered) != 114 or sum(map(len, rendered.values())) != 456:
        raise SystemExit("Unexpected Tawbah note count; no files were changed.")

    for verse_id, notes in rendered.items():
        verses[verse_id]["notes"] = notes

    SHARD.write_text(
        json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )
    print("Updated only the notes field for Tawbah 9:1–114 (114 verses, 456 notes).")
    print("All other verse fields and verses 9:115–129 were preserved.")
    print("Source-rights status remains under review; citations retain that warning.")


if __name__ == "__main__":
    main()
