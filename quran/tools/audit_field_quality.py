# -*- coding: utf-8 -*-
"""ممیزی کیفی فیلدهای پروندهٔ آیه برای «شوق و پژوهش».

استانداردها از README (پرسشِ راهنمای هر فیلد) و criteria/fields در
verse-dossier-extended-fields.json (question/acceptance/rejection) گرفته شده‌اند و
در اینجا به عیب‌های قابل‌اندازه‌گیری ترجمه شده‌اند. تغییری در داده نمی‌دهد.

  python3 quran/tools/audit_field_quality.py                # خلاصهٔ سوره‌به‌سوره
  python3 quran/tools/audit_field_quality.py --verse 31:12  # جزئیات یک آیه
  python3 quran/tools/audit_field_quality.py --md out.md    # گزارش مارک‌داون
"""
import json, re, sys, argparse, collections
from pathlib import Path

S = Path(__file__).resolve().parents[1] / 'static'
FILES = ('verse-dossiers.json', 'verse-dossier-extended-fields.json', 'verse-dossier-extended-fields-2.json')
BASE = ('notes', 'context', 'classical', 'modern', 'critical', 'research')

# معیار هر فیلد (پرسشِ راهنما) — برای گزارش
GUIDE = {
    'notes': 'ساختار و واژه‌ها چه می‌گویند؟',
    'context': 'آیه در سوره و مصحف کجاست؟',
    'classical': 'مفسران کهن چه گفتند؟',
    'modern': 'پژوهش و تفسیر امروز چه می‌گوید؟',
    'critical': 'چه پیش‌فرضی پنهان است و کجا باید ایستاد؟',
    'research': 'پرسش تازه کدام است؟',
}

# عیب‌ها: کد → (توضیح، الگو)
BOILER = [
    r'و این نکته در همین آیه', r'ترجمه یا موضعِ اجماعی نیست', r'در این خوانش', r'میدانِ زندهٔ پژوهش',
    r'مؤمن (?:امروز|این درس|از این)', r'در افق خوانش تازه', r'نقلِ مستقیمِ عربی از تفسیرِ کهن',
    r'در پرتوِ آیهٔ', r'پاسخِ محتمل را پیشاپیش', r'سورهٔ [^\s]+ در آن جایگاهی محوری', r'بدونِ دیدنِ این پیوند ناتمام',
    r'این خوانش را در سراسر سوره نگه می', r'راه سعادت را با همین نگاه', r'(?:می‌چیند|می‌خواند) و این نکته',
    r'خوانش تازه [“"]', r'پیشنهاد می‌کند [“"]', r'را در پیوند با .{0,40} در این',
]
RAW = [r'القول في تأويل', r'بسم الله الرحمن الرحيم\s*$']
STUTTER = re.compile(r'(?<![\u0621-\u06D3])([\u0621-\u06D3\u200c]{3,})\s+\1(?![\u0621-\u06D3])')
GAPS = [r'(?:^|\s)از\s+(?:با|در|نیز|را|که|و)(?![\u0621-\u06D3])', r'ِ\s+(?:خواند|دانست|گفت)(?![\u0621-\u06D3])',
        r'،\s*،|\(\s*[،؛]|\(\s*\)', r'(?:تفسیرِ|روایتِ|قولِ|نقلِ|گزارشِ|نظرِ)\s+(?:را|است|که|می)(?![\u0621-\u06D3])',
        r'شده\s+است(?:ند|یم|ید|ی|م)\b']
END_OK = tuple('.؟?!”»)')


def load():
    out = {}
    for n in FILES:
        for k, v in json.load(open(S / n))['verses'].items():
            out.setdefault(k, v)
    return out


def nw(t):
    return len(t.split())


def entries(r, f):
    return r.get(f, [])


