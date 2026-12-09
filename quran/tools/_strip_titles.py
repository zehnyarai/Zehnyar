# -*- coding: utf-8 -*-
"""حذفِ عنوانِ دو تفسیر («المیسر»/«التفسیر المیسر» و «مختصر»/«تفسیرِ معاصرِ مختصر/آسان») از متنِ همهٔ فیلدها.

نام‌ها در جایگاه فاعل با «تفسیرِ معاصر» جایگزین می‌شوند تا جمله دستوری بماند.
فیلدهای ارجاعی (cite/evidence/reference/work/title/source…) دست‌نخورده می‌مانند.
python3 quran/tools/_strip_titles.py [--apply]"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import annotations_store  # noqa: E402
ROOT = Path(__file__).resolve().parents[1]
STATIC = ROOT / "static"
FILES = [("verse-dossier-extended-fields.json", dict(ensure_ascii=False), ""),
         ("verse-dossier-extended-fields-2.json", dict(ensure_ascii=False, separators=(",", ":")), ""),
         ("verse-dossiers.json", dict(ensure_ascii=False, indent=1), ""),
         ("verse-study-annotations.json", dict(ensure_ascii=False, indent=1), ""),
         ("surah-dossiers.json", dict(ensure_ascii=False, indent=2), "\n"),
         ("scholar-application.json", dict(ensure_ascii=False, indent=1), "")]
SKIP_KEYS = {"cite", "evidence", "reference", "work", "title", "source", "sources", "sourceMix", "citation", "url", "id"}
G = "تفسیرِ معاصر"
AR = r"(?<![\u0621-\u06D3\u200c])"
# مختصر در جایگاهِ نام: آغازِ متن/جمله یا پس از حرفِ ربط (نه صفتِ «مختصر»)
_MUKH_LEAD = r"(?:^|(?<=[:؛،.\-–—«»\)\]] )|(?<=\u200f)|(?<= و )|(?<= که )|(?<= با )|(?<= از )|(?<= نیز )|(?<= اما )|(?<= ولی )|(?<= پس )|(?<= سپس )|(?<= رِ شیعی و )|(?<= کهن و )|(?<= سعدی و )|(?<= این‌رو ))"
RULES = [
    (re.compile(r"تفسیرِ? معاصرِ? (?:مختصر|آسان|المیسر|الميسر)"), G),
    (re.compile(r"(?:التفسير|تفسير|التفسیر|تفسیرِ?) (?:الميسر|المیسر)"), G),
    (re.compile(AR + r"(?:الميسر|المیسر)(?![\u0621-\u06D3])"), G),
    (re.compile(_MUKH_LEAD + r"مختصر(?![\u0621-\u064F\u0651-\u06D3\u200c])(?!\s*(?:تر\b|است\b|بود\b))"), G),
    (re.compile(r"مختصرِ تفسیر|تفسیرِ مختصر|" + AR + r"المختصر(?![\u0621-\u06D3])"), G),
    # نامِ اثر در جایگاهِ مضاف‌الیه/مفعول؛ صفتِ «مختصر» (به‌طور مختصر، تمایلی مختصر، …) و صورت‌های مختصرا/مختصری حفظ می‌شود
    (re.compile(r"(?<!چند )(?<!تمایلی )(?<!گرفتن )(?<!طور )(?<![\[\u0621-\u06D3\u200c])مختصر(ِ?)(?![\u0621-\u064F\u0651-\u06D3\u200c])(?!\s*(?:تر\b|است\b|بود\b))"),
     lambda m: G + m.group(1)),
]
def fix(t):
    for rx, rep in RULES: t = rx.sub(rep, t)
    t = t.replace(G + "ِ " + G, G)
    return t.replace(G + " " + G, G).replace(G + "ِ " + G, G)

def walk(o, key=None):
    n = 0
    if isinstance(o, dict):
        for k in list(o):
            v = o[k]
            if k in SKIP_KEYS: continue
            if isinstance(v, str):
                nv = fix(v)
                if nv != v: o[k] = nv; n += 1
            else: n += walk(v, k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if isinstance(v, str):
                nv = fix(v)
                if nv != v: o[i] = nv; n += 1
            else: n += walk(v, key)
    return n

def main(apply):
    for name, kw, tail in FILES:
        p = STATIC / name
        sharded = name == "verse-study-annotations.json"
        d = annotations_store.load(p) if sharded else json.loads(p.read_text(encoding="utf-8")); n = walk(d)
        print(name, n)
        if apply and n:
            if sharded: annotations_store.save(d, p)
            else: p.write_text(json.dumps(d, **kw) + tail, encoding="utf-8")
if __name__ == "__main__": main("--apply" in sys.argv)
