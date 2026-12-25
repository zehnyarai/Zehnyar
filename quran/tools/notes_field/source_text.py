"""Load source texts for the notes field.

spa5k/tafsir_api at the pinned commit stores each surah as a JSON array. A few
local research mirrors expose per-ayah JSON files instead, so both layouts are
supported. OpenITI tafsirs are loaded from pinned/plain-text files and retain
source group ranges for citations.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sqlite3
from pathlib import Path

B = os.environ.get("TAFSIR_API_DIR", "/tmp/zehnyar-tapi/tafsir")
S = {
    "tabari": "ar-tafsir-al-tabari",
    "kathir": "ar-tafsir-ibn-kathir",
    "qurtubi": "ar-tafseer-al-qurtubi",
    "saadi": "ar-tafsir-as-saadi",
    "tahrir": "ar-tafseer-tahrir-al-tanwir",
}
API_EXTRA = {"razi": "tafsir-al-razi", "zamakhshari": "al-kashshaf-al-zamakhshari"}
TAFSIR_API_PIN = "311a038bf532fa84566ca1bb2cdbeb210da3d5ed"
FURQAN_PIN = "496a689fa8b5c0e082352022d0ad206e0c2801a9"

OPENITI_MAJMA_PIN = "f9d419f2d0ec90dd0270d23fb12665a8f064342e"
OPENITI_MAJMA_PATH = (
    "data/0548IbnHasanTabarsi/0548IbnHasanTabarsi.TafsirMajmacBayan/"
    "0548IbnHasanTabarsi.TafsirMajmacBayan.Tafsir04003-ara1"
)
OPENITI_MAJMA_SHA256 = "30b897fce546cd492ea5b337b32dfe6133a404d17181b9c68dcc7773dea2c662"
OPENITI_TUSI_PIN = "cc9beb0d9645e8cdce892556423b9926a127054f"
OPENITI_TUSI_PATH = (
    "data/0460ShaykhTusi/0460ShaykhTusi.Tibyan/"
    "0460ShaykhTusi.Tibyan.Tafsir04039-ara1"
)
OPENITI_TUSI_SHA256 = "2d2f7d2580943709fdac7f59924a1b8ba9996c10529cc07483e3b628f2d59384"
OPENITI_FAYD_PIN = "aef851961abf65f7cc4986a0fb420179d60f81c4"
OPENITI_FAYD_PATH = (
    "data/1091MuhammadMuhsinFaydKashani/1091MuhammadMuhsinFaydKashani.TafsirSafi/"
    "1091MuhammadMuhsinFaydKashani.TafsirSafi.Tafsir04041-ara1"
)
OPENITI_FAYD_SHA256 = "4811245d561da022eebb546f3dd715d39e26e39f2c0f171abd47c85369662f6d"
OPENITI_KATHIR_PIN = "e0eca0c7d148bdb0ba1487eefccd45ee12c04dd0"
OPENITI_KATHIR_PATH = (
    "data/0774IbnKathir/0774IbnKathir.TafsirQuran/"
    "0774IbnKathir.TafsirQuran.Tafsir01007-ara7"
)
OPENITI_KATHIR_SHA256 = "219c4f0962c114d34571f64fc211306838453f0eeb35e2e52ac43f3150ffe97c"

VERIFIED_API_BLOBS = {
    ("razi", 5, 29): "30bc0119fc3fffd9dd2c9a1801baea7d1e0cd46e",
    ("zamakhshari", 5, 33): "c08502947d9f91cb13ec9d449e3f734d58c78f67",
    ("zamakhshari", 5, 35): "b7e4d220d969f312d93f98c80c167c5a2cfc1e44",
}
VERIFIED_API_SURAH_BLOBS = {
    ("tabari", 9): "bcc4a01bc4f171e37308a4c493a6d1f064118083",
    ("saadi", 9): "a9c5b021da66cf4f67f4d8095b9b699c7eeb48b3",
}
VERIFIED_SHIA_DATABASE_SHA256 = {
    "mizan": "14dd09fe8f3e68c67707d598106646cce82d7cbdee75698e1268acf4f19abf12",
}

# ---- Shia DB sources (app-furqan/quran-app-data) ----
SHIA_DIR = os.environ.get("SHIA_DIR", "/tmp/shia")
SHIA = {
    "mizan": ("database/tafsir_almizan_fa.db", "content"),
    "mizan_ar": ("tafsir_almizan_ar.db", "content"),
    "safi": ("tafsir_safi_ar.db", "content"),
    "namuneh": ("tafsir_namouneh.db", "content"),
}
_cx: dict[str, sqlite3.Connection] = {}

# ---- OpenITI sources; each marker can map a group of adjacent ayahs ----
OITI = {
    "razi": os.environ.get(
        "OPENITI_RAZI",
        "/tmp/oiti_r/data/0606FakhrDinRazi/0606FakhrDinRazi.MafatihGhayb/"
        "0606FakhrDinRazi.MafatihGhayb.Tafsir01004-ara1",
    ),
    "majma": os.environ.get(
        "OPENITI_MAJMA",
        "/tmp/zehnyar-openiti/data/0548IbnHasanTabarsi/0548IbnHasanTabarsi.TafsirMajmacBayan/"
        "0548IbnHasanTabarsi.TafsirMajmacBayan.Tafsir04003-ara1",
    ),
    "ar_tusi_tibyan": os.environ.get(
        "OPENITI_TUSI",
        "/tmp/zehnyar-openiti-0475/data/0460ShaykhTusi/0460ShaykhTusi.Tibyan/"
        "0460ShaykhTusi.Tibyan.Tafsir04039-ara1",
    ),
    "ar_fayd_safi": os.environ.get(
        "OPENITI_FAYD",
        "/tmp/zehnyar-openiti-1100/data/1091MuhammadMuhsinFaydKashani/"
        "1091MuhammadMuhsinFaydKashani.TafsirSafi/"
        "1091MuhammadMuhsinFaydKashani.TafsirSafi.Tafsir04041-ara1",
    ),
    "kathir_openiti": os.environ.get(
        "OPENITI_KATHIR",
        "/tmp/zehnyar-openiti-0775/data/0774IbnKathir/0774IbnKathir.TafsirQuran/"
        "0774IbnKathir.TafsirQuran.Tafsir01007-ara7",
    ),
}
OPENITI_RANGE_SOURCES = {"majma", "ar_tusi_tibyan", "ar_fayd_safi", "kathir_openiti"}
EXTRA = {"zamakhshari", "razi", "majma", "ar_tusi_tibyan", "ar_fayd_safi", "kathir_openiti"}
ZAM_JSON = os.environ.get("ZAMAKHSHARI_JSON", "/tmp/t3m/al-kashshaf-al-zamakhshari.json")


def _api_slug(src: str) -> str:
    if src in API_EXTRA:
        return API_EXTRA[src]
    return S[src]


def _api_location(src: str, s: int | str, a: int | str) -> tuple[str | None, str]:
    """Return the local API file and its relative path, preferring ayah files."""
    slug = _api_slug(src)
    per_ayah = os.path.join(B, slug, str(s), f"{a}.json")
    if os.path.isfile(per_ayah):
        return per_ayah, f"tafsir/{slug}/{s}/{a}.json"
    per_surah = os.path.join(B, slug, f"{s}.json")
    if os.path.isfile(per_surah):
        return per_surah, f"tafsir/{slug}/{s}.json"
    return None, f"tafsir/{slug}/{s}.json"


def _api_text(src: str, s: int | str, a: int | str) -> str:
    path, _ = _api_location(src, s, a)
    if path is None:
        raise FileNotFoundError(os.path.join(B, _api_slug(src), str(s), f"{a}.json"))
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(raw, dict) and isinstance(raw.get("text"), str):
        return raw["text"]
    if isinstance(raw, list):
        ayah = int(a)
        for row in raw:
            if isinstance(row, dict) and int(row.get("ayah", -1)) == ayah:
                if int(row.get("surah", s)) != int(s):
                    continue
                text = row.get("text")
                if isinstance(text, str):
                    return text
        if 0 <= ayah - 1 < len(raw) and isinstance(raw[ayah - 1], dict):
            text = raw[ayah - 1].get("text")
            if isinstance(text, str):
                return text
    if isinstance(raw, dict):
        for key in (f"{s}:{a}", str(a), f"{s}.{a}"):
            value = raw.get(key)
            if isinstance(value, dict) and isinstance(value.get("text"), str):
                return value["text"]
            if isinstance(value, str):
                return value
    raise ValueError(f"Unrecognized tafsir_api JSON shape: {path}")


def _git_blob_sha(path: str) -> str:
    data = Path(path).read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def T(src: str, s: int | str, a: int | str) -> str:
    """Return the source text for a verse, preserving grouped-source bodies."""
    if src in S:
        return _api_text(src, s, a)
    if src in API_EXTRA:
        api_path, _ = _api_location(src, s, a)
        if api_path is not None:
            return _api_text(src, s, a)
        if src == "razi" and os.path.isfile(OITI["razi"]):
            return extra_text(src, int(s), int(a))
        if src == "zamakhshari" and os.path.isfile(ZAM_JSON):
            return extra_text(src, int(s), int(a))
        raise FileNotFoundError(os.path.join(B, API_EXTRA[src], str(s), f"{a}.json"))
    if src in EXTRA:
        return extra_text(src, int(s), int(a))
    raise KeyError(f"Unknown tafsir source: {src}")


def find(src: str, s: int, a: int, kw: str, w: int = 250, maxn: int = 3) -> None:
    text = T(src, s, a)
    for i, match in enumerate(re.finditer(kw, text)):
        print(f"[{src} {s}:{a} @{match.start()}]", text[max(0, match.start() - w):match.end() + w].replace("\n", " "))
        print("---")
        if i + 1 >= maxn:
            break


def _db(k: str) -> sqlite3.Connection:
    if k not in _cx:
        _cx[k] = sqlite3.connect(os.path.join(SHIA_DIR, SHIA[k][0]))
    return _cx[k]


def shia_block(src: str, s: int, a: int) -> tuple[str, int, int]:
    """Return text and actual verse span for DB-backed or OpenITI Shia sources."""
    if src in OPENITI_RANGE_SOURCES:
        lo, hi = oiti_range(src, s, a)
        return T(src, s, a), lo, hi
    c = _db(src)
    row = c.execute(
        "select content_id from ayah_mapping where surah_number=? and ayah_number=?",
        (s, a),
    ).fetchone()
    if not row:
        return "", a, a
    cid = row[0]
    text = c.execute(f"select {SHIA[src][1]} from content where content_id=?", (cid,)).fetchone()[0] or ""
    lo, hi = c.execute(
        "select min(ayah_number),max(ayah_number) from ayah_mapping where content_id=? and surah_number=?",
        (cid, s),
    ).fetchone()
    return text, lo, hi


def text_of(src: str, s: int, a: int) -> str:
    if src in SHIA or src in OPENITI_RANGE_SOURCES:
        return shia_block(src, s, a)[0]
    return T(src, s, a)


def source_provenance(src: str, s: int, a: int) -> str:
    """Describe the selected source and avoid asserting unverified rights."""
    if src in OPENITI_RANGE_SOURCES:
        config = {
            "majma": ("OpenITI/0550AH", OPENITI_MAJMA_PIN, OPENITI_MAJMA_PATH, OPENITI_MAJMA_SHA256, "OPENITI_MAJMA"),
            "ar_tusi_tibyan": ("OpenITI/0475AH", OPENITI_TUSI_PIN, OPENITI_TUSI_PATH, OPENITI_TUSI_SHA256, "OPENITI_TUSI"),
            "ar_fayd_safi": ("OpenITI/1100AH", OPENITI_FAYD_PIN, OPENITI_FAYD_PATH, OPENITI_FAYD_SHA256, "OPENITI_FAYD"),
            "kathir_openiti": ("OpenITI/0775AH", OPENITI_KATHIR_PIN, OPENITI_KATHIR_PATH, OPENITI_KATHIR_SHA256, "OPENITI_KATHIR"),
        }
        repo, pin, rel, expected, var = config[src]
        try:
            digest = hashlib.sha256(Path(OITI[src]).read_bytes()).hexdigest()
        except OSError:
            digest = ""
        if digest == expected:
            return (
                f"منبع: {repo}، commit {pin}، {rel}؛ SHA-256 با فایلِ پین‌شده منطبق است؛ "
                "metadata نسخهٔ ناقص و برگرفته از Altafsir را ثبت می‌کند؛ چاپ/صفحه و مجوزِ "
                "اقتباس/بازنشرِ متن در این بررسی احراز نشده‌اند."
            )
        got = digest or "فایل در دسترس نیست"
        return (
            f"منبع: فایلِ پیکربندی‌شدهٔ {var}؛ SHA-256 با نسخهٔ بررسی‌شدهٔ {repo} منطبق نیست "
            f"(expected {expected}, got {got})؛ انتسابِ نسخه و مجوزِ اقتباس/بازنشر احراز نشده است."
        )

    if src in API_EXTRA:
        api_path, rel = _api_location(src, s, a)
        if api_path is not None:
            expected = VERIFIED_API_BLOBS.get((src, int(s), int(a)))
            actual = _git_blob_sha(api_path)
            if expected and actual == expected:
                return (
                    f"منبع: spa5k/tafsir_api، commit {TAFSIR_API_PIN}، {rel}؛ Git blob {actual} "
                    "با فایلِ پین‌شده منطبق است؛ مجوز MIT مخزن به‌تنهایی حقوقِ مستقلِ متن/تصحیح/چاپ را ثابت نمی‌کند."
                )
            if expected:
                return (
                    f"منبع: فایلِ محلیِ spa5k/tafsir_api، {rel}؛ Git blob با pinِ {TAFSIR_API_PIN} "
                    f"منطبق نیست (expected {expected}, got {actual})؛ commitِ منبع در cite تأیید نمی‌شود "
                    "و حقوقِ مستقلِ متن احراز نشده است."
                )
            return (
                f"منبع: فایلِ محلیِ spa5k/tafsir_api، {rel}؛ blobِ این آیه در manifest راستی‌آزمایی نشده، "
                f"پس commitِ {TAFSIR_API_PIN} در cite تأیید نمی‌شود؛ مجوزِ مخزن به‌تنهایی حقوقِ مستقلِ متن/تصحیح/چاپ را ثابت نمی‌کند."
            )
        if src == "razi" and os.path.isfile(OITI["razi"]):
            return (
                "منبع: فایلِ fallback محلیِ OPENITI_RAZI (OpenITI-style؛ upstream/commitِ دقیق در این اجرا ثبت نشده)؛ "
                "حقوقِ اقتباس/بازنشرِ این نسخه احراز نشده است."
            )
        if src == "zamakhshari" and os.path.isfile(ZAM_JSON):
            return (
                "منبع: Sayedfares/tasmee3_books، فایلِ fallback محلی؛ upstream/commitِ دقیق در این اجرا ثبت نشده "
                "و مجوزِ متن در این بررسی احراز نشده است."
            )

    if src in S:
        api_path, rel = _api_location(src, s, a)
        if api_path is not None:
            expected = VERIFIED_API_SURAH_BLOBS.get((src, int(s)))
            if expected:
                actual = _git_blob_sha(api_path)
                if actual == expected:
                    return (
                        f"منبع: spa5k/tafsir_api، commit {TAFSIR_API_PIN}، {rel}؛ Git blob {actual} "
                        "با فایلِ پین‌شده منطبق است؛ مجوز MIT مخزن به‌تنهایی حقوقِ مستقلِ متن/تصحیح/چاپ را ثابت نمی‌کند."
                    )
                return (
                    f"منبع: فایلِ محلیِ spa5k/tafsir_api، {rel}؛ Git blob با pinِ {TAFSIR_API_PIN} "
                    f"منطبق نیست (expected {expected}, got {actual})؛ commitِ منبع در cite تأیید نمی‌شود "
                    "و حقوقِ مستقلِ متن احراز نشده است."
                )
            return (
                f"منبع: spa5k/tafsir_api، commit {TAFSIR_API_PIN}، {rel}؛ "
                "blobِ این فایل در manifest راستی‌آزمایی نشده؛ مجوز MIT مخزن به‌تنهایی حقوقِ مستقلِ متن/تصحیح/چاپ را ثابت نمی‌کند."
            )
    if src in SHIA:
        rel = SHIA[src][0]
        expected = VERIFIED_SHIA_DATABASE_SHA256.get(src)
        path = Path(SHIA_DIR) / rel
        try:
            actual = hashlib.sha256(path.read_bytes()).hexdigest()
        except OSError:
            actual = "فایل در دسترس نیست"
        if expected and actual == expected:
            return (
                f"منبع: app-furqan/quran-app-data، commit {FURQAN_PIN}؛ {rel}؛ "
                f"SHA-256 {actual} با فایلِ پین‌شده منطبق است؛ مجوز CC BY-ND 4.0 مخزن به‌تنهایی "
                "حقوقِ مستقلِ متن/ترجمه/تصحیح و بازنشرِ گزیده را ثابت نمی‌کند."
            )
        if expected:
            return (
                f"منبع: فایلِ محلیِ app-furqan/quran-app-data، {rel}؛ SHA-256 منطبق نیست "
                f"(expected {expected}, got {actual})؛ pinِ پایگاه در cite تأیید نمی‌شود و حقوقِ مستقلِ متن احراز نشده است."
            )
        return (
            f"منبع: app-furqan/quran-app-data، commit {FURQAN_PIN}؛ فایلِ پایگاهِ استخراج‌شده در "
            f"SHIA_DIR: {rel}؛ مخزن CC BY-ND 4.0 اعلام می‌کند، اما حقوقِ مستقلِ متن/تصحیح جداگانه احراز نشده است."
        )
    return ""


_extra: dict[str, dict] = {}


def _load_openiti(path: str) -> dict[tuple[int, int], tuple[str, int, int]]:
    data: dict[tuple[int, int], tuple[str, int, int]] = {}
    key: tuple[int, int, int] | None = None
    buf: list[str] = []
    marker = re.compile(r"^### \|\| \[(\d+)\.(\d+)(?:-(\d+))?\]")

    def flush() -> None:
        if key is None:
            return
        text = re.sub(r"\s+", " ", re.sub(r"\bms\d+\b", " ", " ".join(buf))).strip()
        for ayah in range(key[1], key[2] + 1):
            data[(key[0], ayah)] = (text, key[1], key[2])

    with open(path, encoding="utf-8") as stream:
        for line in stream:
            line = line.rstrip("\n")
            match = marker.match(line)
            if match:
                flush()
                key = (int(match.group(1)), int(match.group(2)), int(match.group(3) or match.group(2)))
                buf = []
                continue
            if line.startswith("### |") or line.startswith("#META#"):
                if line.startswith("### |"):
                    flush()
                    key = None
                    buf = []
                continue
            if key is None:
                continue
            if line.startswith("# "):
                buf.append(line[2:])
            elif line.startswith("~~"):
                buf.append(line[2:])
            elif line.strip():
                buf.append(line)
    flush()
    return data


def extra_text(src: str, s: int, a: int) -> str:
    if src not in _extra:
        if src == "zamakhshari":
            raw = json.loads(Path(ZAM_JSON).read_text(encoding="utf-8"))

            def own(key: str):
                value = raw.get(key)
                depth = 0
                while isinstance(value, str) and depth < 50:
                    key = value
                    value = raw.get(key)
                    depth += 1
                return (value or {}).get("text", "") if isinstance(value, dict) else ""

            _extra[src] = {
                tuple(map(int, key.split(":"))): re.sub(
                    r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"\[\[.*?\]\]", " ", own(key), flags=re.S))
                ).strip()
                for key in raw
                if ":" in key
            }
        else:
            _extra[src] = _load_openiti(OITI[src])
    value = _extra[src].get((s, a), "")
    return value[0] if isinstance(value, tuple) else value


def oiti_range(src: str, s: int, a: int) -> tuple[int, int]:
    extra_text(src, s, a)
    value = _extra[src].get((s, a))
    return (value[1], value[2]) if isinstance(value, tuple) else (a, a)
