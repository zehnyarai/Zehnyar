# -*- coding: utf-8 -*-
"""افزودنِ پرسشِ انتقادی (critical) و پرسشِ پژوهشی (research) آیه‌محور به آیه‌هایی که این دو فیلدشان خالی است.
python3 quran/tools/_add_cr.py quran/tools/cr/s2a.py [...]   (بدون --apply فقط گزارش)
فایل‌های داده: دیکشنری‌های C و R با کلید «سوره:آیه». هر مدخل ≥۱۴ واژه و «؟» دارد؛ ارجاعِ آن متنِ قرآنِ محلی + منابعِ تفسیریِ همان رکورد است."""
import importlib.util, json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from _fill_modern_moyassar import NAMES, ST, FILES, FA
LABEL = 'منابعِ مرتبط با این پرسش: '


def cites(r, cap):
    out = []
    for f in ('classical', 'notes', 'context', 'modern'):
        for e in r.get(f, []):
            c = e['cite']
            if c.startswith('قرآن،') or 'مقالهٔ پژوهشی' in c or c in out: continue
            if any(c.split('،')[0].split('؛')[0][:8] == o.split('،')[0].split('؛')[0][:8] for o in out): continue
            out.append(c)
    return out[:cap]


def main(paths, apply):
    C, R = {}, {}
    for p in paths:
        spec = importlib.util.spec_from_file_location('m', p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        C.update(getattr(m, 'C', {})); R.update(getattr(m, 'R', {}))
    for k, t in list(C.items()) + list(R.items()):
        assert '؟' in t and len(t.split()) >= 14, k
    data = {f: json.load(open(ST / f, encoding='utf-8')) for f in FILES}
    where = {}
    for f in FILES:
        for k in data[f]['verses']: where.setdefault(k, f)
    n = collections = 0
    for fld, src in (('critical', C), ('research', R)):
        for k, t in src.items():
            f = where[k]; r = data[f]['verses'][k]
            if r.get(fld): continue
            s, a = k.split(':')
            quran = f'قرآن، {NAMES[int(s)-1]} {(s + ":" + a).translate(FA)}؛ متن عثمانی و ترجمهٔ فولادوندِ محلی'
            cs = cites(r, 6 if fld == 'critical' else 3)
            cite = quran + ('؛ ' + LABEL + '؛ '.join(cs) if cs else '')
            r.setdefault(fld, []).append({'text': t, 'cite': cite}); n += 1
    print('added', n)
    if apply:
        for f, d in data.items():
            head = (ST / f).read_text(encoding='utf-8')[:200]
            raw = json.dumps(d, ensure_ascii=False, indent=1) if head.startswith('{\n') else json.dumps(d, ensure_ascii=False, separators=(',', ':'))
            (ST / f).write_text(raw, encoding='utf-8')
        print('applied')


if __name__ == '__main__':
    main([a for a in sys.argv[1:] if not a.startswith('--')], '--apply' in sys.argv)
