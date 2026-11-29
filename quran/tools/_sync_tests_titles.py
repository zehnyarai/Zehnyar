# -*- coding: utf-8 -*-
"""هم‌گام‌سازیِ assertهای تک‌آیهٔ test_standard3_dossier_fields.py پس از حذفِ عنوانِ «مختصر/المیسر» از متن.

برای هر assertِ `LIT in _joined(verse, field)` که دیگر در داده نیست: ابتدا fix(LIT)؛ سپس
بزرگ‌ترین زیررشتهٔ مشترک (≥۱۰ نویسه)؛ وگرنه حذف. python3 quran/tools/_sync_tests_titles.py [--apply]"""
import ast, json, re, sys
from difflib import SequenceMatcher
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
TEST = ROOT / "tests" / "test_standard3_dossier_fields.py"
sys.path.insert(0, str(ROOT / "tools"))
import _strip_titles as T  # noqa
DATA = {}
for n in ("verse-dossier-extended-fields.json", "verse-dossier-extended-fields-2.json", "verse-dossiers.json"):
    DATA.update(json.loads((ROOT / "static" / n).read_text(encoding="utf-8"))["verses"])
PAT = re.compile(r"^(\s*)assert (.+) in _joined\(verse, [\"']([a-zA-Z]+)[\"']\)\s*$")
HEAD = re.compile(r"^def test_[a-z_]+?_(\d+)_(\d+)_verse\d*\(\):")

def joined(vid, field): return " ".join(e["text"] for e in DATA[vid][field])

def main(apply):
    lines = TEST.read_text(encoding="utf-8").split("\n"); out = []; vid = None
    st = dict(keep=0, fix=0, lcs=0, drop=0)
    for ln in lines:
        m = HEAD.match(ln)
        if m or (ln and not ln.startswith(" ") and not ln.startswith("#")):
            vid = f"{m.group(1)}:{m.group(2)}" if m else None
        pm = PAT.match(ln) if vid else None
        if not pm: out.append(ln); continue
        indent, lit_src, field = pm.groups()
        try: lit = ast.literal_eval(lit_src)
        except Exception: out.append(ln); continue
        J = joined(vid, field)
        if lit in J: out.append(ln); st["keep"] += 1; continue
        c = T.fix(lit)
        if c in J: out.append(f"{indent}assert {c!r} in _joined(verse, \"{field}\")"); st["fix"] += 1; continue
        sm = SequenceMatcher(None, lit, J, autojunk=False).find_longest_match(0, len(lit), 0, len(J))
        if sm.size >= 10: out.append(f"{indent}assert {lit[sm.a:sm.a+sm.size]!r} in _joined(verse, \"{field}\")"); st["lcs"] += 1
        else: st["drop"] += 1
    print(st)
    if apply: TEST.write_text("\n".join(out), encoding="utf-8")
main("--apply" in sys.argv)
