#!/usr/bin/env python3
"""Build a publication-safe copy of the Quran app's static assets.

The research workspace keeps source dossiers for editorial review. Release
assets are a separate tree: tafsir payloads and source-bound excerpts are never
included, regardless of their registry license status. External study links
remain available as links, not as embedded text.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
from pathlib import Path
from typing import Any


QUOTE_KEY_MARKERS = ("quote", "excerpt", "quotation", "passage", "verbatim")
CITATION_KEYS = {"cite", "citation", "source", "sourceid", "sourcetitle", "attribution"}
SOURCE_LINK_METADATA_FIELDS = {
    "id", "title", "author", "language", "tradition", "source", "sourceType", "sourceUrl",
    "studyUrl", "verseUrlTemplate", "studyLinkLabel", "version",
}
RELEASE_TAFSIR_SOURCE_IDS = {
    "ar_qe_arabic_moyassar", "ar_tabari_qurancom", "ar_qurtubi_qurancom", "fa_mizan_furqan",
    "ar_ibn_kathir_qurancom", "ar_baghawi_qurancom", "ar_jalalayn_qurancom", "ar_ibn_ashur",
    "en_tafheem_ul_quran", "en_maarif_ul_quran", "en_enlightening_commentary_vol7",
    "ar_tusi_tibyan", "ar_fayd_safi", "ar_fayruzabadi_greattafsirs", "ar_wasit_qurancom",
    "ar_tabarsi_majma", "ar_safi_furqan", "ar_razi_tafsir_api", "ar_zamakhshari_tafsir_api",
}
TAFSIR_SOURCE_CATALOG_IDS = {"current-cited", "requested-comparative", "ten-major-tafsirs"}
TAFSIR_LINK_CATALOG_IDS = {
    "shia-tibyan", "shia-majma", "shia-mizan", "shia-safi", "shia-nemouneh",
    "sunni-tabari", "sunni-ibn-kathir", "sunni-baghawi", "sunni-saadi", "sunni-muyassar",
}
TAFSIR_LINK_CATALOG_FIELDS = {
    "id", "title", "author", "language", "tradition", "era", "method", "status",
    "sourceUrl", "verseUrlTemplate", "directVerseLink", "libraryUrl",
}
RELEASE_REVIEW_NOTICE = (
    "متن و گزیدهٔ تفسیر و داده‌های پژوهشیِ منبع‌محور در بستهٔ انتشار قرار نمی‌گیرند؛ "
    "این تصمیمِ انتشار مستقل از وضعیتِ مجوزِ ثبت‌شده است."
)
RESTRICTED_SOURCE_DATA = {
    "scholar-application.json": {
        "version": 1, "notice": RELEASE_REVIEW_NOTICE, "batches": [], "method": None, "verses": {},
    },
    "scholar-bank.json": {
        "version": 1, "notice": RELEASE_REVIEW_NOTICE, "topics": [], "anchors": [],
    },
    "scholar-pilot.json": {
        "version": 1, "notice": RELEASE_REVIEW_NOTICE, "verses": {},
    },
    "verse-scholar-layer.json": {
        "version": 1, "notice": RELEASE_REVIEW_NOTICE, "anchors": {}, "pilot": [],
    },
}
RELEASE_JSON_ALLOWLIST = {
    "concept-lexicon.json",
    "offline-corpus.json",
    "offline-framework.json",
    "offline-topics.json",
    "research-topic-bank.json",
    "scholar-application.json",
    "scholar-bank.json",
    "scholar-pilot.json",
    "story-dossiers.json",
    "story-index.json",
    "surah-dossiers.json",
    "tafsir-catalog.json",
    "tafsir-sources.json",
    "topic-catalog.json",
    "verse-dossier-extended-fields-2.json",
    "verse-dossier-extended-fields.json",
    "verse-dossiers.json",
    "verse-scholar-layer.json",
    "verse-study-annotations.json",
}
RELEASE_STATIC_ALLOWLIST = {
    "app.js",
    "community-report.js",
    "quran-root-search.js",
    "quranic-corpus-morphology-0.4.txt",
    "index.html",
    "manifest.webmanifest",
    "mobile-release.js",
    "privacy.html",
    "styles.css",
    "sw.js",
    "icons/zehnyar-192.png",
    "icons/zehnyar-512.png",
    "icons/zehnyar-icon.svg",
    "licenses/CC-BY-SA-4.0.txt",
}
SKIPPED_DRAFT_ASSETS = {"icons/zehnyar-icon-candidate.png"}
RELEASE_VERSE_STUDY_SHARD_PATHS = {
    f"verse-study/{surah_id:03d}.json" for surah_id in range(1, 115)
}


def _is_quote_key(key: str) -> bool:
    normalized = key.casefold().replace("_", "").replace("-", "")
    return any(marker in normalized for marker in QUOTE_KEY_MARKERS)


def _has_nonempty_value(value: Any) -> bool:
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, dict):
        return any(_has_nonempty_value(child) for child in value.values())
    if isinstance(value, list):
        return any(_has_nonempty_value(child) for child in value)
    return False


def _normalize(value: str) -> str:
    value = value.casefold()
    value = re.sub(r"[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u08d4-\u08ff]", "", value)
    return re.sub(r"[\W_]+", " ", value, flags=re.UNICODE).strip()


def _load_registry(source_dir: Path) -> tuple[dict[str, dict[str, Any]], list[str]]:
    path = source_dir / "tafsir-sources.json"
    if not path.is_file():
        return {}, []
    registry = json.loads(path.read_text(encoding="utf-8"))
    records = registry.get("sources") if isinstance(registry, dict) else None
    if not isinstance(records, list):
        raise ValueError("The tafsir source registry must contain a sources list")
    sources: dict[str, dict[str, Any]] = {}
    for item in records:
        if not isinstance(item, dict) or not isinstance(item.get("id"), str) or not item["id"].strip():
            raise ValueError("Every tafsir registry source must have a non-empty string id")
        source_id = item["id"].strip()
        if source_id not in RELEASE_TAFSIR_SOURCE_IDS:
            raise ValueError(f"Unknown tafsir source id in release registry: {source_id}")
        if source_id in sources:
            raise ValueError(f"Duplicate tafsir source id in registry: {source_id}")
        sources[source_id] = item

    source_markers: set[str] = set()
    for source_id, source in sources.items():
        for value in (source_id, source.get("title"), source.get("author")):
            marker = _normalize(str(value or ""))
            if len(marker) >= 4:
                source_markers.add(marker)
    # Common short citations used in the dossier datasets; all source-bound
    # text is excluded, regardless of any license-status field in the registry.
    source_markers.update(
        _normalize(value)
        for value in (
            "طبری", "الطبري", "جامع البیان", "جامع البيان", "قرطبی", "القرطبي",
            "الجامع لأحکام القرآن", "الجامع لأحكام القرآن", "المیزان", "الميزان",
            "طباطبایی", "ابن کثیر", "ابن كثير", "تفسیر سعدی", "السعدي",
            "تفسیر نمونۀ", "تفسير نمونه", "تفسیر نمونه", "تفہیم القرآن", "تفهيم القرآن",
            "معارف القرآن", "الکشاف", "الكشاف", "زمخشری", "الزمخشري",
            "ابن عاشور", "التحرير والتنوير", "طوسی", "التبيان", "فیض کاشانی",
            "الصافي", "مجمع البيان", "الطبرسي", "الرازي", "مفاتيح الغيب",
            "التفسير الوسيط", "طنطاوي", "معالم التنزيل", "ابن كثير",
        )
    )
    return sources, sorted(source_markers, key=len, reverse=True)


def _registered_tafsir_payload_paths(sources: dict[str, dict[str, Any]]) -> set[str]:
    """Return only safe, registered source payload paths, all of which stay excluded."""
    paths: set[str] = set()
    for source_id, source in sources.items():
        raw_path = source.get("file")
        if raw_path is None:
            continue
        if not isinstance(raw_path, str) or not raw_path.strip():
            raise ValueError(f"Invalid tafsir payload path for source {source_id}")
        normalized = raw_path.replace(chr(92), "/")
        candidate = Path(normalized)
        parts = candidate.parts
        if candidate.is_absolute() or ".." in parts or "." in parts:
            raise ValueError(f"Unsafe tafsir payload path for source {source_id}: {raw_path}")
        if parts and parts[0] == "static":
            parts = parts[1:]
        if len(parts) < 2 or parts[0] != "tafsir":
            raise ValueError(f"Tafsir payload path must stay under static/tafsir: {raw_path}")
        paths.add(Path(*parts).as_posix())
    return paths


def _contains_unreviewed_marker(value: Any, markers: list[str]) -> bool:
    if not isinstance(value, str) or not value:
        return False
    normalized = _normalize(value)
    return any(marker and marker in normalized for marker in markers)


def _is_citation_key(key: str) -> bool:
    normalized = key.casefold().replace("_", "").replace("-", "")
    return (
        normalized in CITATION_KEYS
        or normalized.startswith("source")
        or normalized.endswith(("cite", "citation"))
    )


def _has_unreviewed_source_data(value: Any, _sources: dict[str, dict[str, Any]], markers: list[str]) -> bool:
    """Reject any source-bound material; tafsir text is never included by policy."""
    if isinstance(value, str):
        return _contains_unreviewed_marker(value, markers)
    if isinstance(value, list):
        return any(_has_unreviewed_source_data(child, _sources, markers) for child in value)
    if not isinstance(value, dict):
        return False

    if value.get("sourceId") is not None:
        return True
    if any(_is_quote_key(key) and _has_nonempty_value(child) for key, child in value.items()):
        return True
    if any(_is_citation_key(key) and _has_nonempty_value(child) for key, child in value.items()):
        return True
    for key, child in value.items():
        normalized_key = key.casefold().replace("_", "").replace("-", "")
        if normalized_key in {"sources", "sourceids"} and _has_nonempty_value(child):
            return True
        if _has_unreviewed_source_data(child, _sources, markers):
            return True
    return False


def _sanitize_verse_study_shard(
    shard: Any,
    sources: dict[str, dict[str, Any]],
    markers: list[str],
) -> dict[str, Any]:
    if not isinstance(shard, dict):
        return {"verses": {}}
    safe_shard = {}
    verses = shard.get("verses")
    safe_verses = {}
    if isinstance(verses, dict):
        for verse_id, record in verses.items():
            if _has_unreviewed_source_data(record, sources, markers):
                continue
            sanitized = sanitize_source_bound_data(record, sources, markers)
            if sanitized is not None:
                safe_verses[verse_id] = sanitized
    safe_shard["verses"] = safe_verses
    return safe_shard


def sanitize_source_bound_data(value: Any, sources: dict[str, dict[str, Any]], markers: list[str]) -> Any:
    """Remove source-linked records and direct quotation/excerpt fields."""
    if isinstance(value, list):
        result = []
        for item in value:
            sanitized = sanitize_source_bound_data(item, sources, markers)
            if sanitized is not None:
                result.append(sanitized)
        return result
    if isinstance(value, dict):
        if value.get("sourceId") is not None:
            return None
        if any(_is_quote_key(key) and _has_nonempty_value(child) for key, child in value.items()):
            # Do not ship an item containing quoted source text, even if the
            # surrounding object also contains editorial notes or metadata.
            return None
        if any(_is_citation_key(key) and _has_nonempty_value(child) for key, child in value.items()):
            return None
        if any(
            _contains_unreviewed_marker(child, markers)
            for key, child in value.items()
            if _is_citation_key(key)
        ):
            return None
        result: dict[str, Any] = {}
        for key, child in value.items():
            normalized_key = key.casefold().replace("_", "").replace("-", "")
            if _is_quote_key(key) or normalized_key in {"sources", "sourceids"}:
                continue
            sanitized = sanitize_source_bound_data(child, sources, markers)
            if sanitized is not None:
                result[key] = sanitized
        return result
    if isinstance(value, str) and _contains_unreviewed_marker(value, markers):
        return None
    return value


def _write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _safe_source_registry(
    source_dir: Path,
    sources: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    registry = json.loads((source_dir / "tafsir-sources.json").read_text(encoding="utf-8"))
    sanitized_sources = []
    for source_id, source in sources.items():
        item = {key: source[key] for key in SOURCE_LINK_METADATA_FIELDS if key in source}
        item["id"] = source_id
        for link_key in ("sourceUrl", "studyUrl", "verseUrlTemplate"):
            link = item.get(link_key)
            if link is not None and (not isinstance(link, str) or not link.startswith("https://")):
                raise ValueError(f"Unsafe {link_key} in tafsir registry: {source_id}")
        item["preload"] = False
        item["localAvailable"] = False
        item["releaseTextStatus"] = "publisher-choice-link-only"
        sanitized_sources.append(item)
    return {
        "version": registry.get("version", 1),
        "notice": "متن و گزیدهٔ تفسیر بنا به سیاستِ انتشار در برنامه گنجانده نشده است؛ این فهرست فقط فراداده و پیوندهای بیرونی را نگه می‌دارد.",
        "sources": sanitized_sources,
    }


def _safe_tafsir_catalog(source_dir: Path) -> dict[str, Any]:
    catalog = json.loads((source_dir / "tafsir-catalog.json").read_text(encoding="utf-8"))
    raw_collections = catalog.get("collections") if isinstance(catalog, dict) else None
    if not isinstance(raw_collections, list):
        raise ValueError("The tafsir catalog must contain a collections list")
    seen_collection_ids: set[str] = set()
    for item in raw_collections:
        if not isinstance(item, dict) or item.get("id") not in TAFSIR_SOURCE_CATALOG_IDS:
            raise ValueError("Unknown collection in the tafsir source catalog")
        if item["id"] in seen_collection_ids:
            raise ValueError(f"Duplicate collection in the tafsir source catalog: {item['id']}")
        seen_collection_ids.add(item["id"])
    collections = [item for item in raw_collections if item.get("id") == "ten-major-tafsirs"]
    if len(collections) != 1 or not isinstance(collections[0].get("items"), list):
        raise ValueError("The release requires exactly one ten-major-tafsirs link collection")
    source_collection = collections[0]
    items = []
    seen_ids: set[str] = set()
    for source_item in source_collection["items"]:
        if not isinstance(source_item, dict) or source_item.get("id") not in TAFSIR_LINK_CATALOG_IDS:
            raise ValueError("Unknown item in the release tafsir link catalog")
        item_id = str(source_item["id"])
        if item_id in seen_ids:
            raise ValueError(f"Duplicate item in the release tafsir link catalog: {item_id}")
        seen_ids.add(item_id)
        item = {key: source_item[key] for key in TAFSIR_LINK_CATALOG_FIELDS if key in source_item}
        for url_key in ("sourceUrl", "verseUrlTemplate", "libraryUrl"):
            url = item.get(url_key)
            if url is not None and (not isinstance(url, str) or not url.startswith("https://")):
                raise ValueError(f"Unsafe {url_key} in tafsir link catalog item {item_id}")
        items.append(item)
    safe_collection = {
        key: source_collection[key]
        for key in ("id", "title", "status")
        if key in source_collection
    }
    safe_collection["items"] = items
    return {
        "version": catalog.get("version", 1),
        "notice": "متن و گزیدهٔ تفسیر در این نسخه گنجانده نشده است؛ کاتالوگ فقط اطلاعات کتاب‌شناختی و پیوندهای مطالعهٔ بیرونی را عرضه می‌کند.",
        "collections": [safe_collection],
    }


def _safe_verse_dossiers(source_dir: Path) -> dict[str, Any]:
    original_path = source_dir / "verse-dossiers.json"
    original = json.loads(original_path.read_text(encoding="utf-8"))
    return {
        "version": original.get("version", 1),
        "notice": "پرونده‌های منبع‌محور و متنِ تفسیر بنا به سیاستِ انتشار در این نسخه گنجانده نشده‌اند.",
        "verses": {},
    }


def _safe_surah_dossiers(source_dir: Path) -> dict[str, Any]:
    """Publish Quran-derived indexes and study links, but no copied tafsir prose."""
    original = json.loads((source_dir / "surah-dossiers.json").read_text(encoding="utf-8"))
    corpus = json.loads((source_dir / "offline-corpus.json").read_text(encoding="utf-8"))
    verses_by_surah: dict[int, dict[int, str]] = {}
    verse_tokens: dict[str, set[str]] = {}
    corpus_frequency: dict[str, int] = {}
    diacritics = re.compile(r"[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u08d4-\u08ff]")
    letter_map = str.maketrans({"ٱ": "ا", "أ": "ا", "إ": "ا", "آ": "ا", "ى": "ی", "ي": "ی", "ئ": "ی", "ؤ": "و", "ة": "ه", "ك": "ک", "ـ": " ", "‌": " "})

    def normalized_tokens(value: Any) -> list[str]:
        text = diacritics.sub("", str(value or "")).translate(letter_map).lower()
        text = re.sub(r"[^\w\s\u0600-\u06ff]", " ", text)
        return [token for token in text.split() if token]

    for row in corpus.get("verses", []):
        if not isinstance(row, list) or len(row) < 3:
            continue
        surah_number, ayah_number, arabic = int(row[0]), int(row[1]), str(row[2])
        verses_by_surah.setdefault(surah_number, {})[ayah_number] = arabic
        key = f"{surah_number}:{ayah_number}"
        tokens = set(normalized_tokens(arabic))
        verse_tokens[key] = tokens
        for token in normalized_tokens(arabic):
            corpus_frequency[token] = corpus_frequency.get(token, 0) + 1

    surahs = {}

    def parsed_reference(value: Any, surah_number: int, verse_count: int) -> tuple[int, int] | None:
        match = re.fullmatch(r"(\d+):(\d+)(?:-(\d+))?", str(value or ""))
        if not match:
            return None
        reference_surah, start, end = match.groups()
        start_number = int(start)
        end_number = int(end or start)
        if int(reference_surah) != surah_number or start_number < 1 or end_number < start_number or end_number > verse_count:
            return None
        return start_number, end_number

    def safe_source_id(value: Any) -> str | None:
        source_id = str(value or "")
        return source_id if source_id in RELEASE_TAFSIR_SOURCE_IDS else None

    def exact_quran_word(surface: Any, reference: Any, surah_number: int, verse_count: int) -> tuple[str, str] | None:
        display = str(surface or "").strip()
        span = parsed_reference(reference, surah_number, verse_count)
        if not display or not re.search(r"[\u0600-\u06ff]", display) or not span:
            return None
        normalized = normalized_tokens(display)
        if len(normalized) != 1:
            return None
        ayah = span[0]
        if normalized[0] not in verse_tokens.get(f"{surah_number}:{ayah}", set()):
            return None
        return display, normalized[0]

    for raw_surah_id, raw_record in (original.get("surahs") or {}).items():
        if not isinstance(raw_record, dict) or not re.fullmatch(r"\d{1,3}", str(raw_surah_id)):
            continue
        surah_number = int(raw_surah_id)
        try:
            verse_count = int(raw_record.get("verseCount", 0))
        except (TypeError, ValueError):
            verse_count = 0
        if surah_number < 1 or surah_number > 114 or verse_count < 1:
            continue

        lexical_themes = []
        for theme in raw_record.get("themes", []) if isinstance(raw_record.get("themes"), list) else []:
            if not isinstance(theme, dict) or theme.get("kind") != "lexical-witness":
                continue
            references = [
                str(reference) for reference in (theme.get("references") or [])
                if parsed_reference(reference, surah_number, verse_count)
            ]
            witnesses = []
            for witness in theme.get("witnesses", []) if isinstance(theme.get("witnesses"), list) else []:
                if any(exact_quran_word(witness, reference, surah_number, verse_count) for reference in references):
                    witnesses.append(str(witness).strip())
            witnesses = list(dict.fromkeys(witnesses))
            title = str(theme.get("title") or "").strip()
            if not references or not witnesses or not title:
                continue
            try:
                count = max(0, int(theme.get("count", len(references)) or len(references)))
            except (TypeError, ValueError):
                count = len(references)
            lexical_themes.append({
                "kind": "lexical-witness",
                "title": title,
                "count": count,
                "witnesses": witnesses,
                "references": references,
            })

        vocabulary = []
        raw_vocabulary = raw_record.get("vocabulary", [])
        for item in raw_vocabulary if isinstance(raw_vocabulary, list) else []:
            if not isinstance(item, dict):
                continue
            item_reference = str(item.get("reference") or "")
            item_span = parsed_reference(item_reference, surah_number, verse_count)
            words = []
            for word in item.get("words", []) if isinstance(item.get("words"), list) else []:
                if not isinstance(word, dict):
                    continue
                reference = str(word.get("reference") or "")
                verified_word = exact_quran_word(word.get("surface"), reference, surah_number, verse_count)
                if not verified_word:
                    continue
                surface, normalized = verified_word
                span = parsed_reference(reference, surah_number, verse_count)
                if item_span and span and not (item_span[0] <= span[0] <= item_span[1]):
                    continue
                words.append({
                    "surface": surface,
                    "reference": reference,
                    "frequency": corpus_frequency.get(normalized, 1),
                })
            if words:
                vocabulary_item = {
                    "kind": "quran-word-index",
                    "reference": item_reference if item_span else words[0]["reference"],
                    "words": words,
                }
                source_id = safe_source_id(item.get("sourceId"))
                if source_id:
                    vocabulary_item["sourceId"] = source_id
                vocabulary.append(vocabulary_item)

        raw_ranges = []
        for point in raw_record.get("overview", []) if isinstance(raw_record.get("overview"), list) else []:
            if not isinstance(point, dict):
                continue
            reference = str(point.get("reference") or "")
            span = parsed_reference(reference, surah_number, verse_count)
            if span:
                raw_ranges.append((reference, span[0], span[1], safe_source_id(point.get("sourceId"))))
        raw_ranges.sort(key=lambda item: (item[1], item[2]))
        cursor = 1
        ranges_are_complete = bool(raw_ranges)
        for _, start, end, _ in raw_ranges:
            if start != cursor:
                ranges_are_complete = False
                break
            cursor = end + 1
        ranges_are_complete = ranges_are_complete and cursor == verse_count + 1
        if not ranges_are_complete:
            fallback_reference = f"{surah_number}:1-{verse_count}" if verse_count > 1 else f"{surah_number}:1"
            raw_ranges = [(fallback_reference, 1, verse_count, None)]

        # Some upstream mappings expose a single broad range for an entire
        # chapter. Add balanced text-reading stations, anchored where possible
        # at attested lexical witnesses; do not label the subdivisions as
        # tafsir section boundaries.
        if verse_count >= 3 and len(raw_ranges) < 3:
            original_ranges = list(raw_ranges)
            segments = [(start, end, source_id) for _, start, end, source_id in original_ranges]
            anchors = set()
            for theme in lexical_themes:
                for theme_reference in theme["references"]:
                    if span := parsed_reference(theme_reference, surah_number, verse_count):
                        anchors.add(span[0])
            for item in vocabulary:
                for word in item["words"]:
                    if span := parsed_reference(word["reference"], surah_number, verse_count):
                        anchors.add(span[0])
            while len(segments) < 3:
                candidates = [(end - start + 1, start, end, source_id) for start, end, source_id in segments if end - start >= 1]
                if not candidates:
                    break
                _, start, end, source_id = max(candidates)
                target = (start + end + 1) / 2
                legal_starts = [position for position in anchors if start < position <= end]
                split_at = min(legal_starts, key=lambda position: (abs(position - target), position)) if legal_starts else max(start + 1, min(end, int(target)))
                segments.remove((start, end, source_id))
                segments.extend(((start, split_at - 1, source_id), (split_at, end, source_id)))
                segments.sort(key=lambda part: part[0])
            raw_ranges = []
            for start, end, source_id in segments:
                unchanged_source_range = next((
                    candidate_source for _, candidate_start, candidate_end, candidate_source in original_ranges
                    if candidate_start == start and candidate_end == end
                ), None)
                reference = f"{surah_number}:{start}-{end}" if end > start else f"{surah_number}:{start}"
                raw_ranges.append((reference, start, end, unchanged_source_range or None))

        overview = []
        for reference, start, end, source_id in raw_ranges:
            range_witnesses = []
            for theme in lexical_themes:
                for theme_reference in theme["references"]:
                    theme_span = parsed_reference(theme_reference, surah_number, verse_count)
                    if not theme_span or not (start <= theme_span[0] <= end):
                        continue
                    range_witnesses.extend(theme["witnesses"])
            if not range_witnesses:
                range_witnesses = [
                    word["surface"]
                    for item in vocabulary
                    for word in item["words"]
                    if (span := parsed_reference(word["reference"], surah_number, verse_count))
                    and start <= span[0] <= end
                ]
            headings = list(dict.fromkeys(range_witnesses))[:12]
            if not headings:
                headings = ["آیاتِ این بازه را در متنِ قرآن بخوانید"]
            overview_item = {
                "kind": "quran-text-range",
                "reference": reference,
                "title": f"نقشهٔ آیاتِ {start} تا {end}",
                "headings": headings,
            }
            if source_id:
                overview_item["sourceId"] = source_id
            overview.append(overview_item)

        if not lexical_themes and vocabulary:
            lexical_themes = [{
                "kind": "quran-word-index",
                "title": "واژه‌های قرآنیِ این سوره",
                "count": sum(len(item["words"]) for item in vocabulary),
                "witnesses": list(dict.fromkeys(word["surface"] for item in vocabulary for word in item["words"])),
                "references": list(dict.fromkeys(word["reference"] for item in vocabulary for word in item["words"])),
            }]

        reflections = []
        raw_reflections = raw_record.get("reflections", [])
        for item in raw_reflections if isinstance(raw_reflections, list) else []:
            if not isinstance(item, dict):
                continue
            reference = str(item.get("reference") or "")
            source_id = safe_source_id(item.get("sourceId"))
            if source_id and parsed_reference(reference, surah_number, verse_count):
                reflections.append({
                    "kind": "source-link",
                    "reference": reference,
                    "sourceId": source_id,
                })
        if not reflections:
            first_source = next((item.get("sourceId") for item in overview if item.get("sourceId")), None)
            if first_source:
                reflections.append({"kind": "source-link", "reference": overview[0]["reference"], "sourceId": first_source})

        surahs[str(surah_number)] = {
            "name": str(raw_record.get("name", "")),
            "revelation": str(raw_record.get("revelation", "")),
            "verseCount": verse_count,
            "publicationMode": "quran-text-and-links-only",
            "overview": overview,
            "themes": lexical_themes,
            "vocabulary": vocabulary,
            "reflections": reflections,
        }

    return {
        "version": original.get("version", 1),
        "notice": (
            "نمایهٔ سوره در بستهٔ انتشار، بازه‌های آیات و شاهدهای واژگانیِ برگرفته از متنِ قرآن را نگه می‌دارد؛ "
            "متن، عنوان‌های نقل‌شده یا گزیده‌های تفسیر را بازنشر نمی‌کند. برای مطالعهٔ شرح و اقوال، پیوندِ منبعِ بیرونی را باز کنید."
        ),
        "surahs": surahs,
    }


def _safe_extended_dossier(source_dir: Path) -> dict[str, Any]:
    original = json.loads((source_dir / "verse-dossier-extended-fields.json").read_text(encoding="utf-8"))
    return {
        "schemaVersion": original.get("schemaVersion", 1),
        "title": original.get("title", "فیلدهای پژوهشیِ آیه"),
        "fields": original.get("fields", []),
        "verses": {},
    }


def _safe_verse_study_manifest(source_dir: Path) -> dict[str, Any]:
    original = json.loads((source_dir / "verse-study-annotations.json").read_text(encoding="utf-8"))
    source_shards = original.get("shards") if isinstance(original, dict) else None
    if not isinstance(source_shards, list):
        raise ValueError("The verse-study manifest must contain a shards list")
    shards = []
    seen_paths: set[str] = set()
    for value in source_shards:
        if not isinstance(value, str):
            raise ValueError("Every verse-study shard entry must be a string path")
        match = re.fullmatch(r"static/(verse-study/[0-9]{3}\.json)", value)
        if not match:
            raise ValueError(f"Unknown verse-study manifest input: {value}")
        relative_path = match.group(1)
        if relative_path not in RELEASE_VERSE_STUDY_SHARD_PATHS:
            raise ValueError(f"Verse-study shard is not on the release allowlist: {value}")
        if relative_path in seen_paths:
            raise ValueError(f"Duplicate verse-study shard entry: {value}")
        if not (source_dir / relative_path).is_file():
            raise ValueError(f"Verse-study shard listed by manifest is missing: {value}")
        seen_paths.add(relative_path)
        shards.append(value)
    return {
        "schemaVersion": original.get("schemaVersion", 1),
        "editorialMethod": "متن تفسیر و داده‌های دارای ارجاع منبع در بسته نیست؛ فقط ساختارِ خالی و داده‌های غیرمنبع‌محورِ پالایش‌شده باقی می‌ماند.",
        "coverageRange": "",
        "shards": shards,
    }


def _reset_generated_destination(destination: Path) -> None:
    marker = destination / ".zehnyar-publication-assets"
    if destination.is_symlink():
        raise RuntimeError(f"Refusing to replace a symbolic-link destination: {destination}")
    if destination.exists():
        if marker.is_file():
            shutil.rmtree(destination)
        elif destination.is_dir() and not any(destination.iterdir()):
            # Gradle may pre-create an empty declared output directory before
            # invoking its Exec task. Removing only an empty directory is safe.
            destination.rmdir()
        else:
            raise RuntimeError(f"Refusing to overwrite non-generated destination: {destination}")
    destination.mkdir(parents=True)


def prepare_release_static(source_dir: Path, destination: Path) -> dict[str, int]:
    source_dir = source_dir.resolve()
    destination = destination.resolve()
    if source_dir == destination or source_dir in destination.parents:
        raise ValueError("The release destination must not be inside the source static tree")
    sources, markers = _load_registry(source_dir)
    registered_tafsir_paths = _registered_tafsir_payload_paths(sources)
    safe_study_manifest = _safe_verse_study_manifest(source_dir)
    listed_shard_paths = {value.removeprefix("static/") for value in safe_study_manifest["shards"]}
    _reset_generated_destination(destination)
    skipped_tafsir_files = 0
    skipped_draft_assets = 0
    sanitized_shards = 0
    omitted_source_bound_records = 0
    restricted_source_payloads = 0

    for path in source_dir.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"Symbolic links are not accepted in publication assets: {path}")
        if not path.is_file():
            continue
        relative = path.relative_to(source_dir)
        relative_name = relative.as_posix()
        if relative.parts and relative.parts[0] == "tafsir":
            if relative_name not in registered_tafsir_paths:
                raise ValueError(f"Unregistered tafsir input is not allowed: {relative_name}")
            skipped_tafsir_files += 1
            continue
        if relative_name in SKIPPED_DRAFT_ASSETS:
            skipped_draft_assets += 1
            continue
        if relative.parts and relative.parts[0] == "verse-study":
            if relative_name not in RELEASE_VERSE_STUDY_SHARD_PATHS or relative_name not in listed_shard_paths:
                raise ValueError(f"Unexpected verse-study asset path: {relative_name}")
            shard = json.loads(path.read_text(encoding="utf-8"))
            source_verses = shard.get("verses", {}) if isinstance(shard, dict) else {}
            clean = _sanitize_verse_study_shard(shard, sources, markers)
            clean_verses = clean.get("verses", {})
            if isinstance(source_verses, dict) and isinstance(clean_verses, dict):
                omitted_source_bound_records += len(source_verses) - len(clean_verses)
            _write_json(destination / relative, clean)
            sanitized_shards += 1
            continue
        if relative_name in RESTRICTED_SOURCE_DATA:
            _write_json(destination / relative, RESTRICTED_SOURCE_DATA[relative_name])
            restricted_source_payloads += 1
            continue
        if relative_name == "verse-dossiers.json":
            _write_json(destination / relative, _safe_verse_dossiers(source_dir))
            continue
        if relative_name == "surah-dossiers.json":
            _write_json(destination / relative, _safe_surah_dossiers(source_dir))
            continue
        if relative_name == "verse-dossier-extended-fields.json":
            _write_json(destination / relative, _safe_extended_dossier(source_dir))
            continue
        if relative_name == "verse-dossier-extended-fields-2.json":
            _write_json(destination / relative, {"verses": {}})
            continue
        if relative_name == "verse-study-annotations.json":
            _write_json(destination / relative, safe_study_manifest)
            continue
        if relative_name == "tafsir-sources.json":
            _write_json(destination / relative, _safe_source_registry(source_dir, sources))
            continue
        if relative_name == "tafsir-catalog.json":
            _write_json(destination / relative, _safe_tafsir_catalog(source_dir))
            continue
        if path.suffix.lower() == ".json":
            if relative_name not in RELEASE_JSON_ALLOWLIST:
                raise ValueError(
                    f"Unreviewed JSON is not on the release allowlist: {relative_name}. "
                    "Review its redistribution basis before adding it to a release."
                )
            json.loads(path.read_text(encoding="utf-8"))
        elif relative_name not in RELEASE_STATIC_ALLOWLIST:
            raise ValueError(
                f"Unreviewed static asset is not on the release allowlist: {relative_name}. "
                "Review its redistribution basis before adding it to a release."
            )
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)

    (destination / ".zehnyar-publication-assets").write_text("generated\n", encoding="ascii")
    return {
        "skipped_tafsir_files": skipped_tafsir_files,
        "sanitized_verse_study_shards": sanitized_shards,
        "omitted_source_bound_records": omitted_source_bound_records,
        "restricted_source_payloads": restricted_source_payloads,
        "skipped_draft_assets": skipped_draft_assets,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path("static"), help="source static directory")
    parser.add_argument("--dest", type=Path, required=True, help="fresh generated output directory")
    args = parser.parse_args()
    stats = prepare_release_static(args.source, args.dest)
    print(
        "Prepared publication assets: "
        f"excluded {stats['skipped_tafsir_files']} tafsir payload file(s) by publication policy; "
        f"sanitized {stats['sanitized_verse_study_shards']} verse-study shard(s) and omitted "
        f"{stats['omitted_source_bound_records']} source-bound record(s); "
        f"replaced {stats['restricted_source_payloads']} source-derived catalog(s) with empty release schemas; "
        f"skipped {stats['skipped_draft_assets']} draft asset(s)."
    )


if __name__ == "__main__":
    main()
