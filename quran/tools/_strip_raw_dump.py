# -*- coding: utf-8 -*-
"""حذفِ دُمِ خام/قالبی از مدخل‌های پایهٔ یک سوره (استانداردِ «بدون کپیِ خام و بدون قالب»).

سه نوع دُم برید می‌شود (فقط از نخستین نشانه تا پایانِ مدخل؛ سرِ مستند حفظ می‌شود):
  R) کپیِ بریدهٔ سرفصل/متنِ عربیِ تفسیر:  «… و در <اثر> نوشته شده است: القول في تأويل …»
  B) دُمِ موعظه‌ایِ قالبی: «و همیشه این آیه …»، «و مؤمن امروز/از این پیوند …»، «در افق خوانش تازه …»،
     «و این نکته در همین آیهٔ X است»، «این خوانش را در سراسر سوره نگه می‌دارد …»
اگر پس از برش کمتر از ۱۴ واژه بماند، مدخل دست‌نخورده می‌ماند و گزارش می‌شود.

    python3 quran/tools/_strip_raw_dump.py --surah 32 [--surah 33 ...] [--dry]
"""
import argparse, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SHARDS = [("verse-dossier-extended-fields.json", {}), ("verse-dossier-extended-fields-2.json", {"separators": (",", ":")})]
FIELDS = ("notes", "context", "classical", "modern", "research")
AR = r"(?:القول في تأويل|قوله تعالى|بسم الله|\(\s*\d+\s*\)\s*(?:قال|يقول)|يقول تعالى ذكره)"
TAILS = [
    r"\s+و\s+(?:در\s+\S+(?:\s+\S+)?\s+)?نوشته\s+شده\s+است\s*:?\s*(?=" + AR + ")",
    r"\s+نوشته\s+شده\s+است\s*:?\s*(?=" + AR + ")",
    r"\s+و\s+همیشه\s+این\s+آیه",
    r"\s+و\s+مؤمن\s+(?:امروز|از\s+این|این\s+درس)",
    r"\s+و\s+در\s+افق\s+خوانش\s+تازه",
    r"\s+و\s+این\s+خوانش\s+را\s+در\s+سراسر\s+سوره",
    r"\s+و\s+این\s+نکته\s+در\s+همین\s+آیه",
    r"\s+و\s+پایان\s+این\s+بخش\s+با\s+.{0,60}\s+است\s+و\s+تفسیرِ\s+معاصرِ\s+شیعی\s+این\s+را\s+درس",
    r"\s+و\s+این\s+راستی\s+او",
    r"\s+و\s+آن\s+را\s+نگه\s+می‌دارد\s+و\s+می‌خواند",
]
TAIL_RE = [re.compile(t) for t in TAILS]
# نشانه‌هایی که دُمِ پایانیِ «می‌چیند/گزارش می‌کند» پس از برشِ R را تمیز می‌کنند
END_FIX = re.compile(r"\s+(?:را\s+)?(?:می‌چیند|می‌خواند|گزارش\s+(?:می‌کند|شده\s+است))\s*$")


def _finish(s):
    s = END_FIX.sub("", s.rstrip(" ،؛:")).rstrip(" ،؛:")
    return s if s.endswith((".", "؟", "”", "»", ")", "…")) else s + "."


def cut(t, tails=None):
    rxs = TAIL_RE if tails is None else tails
    pos = [m.start() for rx in rxs for m in [rx.search(t)] if m]
    return t if not pos else _finish(t[: min(pos)])


def candidates(t):
    """نامزدها به ترتیبِ ترجیح: برشِ کامل (R+B)، سپس فقط دُمِ قالبی (B)."""
    for rxs in (TAIL_RE, TAIL_RE[2:]):
        n = cut(t, rxs)
        if n != t and len(n.split()) >= 14:
            yield n


def norm(t):
    return re.sub(r"\s+", "", t)


def verse_texts(r):
    out = []
    for f in FIELDS + ("critical",):
        out += [e["text"] for e in r.get(f, [])]
    for fld in (r.get("extendedFields") or {}).values():
        out += [e.get("text", "") for e in fld.get("entries", [])]
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--surah", action="append", required=True); ap.add_argument("--dry", action="store_true")
    a = ap.parse_args(); want = set(a.surah)
    tot = dict(cut=0, same=0)
    for name, kw in SHARDS:
        p = ROOT / "static" / name; d = json.load(open(p, encoding="utf-8")); ch = False
        for vid, r in d["verses"].items():
            if vid.split(":")[0] not in want: continue
            seen = {norm(x) for x in verse_texts(r)}
            for f in FIELDS:
                for e in r.get(f, []):
                    t = e["text"]
                    n = next((c for c in candidates(t) if norm(c) not in seen), None)
                    if n is None: tot["same"] += 1; continue
                    seen.discard(norm(t)); seen.add(norm(n)); e["text"] = n; tot["cut"] += 1; ch = True
        if ch and not a.dry:
            p.write_text(json.dumps(d, ensure_ascii=False, **kw), encoding="utf-8")
    print(tot)

if __name__ == "__main__": main()
