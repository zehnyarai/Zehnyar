# -*- coding: utf-8 -*-
"""حذفِ حواشی و مطالبِ بی‌ربط از شش فیلدِ پایهٔ پروندهٔ آیه (همهٔ ۱–۱۱۴).

قواعدِ قابل‌ممیزی (هیچ متنی ساخته نمی‌شود؛ فقط حذف یا برشِ دُم/سرِ قالبی):
  G  یادداشتِ خلأ بی‌محتوا («شرح مستقلی ندارد»، «در دست نیست» …)
  C  ارجاعِ عمومی که به آیه وابسته نیست (یک مقاله/کتاب برای صدها آیه یا «برگرفته از مضمونِ همین آیه»)
  S  جملهٔ قالبی/دستورِ تحریری: همان جمله (پس از حذفِ نقل‌قول، شماره و نام سوره) در ≥ ۵ جای متفاوت قرآن
     یا در ≥ ۸ آیهٔ همان سوره تکرار شده باشد. جملهٔ قالبی بریده می‌شود؛ نقل‌قولِ عربیِ درون‌آیه می‌ماند.
  D  تکرارِ عینِ یک بند در همان آیه (در فیلد/فیلدهای دیگر)
  E  بندی که پس از برش کمتر از ۶ واژه یا بی‌محتوا بماند
اجرا: python3 quran/tools/prune_irrelevant.py [--apply] [--samples N]
"""
import argparse, collections, json, random, re, sys
from pathlib import Path

ST = Path(__file__).resolve().parents[1] / 'static'
FILES = ('verse-dossiers.json', 'verse-dossier-extended-fields.json', 'verse-dossier-extended-fields-2.json')
BASE = ('notes', 'context', 'classical', 'modern', 'critical', 'research')
DIA = re.compile(r'[\u064b-\u065f\u0670\u06d6-\u06ed\u0640]')
DIGITS = re.compile(r'[0-9\u06f0-\u06f9\u0660-\u0669]+')
VREF = re.compile(r'[0-9\u06f0-\u06f9\u0660-\u0669]+\s*[:：]\s*[0-9\u06f0-\u06f9\u0660-\u0669]+')
SURAH_W = re.compile(r'(?:^|\s)سوره(?![\u0621-\u06d3])')
QUOTE = re.compile(r'«[^»]*»|“[^”]*”|﴿[^﴾]*﴾|"[^"]*"')
GAP = re.compile(r'شرح مستقلی|شرحِ مستقلی|در دست نیست|در دسترسِ این بسته نیست|به دست نیامد|به‌دست نیامد|برنگرداند|مقابله‌شده‌ای|واکشی نشده|متنِ آنلاینِ مقابله|شرحِ جداگانهٔ این منبع|یافت نشد|مدخلِ تفسیریِ جداگانه')
SEP = re.compile(r'(?<=[.؟!؛?])\s+')
MARK = '\ue000'
IMP = re.compile(r'(?:ندان|ندانید|نخوان|نخوانید|نگیر|نگیرید|نساز|نسازید|نکن|نکنید|مگیر|بدان|بدانید|بخوان|بخوانید|بسنج|بسنجید|بنویس|بنویسید|ثبت کن|ثبت کنید|جدا کن|جدا کنید|جدا نگه دار|مقابله کن|مقابله کنید|بررسی کن|بررسی کنید|ردیابی کنید|نشمار|نشمارید|نپندار|بپرهیز|بپرهیزید|پُر نکن|بیاور|بنگر|نده|نباید فراتر از دلیل گسترش نده)\s*[.؛]?\s*$')


def key(v):
    s, a = v.split(':'); return int(s), int(a)


def load():
    return {n: json.load(open(ST / n, encoding='utf-8')) for n in FILES}


def surah_names():
    c = json.load(open(ST / 'offline-corpus.json', encoding='utf-8'))
    return sorted({r[4] for r in c['verses']}, key=len, reverse=True)


NAMES = None


