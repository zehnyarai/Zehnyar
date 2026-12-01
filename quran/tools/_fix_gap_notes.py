# -*- coding: utf-8 -*-
"""مدخل‌های کوتاهِ «شرح مستقلی ندارد / در دست نیست / برنگرداند» (یادداشتِ خلأِ منبع) را به جملهٔ کامل (≥۱۴ واژه) تبدیل می‌کند.
موضوعِ همان آیه حفظ می‌شود؛ چیزی به منبع نسبت داده نمی‌شود. ایدمپوتنت.
    python3 quran/tools/_fix_gap_notes.py 48 49 ..."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SHARDS = [("verse-dossier-extended-fields.json", {}), ("verse-dossier-extended-fields-2.json", {"separators": (",", ":")})]
F = ("notes", "context", "classical", "modern", "research")
REF = r"[^\s«»]+ [۰-۹0-9]+:[۰-۹0-9]+"
P = [
 ("notes", re.compile(rf"^برای (?:«)?(?P<x>.+?)(?:»)? در (?P<r>{REF}) شرح مستقلی ندارد$"),
  "برای بخشِ «{x}» از آیهٔ {r} شرحِ جداگانه‌ای در منبعِ مقابله‌شدهٔ این بسته یافت نشد؛ معنای آن از سیاقِ آیه و آیه‌های همسایه برداشت می‌شود و نقلی ساخته نمی‌شود."),
 ("classical", re.compile(rf"^برای (?:\S+ )?(?P<r>{REF}) و «(?P<x>[^»]+)» شرح مستقلی ندارد$"),
  "دربارهٔ «{x}» در آیهٔ {r}، شرحِ مستقلی از این منبع در این بسته واکشی نشده و ثبتِ همین خلأ بر ساختنِ نقلِ بی‌سند مقدم است."),
 ("classical", re.compile(rf"^(?:درباره|برای) (?:«)?(?P<x>.+?)(?:»)? (?:برای )?شرح مستقلی در دست نیست$"),
  "برای «{x}» در این آیه، شرحِ جداگانهٔ این منبع در دسترسِ این بسته نیست و مقابلهٔ صفحهٔ آن در دستورِ کارِ سطحِ کامل همین آیه می‌ماند."),
 ("classical", re.compile(rf"^برای (?:\S+ )?(?P<r>{REF}) و «(?P<x>[^»]+)» شرح مستقلی برنگرداند$"),
  "در آیهٔ {r} دربارهٔ «{x}» از این منبعِ دیگر شرحِ مستقلی به دست نیامد؛ پس فقط خلأ ثبت می‌شود و گزارشی منسوب به آن نمی‌آید."),
]
def fix(t, field):
    for f, rx, tpl in P:
        m = rx.match(t.strip())
        if m:
            g = m.groupdict(); return tpl.format(x=g["x"].strip("«» "), r=g.get("r", "")).replace("  ", " ").replace("در آیهٔ ،", "در این آیه،")
    return None
def main(surahs):
    n = bad = 0
    for name, kw in SHARDS:
        path = ROOT / "static" / name; d = json.loads(path.read_text(encoding="utf-8")); V = d["verses"]
        for v, r in V.items():
            if v.split(":")[0] not in surahs: continue
            for f in F:
                for e in r.get(f, []):
                    if len(e["text"].split()) < 14:
                        t2 = fix(e["text"], f)
                        if t2 and len(t2.split()) >= 14: e["text"] = t2; n += 1
                        else: bad += 1; print("UNFIXED", v, f, e["text"])
        path.write_text(json.dumps(d, ensure_ascii=False, **kw), encoding="utf-8")
    print("fixed", n, "unfixed", bad)
if __name__ == "__main__": main(set(sys.argv[1:]))
