#!/usr/bin/env python3
"""Audit the confessional / chronological balance of the sources cited per verse.

Each cite string of every base-field entry and every extended-field entry in
``verse-dossier-extended-fields.json`` is put into exactly one bucket:

  sunni_classical   pre-1800 Sunni commentaries (Tabari, Qurtubi, Ibn Kathir, Razi ...)
  shia              Shia commentaries (al-Mizan, al-Safi, Tafsir Nemuna, Tabarsi, Tusi ...)
  islamic_modern    20th/21st-century commentaries and studies from the Muslim world
                    (Ibn Ashur, al-Sa'di, Sayyid Qutb, Mawdudi, Abdel Haleem, ...)
  western_academic  modern academic scholarship (journals, university presses, Neuwirth ...)
  other             everything that matches no rule (Quran / Bible references, urls only ...)

Shia works written in the 20th century (al-Mizan, Nemuna) count for ``shia`` only,
so the Shia share is never mistaken for the modern share and vice versa.

Usage:
    python3 quran/tools/audit_source_balance.py                 # whole file, per surah
    python3 quran/tools/audit_source_balance.py 1:1-1:7          # per verse
    python3 quran/tools/audit_source_balance.py 2:1-2:286 --min-shia 1 --min-modern 1
Exit code 1 when a verse of the requested range is below the thresholds.
"""
import argparse, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = ROOT / "static" / "verse-dossier-extended-fields.json"
BASE = ("notes", "context", "classical", "modern", "critical", "research")

RULES = [
    ("shia", ("الميزان", "المیزان", "الطباطبائي", "الصافي", "الصافی", "الفيض الكاشاني", "فیض کاشانی", "تفسير نمونه", "تفسیر نمونه",
              "مکارم", "مجمع البيان", "مجمع‌البیان", "الطبرسي", "طبرسی", "التبيان", "التبیان", "الطوسي", "طوسی", "نور الثقلين",
              "الأمثل")),
    ("western_academic", ("Neuwirth", "Sperl", "Stewart", "ZDMG", "Journal of Qur", "Bulletin of SOAS", "Oxford", "Cambridge",
                          "Brill", "Princeton", "Harvard", "Yale", "Routledge", "Tauris", "Edinburgh University", "Arkoun",
                          "Izutsu", "ایزوتسو", "Watt", "Rahman, Fazlur", "Fazlur Rahman", "Goldziher", "Nöldeke", "Motzki",
                          "Jeffery", "Donner", "Reynolds", "Sinai", "Böwering", "Madigan", "Wild,", "Mir, M", "Rippin",
                          "Martin Nguyen", "James Bellamy", "Yoshiko Oda", "Raymond K. Farrin", "Neal Robinson", "The Muslim World", "Journal of the American Oriental", "Davitashvili", "Toshihiko Izutsu", "Juan Cole", "Der Islam", "Faruk Tuncer", "Seyfeddin Kara", "Ilahiyat Studies")),
    ("islamic_modern", ("ابن عاشور", "التحرير والتنوير", "السعدي", "تيسير الكريم", "سيد قطب", "سید قطب", "في ظلال", "فی ظلال",
                        "مودودي", "مودودی", "Mawdudi", "Abdel Haleem", "عبدالحلیم", "رشيد رضا", "المنار", "محمد عبده",
                        "الشعراوي", "ابن عثيمين", "المختصر في التفسير", "أيسر التفاسير", "دراز", "Draz", "الأمين الشنقيطي",
                        "أضواء البيان", "Mustansir Mir", "Islahi", "اصلاحی", "شبلی", "Shabbir", "معارف القرآن", "مفتی محمد شفیع")),
    ("sunni_classical", ("الطبري", "جامع البيان", "القرطبي", "الجامع لأحكام", "ابن كثير", "تفسير القرآن العظيم", "البغوي",
                         "معالم التنزيل", "الرازي", "مفاتيح الغيب", "الزمخشري", "الكشاف", "الجرجاني", "دلائل الإعجاز",
                         "السيوطي", "الواحدي", "البيضاوي", "الألوسي", "ابن عطية", "الثعلبي", "الماوردي", "الجصاص")),
]
NAMES = ["sunni_classical", "shia", "islamic_modern", "western_academic", "other"]

def bucket(cite):
    for name, keys in RULES:
        if any(k in cite for k in keys):
            return name
    return "other"

def verse_entries(rec):
    for f in BASE:
        for it in rec.get(f, []):
            yield f, it
    for fid, blk in (rec.get("extendedFields") or {}).items():
        for it in blk.get("entries", []):
            yield fid, it

def count(rec):
    c = {n: 0 for n in NAMES}
    for _, it in verse_entries(rec):
        # one entry may cite several works: count each distinct bucket once
        parts = [p.strip() for p in re.split(r"[؛;]", it.get("cite", "")) if p.strip()]
        parts = [p for p in parts if not p.startswith(("http", "قرآن", "Matthew", "Genesis", "Bible"))] or parts
        seen = {bucket(p) for p in parts} or {"other"}
        for b in seen:
            c[b] += 1
    return c

def parse_range(spec, verses):
    if not spec:
        return list(verses)
    a, b = spec.split("-") if "-" in spec else (spec, spec)
    sa, aa = map(int, a.split(":")); sb, ab = map(int, b.split(":"))
    keys = [k for k in verses if (sa, aa) <= tuple(map(int, k.split(":"))) <= (sb, ab)]
    return sorted(keys, key=lambda k: tuple(map(int, k.split(":"))))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("range", nargs="?")
    ap.add_argument("--min-shia", type=int, default=0)
    ap.add_argument("--min-modern", type=int, default=0, help="islamic_modern + western_academic")
    ap.add_argument("--min-western", type=int, default=0)
    a = ap.parse_args()
    verses = json.loads(DATA.read_text(encoding="utf-8"))["verses"]
    keys = parse_range(a.range, verses)
    bad = []
    if a.range:
        print("verse " + " ".join(f"{n:>17}" for n in NAMES))
    agg = {}
    tot = {n: 0 for n in NAMES}
    for k in keys:
        c = count(verses[k])
        for n in NAMES:
            tot[n] += c[n]
        s = k.split(":")[0]
        agg.setdefault(s, {n: 0 for n in NAMES})
        for n in NAMES:
            agg[s][n] += c[n]
        if a.range:
            print(f"{k:<6}" + " ".join(f"{c[n]:>17}" for n in NAMES))
        if c["shia"] < a.min_shia or c["islamic_modern"] + c["western_academic"] < a.min_modern or c["western_academic"] < a.min_western:
            bad.append(k)
    if not a.range:
        print("surah " + " ".join(f"{n:>17}" for n in NAMES))
        for s, c in sorted(agg.items(), key=lambda kv: int(kv[0])):
            print(f"{s:<6}" + " ".join(f"{c[n]:>17}" for n in NAMES))
    classified = sum(tot[n] for n in NAMES[:-1]) or 1
    print("TOTAL " + " ".join(f"{tot[n]:>17}" for n in NAMES))
    print("share of classified: " + ", ".join(f"{n}={100*tot[n]/classified:.0f}%" for n in NAMES[:-1]))
    if bad:
        print("BELOW THRESHOLD:", ", ".join(bad))
        sys.exit(1)

if __name__ == "__main__":
    main()