def skel(t):
    t = QUOTE.sub(' ', t); t = DIA.sub('', t); t = DIGITS.sub('', t)
    for n in NAMES:
        t = t.replace(n, '')
    t = re.sub(r'[^\u0621-\u06d3\u200c ]+', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()


def segs(text):
    """متن را به قطعه‌های (نوع, متن) می‌شکند: 'q' نقل‌قول، 's' جمله."""
    out = []; pos = 0
    for m in QUOTE.finditer(text):
        if m.start() > pos: out.append(('t', text[pos:m.start()]))
        out.append(('q', m.group(0))); pos = m.end()
    if pos < len(text): out.append(('t', text[pos:]))
    return out


def pieces(text):
    """فهرست قطعه‌های قابل‌داوری؛ هر نقل‌قولِ بلند مستقل است و متنِ پیرامونش جمله‌جمله."""
    res = []
    for kind, s in segs(text):
        if kind == 'q': res.append(('q', s)); continue
        for p in SEP.split(s):
            if p.strip(): res.append(('s', p))
    return res


def build_df(data):
    """skeleton → (تعداد «رانِ» آیه‌ها در کل قرآن، شمارش آیه‌ها به تفکیک سوره)."""
    runs = collections.Counter(); per = collections.defaultdict(collections.Counter); sper = collections.defaultdict(collections.Counter); last = {}
    allv = {}
    for fn, d in data.items():
        for vid, r in d['verses'].items(): allv.setdefault(vid, []).append(r)
    for vid in sorted(allv, key=key):
        s, a = key(vid); seen = set(); raws = {}
        for r in allv[vid]:
            for f in BASE + ('ext',):
                for e in (r.get(f, []) if f != 'ext' else [x for fl in (r.get('extendedFields') or {}).values() for x in fl.get('entries', [])]):
                    for k, p in pieces(e['text']):
                        if k == 's':
                            sk = skel(p)
                            if len(sk.split()) >= 3: seen.add(sk); raws[sk] = p
        for sk in seen:
            per[sk][s] += 1
            if SURAH_W.search(raws.get(sk, '')): sper[sk][s] += 1
            p = last.get(sk)
            if p and p[0] == s and a - p[1] <= 2: last[sk] = (s, a); continue
            runs[sk] += 1; last[sk] = (s, a)
    return runs, per, sper


def generic_cites(data):
    c = collections.Counter()
    for d in data.values():
        for r in d['verses'].values():
            for f in BASE + ('ext',):
                for e in (r.get(f, []) if f != 'ext' else [x for fl in (r.get('extendedFields') or {}).values() for x in fl.get('entries', [])]):
                    if not VREF.search(e.get('cite', '')): c[DIGITS.sub('#', e.get('cite', ''))[:120]] += 1
    return {k for k, v in c.items() if v >= 120}


def clean_text(text, runs, per, sper, stats):
    out = []; prev_dropped = False
    for k, p in pieces(text):
        if k == 'q':
            nq = len(re.findall(r'[\u0621-\u06d3A-Za-z]+', p))
            if VREF.search(p) or (prev_dropped and nq < 12): stats['Q'] += 1; prev_dropped = True; continue
            out.append(p); prev_dropped = False; continue
        sk = skel(p)
        if prev_dropped and len(sk.split()) < 3: stats['F'] += 1; continue
        if SURAH_W.search(p) and len(sk.split()) >= 6 and max(sper[sk].values(), default=0) >= 3:
            stats['U'] += 1; prev_dropped = True; continue
        if GAP.search(p): stats['G'] += 1; prev_dropped = True; continue
        if IMP.search(p.strip()): stats['I'] += 1; prev_dropped = True; continue
        if len(sk.split()) >= 3 and (runs[sk] >= 5 or max(per[sk].values(), default=0) >= 8):
            stats['S'] += 1; prev_dropped = True; continue
        out.append(p.strip()); prev_dropped = False
    t = ' '.join(out); t = re.sub(r'»\s+\.', '»', t); t = re.sub(r'[؛،:]\s*$', '.', t)
    if t.count('«') != t.count('»') or t.count('“') != t.count('”'): stats['B'] += 1; return ''
    t = re.sub(r'\s*[:،؛]\s*(?=«)', ': ', t) if False else t
    t = re.sub(r'^[\s:،؛.\-–—]+', '', t); t = re.sub(r'«\s*[:،؛.]\s*', '«', t); t = re.sub(r'\s+', ' ', t).strip()
    return t


def words(t):
    n = len(re.findall(r'[\u0621-\u06d3A-Za-z]+', QUOTE.sub(' ', t)))
    if n >= 6: return n
    qs = [len(re.findall(r'[\u0621-\u06d3A-Za-z]+', q)) for q in QUOTE.findall(t)]
    return max(qs, default=0) if n <= 1 and max(qs, default=0) >= 12 else n


def norm_key(t): return re.sub(r'\s+', ' ', DIA.sub('', DIGITS.sub('', QUOTE.sub(lambda m: m.group(0), t)))).strip()


def dedupe_across(data, drop_from=6):
    """متنِ عیناً تکراری میان چند آیه: فقط نخستین آیه نگه داشته می‌شود؛ اگر در ≥drop_from آیه تکرار شده باشد (متنِ سوره‌ای/بلوکی) همه حذف می‌شود."""
    order = lambda v: tuple(int(x) for x in v.split(':'))
    occ = collections.defaultdict(list)
    for fn, d in data.items():
        for vid, r in d['verses'].items():
            for f in BASE:
                for i, e in enumerate(r.get(f, [])): occ[e['text'].strip()].append((order(vid), fn, vid, f))
            for fid, fl in (r.get('extendedFields') or {}).items():
                for e in fl.get('entries', []): occ[e['text'].strip()].append((order(vid), fn, vid, 'ext:' + fid))
    drop = set(); ndrop = 0
    for t, o in occ.items():
        if len({x[2] for x in o}) < 2: continue
        vs = sorted({x[2] for x in o}, key=order)
        gone = vs if len(vs) >= drop_from else vs[1:]
        drop.add((t, frozenset(gone)))
    gone_map = {t: g for t, g in drop}
    for fn, d in data.items():
        for vid, r in d['verses'].items():
            for f in BASE:
                if f in r:
                    new = [e for e in r[f] if vid not in gone_map.get(e['text'].strip(), ())]
                    ndrop += len(r[f]) - len(new); r[f] = new
            for fid, fl in list((r.get('extendedFields') or {}).items()):
                new = [e for e in fl.get('entries', []) if vid not in gone_map.get(e['text'].strip(), ())]
                ndrop += len(fl.get('entries', [])) - len(new); fl['entries'] = new
                if not new: del r['extendedFields'][fid]
    print('dedupe_across dropped', ndrop)


def run(apply, samples, show=()):
    global NAMES
    NAMES = surah_names()
    data = load(); dedupe_across(data); runs, per, sper = build_df(data); gen = generic_cites(data)
    stats = collections.Counter(); kept = collections.Counter(); drop_ex = collections.defaultdict(list); keep_ex = []
    for fn, d in data.items():
        for vid, r in d['verses'].items():
            seen = set()
            for f in BASE:
                if f not in r: continue
                new = []
                for e in r[f]:
                    stats['in'] += 1
                    cite_k = DIGITS.sub('#', e.get('cite', ''))[:120]
                    if e.get('kind') == 'source-coverage-note' or GAP.search(e['text']) and len(e['text']) < 320:
                        stats['G'] += 1; drop_ex['G'].append(e['text']); continue
                    if cite_k in gen or 'برگرفته از مضمون و عبارتِ همین آیه' in e.get('cite', ''):
                        stats['C'] += 1; drop_ex['C'].append(e['text']); continue
                    t = clean_text(e['text'], runs, per, sper, stats)
                    if words(t) < (8 if fn == 'verse-dossiers.json' else 14) or len(t.split()) < (8 if fn == 'verse-dossiers.json' else 14): stats['E'] += 1; drop_ex['E'].append(e['text']); continue
                    nk = norm_key(t)[:160]
                    if nk in seen: stats['D'] += 1; continue
                    seen.add(nk)
                    ne = dict(e); ne['text'] = t; new.append(ne); stats['out'] += 1; kept[f] += 1
                    if len(keep_ex) < 4000: keep_ex.append((vid, f, t))
                r[f] = new
            for fid in list((r.get('extendedFields') or {})):
                fl = r['extendedFields'][fid]; new = []; seen_e = set()
                for e in fl.get('entries', []):
                    stats['ext_in'] += 1
                    blob = e['text'] + ' ' + str(e.get('evidence', ''))
                    cite_k = DIGITS.sub('#', e.get('cite', ''))[:120]
                    if (e.get('kind') == 'source-coverage-note' or GAP.search(blob) or 'پوششِ منبع' in blob or 'برگرفته از فیلدِ' in blob
                            or 'گزیده‌ای از مدخلِ پایهٔ' in str(e.get('limit', '')) or cite_k in gen):
                        stats['ext_drop'] += 1; continue
                    t = clean_text(e['text'], runs, per, sper, stats)
                    if words(t) < 14 or len(t.split()) < 14: stats['ext_short'] += 1; continue
                    nk = norm_key(t)[:160]
                    if nk in seen_e: continue
                    seen_e.add(nk); ne = dict(e); ne['text'] = t; new.append(ne)
                if new:
                    fl['entries'] = new; fl['coverage'] = {'completed': len(new), 'required': 5}
                    fl['status'] = 'complete' if len(new) >= 5 else 'partial'
                    stats['ext_out'] += len(new)
                else:
                    del r['extendedFields'][fid]
            if 'sourceMix' in r:
                cites = [e.get('cite', '') for f in BASE for e in r.get(f, [])]
                for fld in (r.get('extendedFields') or {}).values():
                    cites += [e.get('cite', '') for e in fld.get('entries', [])]
                mix = []
                for it in r['sourceMix']:
                    n = sum(1 for c in cites if it['work'][:20] in c)
                    if n: mix.append({**it, 'entries': n})
                r['sourceMix'] = mix
            if 'coverageNote' in r or 'fieldCoverageStatus' in r:
                cnt = {f: len(r.get(f, [])) for f in BASE}
                lab = {'notes': 'نکات', 'context': 'سیاق', 'classical': 'کهن', 'modern': 'معاصر', 'critical': 'انتقادی', 'research': 'پژوهش'}
                summ = '، '.join(f'{lab[f]} {n}' for f, n in cnt.items())
                empty = [lab[f] for f, n in cnt.items() if not n]
                tail = ('؛ فیلدهای خالی (' + '، '.join(empty) + ') هنوز نیازمند پژوهشِ مستند‌اند و با متنِ قالبی پر نشده‌اند.') if empty else '.'
                old = r.get('fieldCoverageStatus', '') + r.get('coverageNote', '')
                if re.search(r'هر یک (?:سه|چهار|دست‌کم)|سه‌مدخلی|چهارمدخلی|پنج بندِ منبع‌دار|هرکدام پنج', old):
                    r['fieldCoverageStatus'] = f'پس از حذفِ بندهای بی‌ربط و قالبی، شمارِ مدخل‌های آیه‌محورِ باقی‌مانده: {summ}' + tail
                    r['coverageNote'] = 'این رکورد فقط بندهایی را نگه می‌دارد که به همین آیه مربوط‌اند و ارجاعِ مشخص دارند؛ فیلدِ بی‌ماده خالی و «نیازمند پژوهش» می‌ماند.'
    print(dict(stats)); print(dict(kept))
    emp = collections.Counter(); nv = collections.Counter()
    for fn, d in data.items():
        for vid, r in d['verses'].items():
            nv[fn] += 1
            for f in BASE:
                if f in r and not r[f]: emp[fn, f] += 1
    print({f'{k[0][:22]}:{k[1]}': v for k, v in emp.items()}, dict(nv))
    for v in show:
        for fn, d in data.items():
            r = d['verses'].get(v)
            if not r: continue
            print('#####', fn, v)
            for f in BASE:
                for e in r.get(f, []): print('  ', f, '|', e['text'][:300].replace('\n', ' '), '||', e.get('cite', '')[:60])
    random.seed(3)
    for c in 'GCE':
        print('==== dropped', c)
        for t in random.sample(drop_ex[c], min(samples, len(drop_ex[c]))): print('  -', t[:200].replace('\n', ' '))
    print('==== kept samples')
    for vid, f, t in random.sample(keep_ex, min(samples * 3, len(keep_ex))): print(' ', vid, f, t[:260].replace('\n', ' '))
    if apply:
        for fn, d in data.items():
            head = (ST / fn).read_text(encoding='utf-8')[:200]
            if head.startswith("{\n"): raw = json.dumps(d, ensure_ascii=False, indent=1)
            elif '", "' in head or '": ' in head: raw = json.dumps(d, ensure_ascii=False)
            else: raw = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
            (ST / fn).write_text(raw, encoding='utf-8')
        print('applied')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--apply', action='store_true'); ap.add_argument('--samples', type=int, default=6); ap.add_argument('--show', nargs='*', default=[])
    a = ap.parse_args(); run(a.apply, a.samples, a.show)