def audit_record(r):
    """فهرست (field, code, snippet)."""
    issues = []
    for f in BASE:
        es = entries(r, f)
        for e in es:
            t = e['text']; pr = re.sub(r'«[^»]*»|“[^”]*”', '', t)
            if any(re.search(p, pr) for p in BOILER): issues.append((f, 'B', 'عبارت قالبی', t))
            if any(re.search(p, t) for p in RAW): issues.append((f, 'R', 'کپی خامِ عنوان/سرفصل تفسیر', t))
            if STUTTER.search(pr): issues.append((f, 'T', 'واژهٔ تکراریِ چسبیده', t))
            if any(re.search(p, pr) for p in GAPS): issues.append((f, 'G', 'نادستوری/ماشینی', t))
            if nw(t) < 14: issues.append((f, 'S', 'کوتاه‌تر از ۱۴ واژه', t))
        cites = [e['cite'] for e in es]
        texts = [e['text'] for e in es]
        if f in ('classical', 'modern', 'research') and len(es) >= 3 and len(set(cites)) == 1:
            issues.append((f, 'M', 'همهٔ مدخل‌ها یک ارجاع دارند (تک‌منبعی)', cites[0]))
        if f == 'classical':
            works = {c.split('،')[0] for c in cites}
            if len(works) < 2: issues.append((f, 'M', 'کمتر از دو منبعِ متمایز', ''))
        if f == 'critical':
            for e in es:
                if '؟' not in e['text']: issues.append((f, 'Q', 'پرسش نیست', e['text']))
    for fid, fld in (r.get('extendedFields') or {}).items():
        for e in fld.get('entries', []):
            t = e.get('text', '')
            for k in ('evidence', 'limit', 'cite'):
                if not str(e.get(k, '')).strip(): issues.append((fid, 'K', f'کلید {k} تهی', t))
            if any(re.search(p, t) for p in BOILER): issues.append((fid, 'B', 'عبارت قالبی', t))
            if any(re.search(p, t) for p in GAPS): issues.append((fid, 'G', 'نادستوری/ماشینی', t))
            if STUTTER.search(t): issues.append((fid, 'T', 'واژهٔ تکراری', t))
    return issues


CODES = 'BRTGSMQK'

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--verse'); ap.add_argument('--md'); ap.add_argument('--surah', type=int)
    a = ap.parse_args(); D = load()
    if a.verse:
        for f, c, why, t in audit_record(D[a.verse]): print(f, c, why, '|', t[:160])
        return
    per = collections.defaultdict(lambda: collections.Counter()); bad = collections.defaultdict(set); tot = collections.Counter()
    byfield = collections.defaultdict(collections.Counter); n = collections.Counter()
    for k, r in D.items():
        s = int(k.split(':')[0]); n[s] += 1
        iss = audit_record(r)
        for f, c, why, t in iss:
            per[s][c] += 1; byfield[f][c] += 1; bad[s].add(k)
    lines = ['| سوره | آیه | آیهٔ دارای عیب | ' + ' | '.join(CODES) + ' |', '|---|---|---|' + '---|' * len(CODES)]
    for s in sorted(n):
        if a.surah and s != a.surah: continue
        lines.append(f'| {s} | {n[s]} | {len(bad[s])} ({len(bad[s])*100//n[s]}٪) | ' + ' | '.join(str(per[s][c]) for c in CODES) + ' |')
    lines.append(''); lines.append('کل آیه‌ها: %d؛ آیهٔ دارای دست‌کم یک عیب: %d' % (len(D), sum(len(v) for v in bad.values())))
    lines.append('')
    lines.append('| فیلد | ' + ' | '.join(CODES) + ' |'); lines.append('|---|' + '---|' * len(CODES))
    for f, c in sorted(byfield.items(), key=lambda x: -sum(x[1].values())):
        lines.append(f'| {f} | ' + ' | '.join(str(c[x]) for x in CODES) + ' |')
    txt = '\n'.join(lines)
    if a.md: Path(a.md).write_text(txt + '\n')
    print(txt)

if __name__ == '__main__': main()
