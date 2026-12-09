"""Sharded store for the per-verse study layer.

The study layer used to be one 60 MB ``static/verse-study-annotations.json``, which is
above GitHub's recommended file size.  It now lives as one compact file per surah
(``static/verse-study/NNN.json``, content ``{"verses": {"s:a": {...}}}``) plus a small
manifest at the old path that carries the meta fields and the shard list.

Python tools and tests use ``load()`` / ``save()`` and see the same payload shape as
before (``schemaVersion``, ``editorialMethod``, ``coverageRange``, ``verses``).
The browser app reads the manifest and then every shard (see ``loadVerseStudies`` in
``static/app.js``).
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATIC = ROOT / "static"
MANIFEST = STATIC / "verse-study-annotations.json"
SHARD_DIR = STATIC / "verse-study"
SHARD_URL_PREFIX = "static/verse-study/"


def shard_name(surah: int) -> str:
    return f"{int(surah):03d}.json"


def _dump(obj, *, compact: bool) -> str:
    if compact:
        return json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "\n"
    return json.dumps(obj, ensure_ascii=False, indent=1) + "\n"


def load(manifest: Path | None = None) -> dict:
    """Return the merged payload (meta + all verses) in surah/ayah order."""
    manifest = Path(manifest) if manifest else MANIFEST
    meta = json.loads(manifest.read_text(encoding="utf-8"))
    if "verses" in meta:  # legacy single-file layout
        return meta
    verses: dict = {}
    for rel in meta["shards"]:
        part = json.loads((manifest.parent / rel.removeprefix("static/")).read_text(encoding="utf-8"))
        verses.update(part["verses"])
    payload = {k: v for k, v in meta.items() if k not in ("shards",)}
    payload["verses"] = verses
    return payload


def save(payload: dict, manifest: Path | None = None) -> list[str]:
    """Write payload as shards + manifest; returns the list of files that changed."""
    manifest = Path(manifest) if manifest else MANIFEST
    shard_dir = manifest.parent / "verse-study"
    shard_dir.mkdir(parents=True, exist_ok=True)
    by_surah: dict[int, dict] = {}
    for vid, entry in payload["verses"].items():
        by_surah.setdefault(int(vid.split(":")[0]), {})[vid] = entry
    changed: list[str] = []
    rels: list[str] = []
    for surah in sorted(by_surah):
        verses = dict(sorted(by_surah[surah].items(), key=lambda kv: int(kv[0].split(":")[1])))
        text = _dump({"verses": verses}, compact=True)
        path = shard_dir / shard_name(surah)
        rels.append(SHARD_URL_PREFIX + shard_name(surah))
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            path.write_text(text, encoding="utf-8")
            changed.append(path.name)
    for stale in shard_dir.glob("*.json"):
        if SHARD_URL_PREFIX + stale.name not in rels:
            stale.unlink()
            changed.append(stale.name)
    meta = {k: v for k, v in payload.items() if k != "verses"}
    meta["shards"] = rels
    text = _dump(meta, compact=False)
    if not manifest.exists() or manifest.read_text(encoding="utf-8") != text:
        manifest.write_text(text, encoding="utf-8")
        changed.append(manifest.name)
    return changed
