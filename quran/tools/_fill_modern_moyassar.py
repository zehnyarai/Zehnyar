"""پرکردنِ فیلدِ «معاصر» برای آیه‌هایی که خالی مانده‌اند، با نقلِ عینیِ متنِ محلیِ التفسير الميسر (QuranEnc 1.0.0).
هیچ متنِ ساختگی نمی‌آید؛ فقط نقلِ عربیِ دست‌نخورده با ارجاعِ نسخه‌دار. حداقل ۱۴ واژه."""
import json, sys, pathlib
ST = pathlib.Path(__file__).resolve().parents[1] / 'static'
FILES = ['verse-dossiers.json', 'verse-dossier-extended-fields.json', 'verse-dossier-extended-fields-2.json']
NAMES = """فاتحه بقره آل‌عمران نساء مائده انعام اعراف انفال توبه یونس هود یوسف رعد ابراهیم حجر نحل اسراء کهف مریم طه انبیاء حج مؤمنون نور فرقان شعراء نمل قصص عنکبوت روم لقمان سجده احزاب سبأ فاطر یس صافات ص زمر غافر فصلت شوری زخرف دخان جاثیه احقاف محمد فتح حجرات ق ذاریات طور نجم قمر الرحمن واقعه حدید مجادله حشر ممتحنه صف جمعه منافقون تغابن طلاق تحریم ملک قلم حاقه معارج نوح جن مزمل مدثر قیامه انسان مرسلات نبأ نازعات عبس تکویر انفطار مطففین انشقاق بروج طارق اعلی غاشیه فجر بلد شمس لیل ضحی شرح تین علق قدر بینه زلزله عادیات قارعه تکاثر عصر همزه فیل قریش ماعون کوثر کافرون نصر مسد اخلاص فلق ناس""".split()
assert len(NAMES) == 114
FA = str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹')
BASE = ['notes', 'context', 'classical', 'modern', 'critical', 'research']


def main(apply):
    mo = json.load(open(ST / 'tafsir' / 'arabic-moyassar-quranenc-1.0.0.json', encoding='utf-8'))['verses']
    data = {f: json.load(open(ST / f, encoding='utf-8')) for f in FILES}
    where = {}
    for f in FILES:
        for k in data[f]['verses']: where.setdefault(k, f)
    have = {}
    for f in FILES:
        for k, r in data[f]['verses'].items(): have[k] = have.get(k, 0) + len(r.get('modern', []))
    seen = set()
    for f in FILES:
        for r in data[f]['verses'].values():
            for fl in BASE:
                for e in r.get(fl, []): seen.add(e['text'].strip())
    added = skipped = dup = 0
    for k, f in where.items():
        if have.get(k): continue
        s, a = k.split(':')
        t = mo[s][a]['text'].strip()
        if len(t.split()) < 14: skipped += 1; continue
        if '«' + t + '»' in seen: dup += 1; continue
        seen.add('«' + t + '»')
        e = {'text': '«' + t + '»', 'cite': f'التفسير الميسر، QuranEnc، نسخهٔ 1.0.0، ذیل {NAMES[int(s)-1]} {s}:{a}'.translate(FA) if False else
             f'التفسير الميسر، QuranEnc، نسخهٔ 1.0.0، ذیل {NAMES[int(s)-1]} {(s + ":" + a).translate(FA)}',
             'sourceId': 'ar_qe_arabic_moyassar'}
        data[f]['verses'][k].setdefault('modern', []).append(e); added += 1
    print('added', added, 'skipped(short)', skipped, 'skipped(dup)', dup)
    if apply:
        for f, d in data.items():
            head = (ST / f).read_text(encoding='utf-8')[:200]
            if head.startswith('{\n'): raw = json.dumps(d, ensure_ascii=False, indent=1)
            else: raw = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
            (ST / f).write_text(raw, encoding='utf-8')
        print('applied')


if __name__ == '__main__':
    main('--apply' in sys.argv)
