# -*- coding: utf-8 -*-
"""حذفِ کاملِ «التفسير الميسر» از رکوردهای dossier.
- مدخل‌های notes/context/classical/modern (و مدخل‌های extendedFields) که منبعشان میسر است حذف می‌شوند.
- در مدخل‌های تحلیلی (critical/research/ext با ارجاعِ چندگانه) فقط ارجاعِ میسر از cite برداشته می‌شود.
- sourceMix و وضعیتِ پوشش بازسازی می‌شود. «الميسر» به معنای قمار (۲:۲۱۹، ۵:۹۰) دست نمی‌خورد.
python3 quran/tools/remove_moyassar.py [--apply]"""
import json, re, sys, pathlib
ST = pathlib.Path(__file__).resolve().parents[1] / 'static'
FILES = ['verse-dossiers.json', 'verse-dossier-extended-fields.json', 'verse-dossier-extended-fields-2.json']
BASE = ['notes', 'context', 'classical', 'modern', 'critical', 'research']
SRC = re.compile(r'(?:التفسير|التفسیر|تفسیرِ?|تفسیر)\s*(?:ال)?(?:ميسر|میسر|المیسر|الميسر|المیسّر)|المیسر|المیسّر|الميسر\s*،\s*مجمع|Moyassar|Muyassar|moyassar|muyassar|بغوی و میسر|ar_qe_arabic_moyassar')
# اشاره به میسر در متنِ مدخل (نه ارجاع)
TXT = re.compile(r'(?:و|،)\s*میسر\s+(?=هر دو|معنای)|المیسّر می‌گوید|المیسر:|میسّر پاسخ|تفسیرِ میسر')
CONT = re.compile(r'^\s*(?:ذیل آیه|QuranEnc|نسخهٔ|1\.0\.0)')
LABEL = 'منابعِ مرتبط با این پرسش: '
LAB = {'notes': 'نکات', 'context': 'سیاق', 'classical': 'کهن', 'modern': 'معاصر', 'critical': 'انتقادی', 'research': 'پژوهش'}


def is_moy(e):
    fr = e.get('cite', '').split('؛')
    return e.get('sourceId') == 'ar_qe_arabic_moyassar' or bool(SRC.search(fr[0])) or (not e.get('cite') and bool(SRC.search(e.get('text', ''))))


def strip_cite(c):
    out = []; skip_cont = False; label_pending = False
    for fr in c.split('؛'):
        if SRC.search(fr):
            if fr.strip().startswith(LABEL.strip()): label_pending = True
            skip_cont = True; continue
        if skip_cont and CONT.match(fr): continue
        skip_cont = False
        if label_pending and not fr.strip().startswith(LABEL.strip()):
            fr = ' ' + LABEL + fr.strip(); label_pending = False
        out.append(fr)
    s = '؛'.join(out).strip().strip('؛').strip()
    s = re.sub(r'؛\s*؛', '؛', s)
    return s.rstrip('؛ ').strip()


def clean_record(r, st):
    for f in BASE:
        new = []
        for e in r.get(f, []):
            if f in ('notes', 'context', 'classical', 'modern') and is_moy(e): st['del'] += 1; continue
            if SRC.search(e.get('text', '')) or TXT.search(e.get('text', '')): st['del_text'] += 1; continue
            if SRC.search(e.get('cite', '')) or e.get('sourceId') == 'ar_qe_arabic_moyassar':
                e = dict(e); e['cite'] = strip_cite(e['cite']); e.pop('sourceId', None); e.pop('sourceUrl', None); st['strip'] += 1
                if not e['cite'] or e['cite'].endswith(':'): e['cite'] = e['cite'].rstrip(': ') or 'قرآن، متن عثمانی و ترجمهٔ فولادوندِ محلی'
            new.append(e)
        if f in r: r[f] = new
    for fid, fl in list((r.get('extendedFields') or {}).items()):
        new = []
        for e in fl.get('entries', []):
            if is_moy(e) or SRC.search(e.get('text', '')) or SRC.search(str(e.get('evidence', ''))) or TXT.search(e.get('text', '')) or TXT.search(str(e.get('evidence', ''))): st['del_ext'] += 1; continue
            if SRC.search(e.get('cite', '')):
                e = dict(e); e['cite'] = strip_cite(e['cite']); st['strip'] += 1
            for k in ('evidence', 'limit'):
                if isinstance(e.get(k), str) and SRC.search(e[k]):
                    e = dict(e); e[k] = strip_cite(e[k]) if k == 'evidence' else e[k]
            new.append(e)
        if new:
            fl['entries'] = new; fl['coverage'] = {'completed': len(new), 'required': fl.get('coverage', {}).get('required', 5)}
            fl['status'] = 'complete' if len(new) >= 5 else 'partial'
        else: del r['extendedFields'][fid]
    if 'sourceMix' in r:
        cites = [e.get('cite', '') for f in BASE for e in r.get(f, [])]
        for fl in (r.get('extendedFields') or {}).values(): cites += [e.get('cite', '') for e in fl.get('entries', [])]
        r['sourceMix'] = [{**it, 'entries': sum(1 for c in cites if it['work'][:20] in c)} for it in r['sourceMix'] if not SRC.search(it['work'])]
        r['sourceMix'] = [it for it in r['sourceMix'] if it['entries']]
    for k, v in list(r.items()):
        if isinstance(v, str) and (SRC.search(v) or TXT.search(v) or re.search(r'،\s*میسر(?=\s*[)،])|و میسر(?=\s+را)', v)):
            v = re.sub(r'،\s*(?:التفسیر\s*)?(?:ال)?میسّر?(?=\s*[)،])|\s*و\s*(?:التفسیر\s*)?(?:ال)?میسّر?\b|،\s*میسر(?=\s*[)،])', '', v)
            r[k] = v; st['rec'] += 1
    fcs = r.get('fieldCoverageStatus', '')
    if fcs.startswith('پس از حذفِ') or SRC.search(fcs):
        cnt = {f: len(r.get(f, [])) for f in BASE}
        summ = '، '.join(f'{LAB[f]} {n}' for f, n in cnt.items()); empty = [LAB[f] for f, n in cnt.items() if not n]
        tail = ('؛ فیلدهای خالی (' + '، '.join(empty) + ') هنوز نیازمند پژوهشِ مستند‌اند و با متنِ قالبی پر نشده‌اند.') if empty else '.'
        r['fieldCoverageStatus'] = f'پس از حذفِ بندهای بی‌ربط و قالبی، شمارِ مدخل‌های آیه‌محورِ باقی‌مانده: {summ}' + tail


def main(apply):
    import collections
    st = collections.Counter(); data = {f: json.load(open(ST / f, encoding='utf-8')) for f in FILES}
    for f, d in data.items():
        for r in d['verses'].values(): clean_record(r, st)
    print(dict(st))
    if apply:
        for f, d in data.items():
            head = (ST / f).read_text(encoding='utf-8')[:200]
            raw = json.dumps(d, ensure_ascii=False, indent=1) if head.startswith('{\n') else json.dumps(d, ensure_ascii=False, separators=(',', ':'))
            (ST / f).write_text(raw, encoding='utf-8')
        print('applied')


if __name__ == '__main__':
    main('--apply' in sys.argv)
