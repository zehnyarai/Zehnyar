# -*- coding: utf-8 -*-
"""حذفِ «التفسير الميسر» از لایه‌های verse-study-annotations / scholar-application / surah-dossiers.
مدخلی که فقط به میسر منسوب است حذف می‌شود؛ در ارجاع‌های چندمنبعی فقط نامِ میسر برداشته می‌شود.
python3 quran/tools/remove_moyassar_layers.py [--apply]"""
import json, re, sys, collections, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from remove_moyassar import SRC, CONT, strip_cite
import annotations_store
ST = pathlib.Path(__file__).resolve().parents[1] / 'static'
FILES = ['verse-study-annotations.json', 'scholar-application.json', 'surah-dossiers.json']
MOY = 'ar_qe_arabic_moyassar'
AND = re.compile(r'\s*و\s*(?:التفسير الميسر|المیسر)(?:\s*\(نسخهٔ QuranEnc\))?|(?:التفسير الميسر|المیسر)(?:\s*\(نسخهٔ QuranEnc\))?\s*و\s*(?:ترجمهٔ\s*)?')
st = collections.Counter()


def fix_str(s):
    if not SRC.search(s): return s
    s2 = AND.sub('', s)
    if SRC.search(s2): s2 = strip_cite(s2)
    st['str'] += 1
    return s2


WORD = re.compile(r'طبری|قرطبی|المیزان|ابن|زمخشری|طوسی|طباطبایی|فخر|رازی|بغوی|سعدی|عاشور|قرائتی|مکارم|نمونه|کشاف|تبیان|مجمع|پژوهش|مقاله|Furqan|ترجمه|متن عربی|ساختار|سیاق|مقایسه')


def primary(d):
    if d.get('sourceId') == MOY: return True
    for k in ('evidence', 'reference', 'cite'):
        v = d.get(k)
        if isinstance(v, str) and SRC.search(v):
            if SRC.search(v.split('؛')[0]) and not AND.search(v.split('؛')[0]): return True
            if not WORD.search(strip_cite(AND.sub('', v))): return True
    return False


def walk(o, allow_delete):
    if isinstance(o, dict):
        for k in [k for k in o if k == MOY]: del o[k]; st['key'] += 1
        for k, v in list(o.items()):
            if isinstance(v, str): o[k] = fix_str(v)
            else: walk(v, allow_delete)
    elif isinstance(o, list):
        if o and all(isinstance(x, str) for x in o):
            n = len(o); o[:] = [x for x in o if x != MOY]; st['id'] += n - len(o)
            for i, x in enumerate(o): o[i] = fix_str(x)
            return
        if allow_delete:
            n = len(o); o[:] = [x for x in o if not (isinstance(x, dict) and primary(x))]; st['del'] += n - len(o)
        for x in o:
            if isinstance(x, (dict, list)): walk(x, allow_delete)
            elif isinstance(x, str): pass


def main(apply):
    for fn in FILES:
        p = ST / fn; sharded = fn == 'verse-study-annotations.json'
        raw = '' if sharded else p.read_text(encoding='utf-8')
        d = annotations_store.load(p) if sharded else json.loads(raw)
        walk(d, fn != 'scholar-application.json')
        print(fn, dict(st))
        if apply and sharded:
            annotations_store.save(d, p)
        elif apply:
            head = raw[:300]
            if head.startswith('{\n') or head.startswith('{\r\n'):
                ind = len(raw.split('\n')[1]) - len(raw.split('\n')[1].lstrip(' '))
                out = json.dumps(d, ensure_ascii=False, indent=ind)
            else: out = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
            if raw.endswith('\n'): out += '\n'
            p.write_text(out, encoding='utf-8')


if __name__ == '__main__':
    main('--apply' in sys.argv)
