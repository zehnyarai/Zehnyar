from pathlib import Path

rows = {
    'de_blue_card': (
        'برای نخستین صدور کارت آبی، متقاضی چهل‌وپنج سال به بالا معمولاً باید حقوق ناخالص سالانه دست‌کم پنجاه‌وپنج هزار و هفتصد و هفتاد یورو داشته باشد یا تأمین بازنشستگی کافی ارائه کند؛ این قاعدهٔ سنی با شاخه‌های کاهش‌یافتهٔ کمبود نیرو و فارغ‌التحصیل تازه یکی نیست. تأیید ادارهٔ کار در روند ویزا به‌طور معمول گرفته می‌شود، مگر وقتی حقوق دست‌کم آستانهٔ معمول پنجاه هزار و هفتصد یورو باشد. هزینه‌های صدور ممکن است تا صد یورو اضافه شود و هزینهٔ شناسایی مدرک و کارت اقامت جداست.',
        'For first issuance of an EU Blue Card, an applicant aged 45 or over generally needs annual gross salary of at least EUR 55,770 or adequate pension provision; this age rule is distinct from the reduced shortage/recent-graduate thresholds. Federal Employment Agency approval is normally obtained during the visa procedure unless salary is at least the standard EUR 50,700 threshold. Issuance fees may add up to EUR 100, separate from credential-recognition and residence-card costs.'
    ),
    'nl_startup': (
        'تسهیل‌گر باید دست‌کم یک سال پشتیبانی کند، دست‌کم دو سال تجربهٔ تسهیل‌گری کارآفرینان نوآور داشته باشد و دست‌کم دو نفر توانمند برای تسهیل‌گری معرفی کند؛ این دو نفر می‌توانند مشترک یا با جانشین معادل کار کنند. تسهیل‌گر نباید در شرکت نوپا سهم اکثریت داشته باشد و قرارداد باید اختصاصی، منصفانه و ناسازگار با رشد سالم کسب‌وکار نباشد. برای ادامهٔ فعالیت پس از مجوز یک‌ساله، اظهارنامهٔ تسهیل‌گر پس از دست‌کم سه ماه هدایت نیز در پروندهٔ خوداشتغالی لازم می‌شود.',
        'The facilitator must support the founder for at least one year, have at least two years’ experience facilitating innovative start-up entrepreneurs, and field at least two people able to facilitate, jointly or with an equivalent substitute. The facilitator may not hold a majority interest in the start-up company, and the agreement must be tailor-made, fair and not harmful to healthy business development. For continuation after the one-year permit, a facilitator declaration after at least three months of guidance is also required in the self-employment file.'
    ),
    'uk_global_talent': (
        'جایزهٔ واجد باید دقیقاً در فهرست رسمی باشد؛ جایزه‌های دیگر همان نهاد پذیرفته نیستند. برنده باید نام‌برده باشد و اگر جایزه گروهی است، نام متقاضی باید صریحاً در فهرست برندگان آمده باشد؛ جایزهٔ پس‌گرفته یا تعلیق‌شده واجد نیست. اگر جایزه در فهرست نباشد یا متقاضی فقط در کار برنده سهم داشته ولی نام‌برده نباشد، مسیر تأییدیه همچنان ممکن است بررسی شود. فهرست نهادهای تأییدکننده و جایزه‌ها به‌روزرسانی می‌شود و باید پیش از اقدام نسخهٔ جاری بررسی شود.',
        'An eligible prize must be named exactly on the official list; other prizes from the same institution are not eligible. The applicant must be the named winner, and for a group prize the applicant must be specifically named as a member of the winning group; withdrawn or suspended prizes do not qualify. If the prize is not listed, or the applicant only contributed to winning work without being named, endorsement may still be possible. Endorsing-body and prize lists are updated, so check the current version before applying.'
    ),
    'ie_critical_skills': (
        'مزد مشمول فقط حقوق پایه و پرداخت بیمهٔ درمانی به بیمه‌گر ثبت‌شده است؛ پاداش، کمک‌هزینهٔ شیفت و اضافه‌کاری حساب نمی‌شود. مبنای چهل ساعت کاری برای کف چهل هزار و نهصد و چهار یورو، چهل‌ویک هزار و نهصد و پنجاه‌وسه یورو و شصت‌وهشت هزار و نهصد و یازده یورو بر مبنای سی‌ونُه ساعت است؛ برای فارغ‌التحصیل، کف سی‌وشش هزار و هشتصد و چهل‌وهشت یورو نیز بر مبنای سی‌ونُه ساعت محاسبه می‌شود. این جزئیات ساعت کاری در محاسبهٔ حقوق ساعتی مهم است.',
        'Only basic salary and health-insurance payments to a registered insurer count as remuneration; bonuses, shift allowances and overtime do not. The EUR 40,904 and EUR 68,911 floors are based on a 39-hour week, so a 40-hour week requires EUR 41,953.60 for the main floor; the graduate EUR 36,848 floor is also based on 39 hours. These hour bases matter when converting annual salary to an hourly rate.'
    ),
    'sg_employment_pass': (
        'متقاضی با حقوق ثابت ماهانه دست‌کم بیست‌ودو هزار و پانصد دلار سنگاپور از چارچوب امتیازی معاف است؛ این معافیت به معنی تضمین صدور یا تمدید نیست. تمدید معمولاً تا سه سال است و باید نزد همان کارفرما در شغل مدیریتی، اجرایی یا تخصصی باشد. پس از راستی‌آزمایی مدرک، در تمدید یا تغییر کارفرما معمولاً راستی‌آزمایی دوباره لازم نیست، مگر اینکه سامانه دوباره مطالبه کند. متخصصان فناوری باتجربه با مهارت کمیاب ممکن است برای مدت پنج‌ساله درخواست دهند.',
        'Candidates earning at least SGD 22,500 in fixed monthly salary are exempt from COMPASS; exemption does not guarantee issuance or renewal. Renewal is normally up to three years and must be with the same employer in a managerial, executive or specialised job. Once qualifications have been verified, re-verification is normally not needed at renewal or employer change unless the system asks again. Experienced tech professionals with shortage skills may apply for a five-year pass.'
    ),
    'es_digital_nomad': (
        'فعالیت باید فقط با ابزار رایانه‌ای و مخابراتی و به‌صورت انحصاری از راه دور انجام شود؛ وظایفی که نیازمند نظارت یا مدیریت حضوری تولید، کنترل منابع انسانی یا بازدید فروش است از این تعریف بیرون می‌ماند. در اسپانیا فقط برای همان کارفرمای خارجی یا فعالیت حرفه‌ای واجد شرایط کار مجاز است و کار دوم برای شرکت اسپانیایی در قالب استخدام این مسیر نیست. این قید با سقف بیست درصد برای خوداشتغالیِ دارای رابطهٔ خارجی اشتباه نشود.',
        'The activity must be capable of being performed exclusively by computer, telematic and telecommunication means; duties requiring in-person supervision or management of production, human-resources control or sales visits fall outside this definition. In Spain, work is allowed only for the same foreign employer or qualifying professional activity, and a second Spanish employment relationship is not permitted under this route. Do not confuse this with the 20% self-employment allowance where a foreign relationship is retained.'
    ),
    'us_eb2_niw': (
        'برای توانایی استثنایی باید دست‌کم سه معیار از شش معیار اثبات شود، اما رسیدن به سه معیار به‌تنهایی واجدیت را ثابت نمی‌کند. در معافیت منفعت ملی، سه بخش باید جداگانه اثبات شود: ارزش و اهمیت ملی فعالیت، توانمندی متقاضی برای پیشبرد آن، و اینکه در مجموع معافیت از پیشنهاد شغلی و گواهی کار به نفع آمریکا است. کمبود نیروی کار در شغل به‌تنهایی بخش سوم را تأمین نمی‌کند. متقاضی معافیت می‌تواند خودش درخواست دهد و برای این معافیت کارفرما یا گواهی کار لازم نیست.',
        'For exceptional ability, at least three of six criteria must be shown, but meeting three criteria alone does not establish eligibility. For a national-interest waiver, three prongs must be proved separately: substantial merit and national importance, the applicant being well positioned to advance the endeavour, and on balance a benefit to the United States from waiving the job offer and labour certification. A labour shortage in the occupation alone does not satisfy the third prong. NIW applicants may self-petition; no employer sponsor or labour certification is required for the waiver.'
    ),
    'nz_aewv': (
        'زمان انتظار روی ویزای موقت هنگام انتقال از یک ویزای کارفرمای معتبر به ویزای دیگر همین نوع، در سقف اقامت پیوسته حساب می‌شود؛ اما زمان ویزای موقت هنگام انتقال از ویزای تحصیلی یا بازدید به این ویزا حساب نمی‌شود و سقف از زمان تصویب ویزا آغاز می‌شود. زمان ویزاهای بازدید، تحصیل، پساتحصیل، مشارکت و تعطیلات کاری نیز در سقف این ویزا حساب نمی‌شود. اگر شغل بالاترِ دارای سقف پنج‌ساله پیشنهاد شود، امکان افزایش سقف از سه به پنج سال یا بازگشت پیش از پایان دوازده ماه خارج از کشور در شرایط مقرر وجود دارد.',
        'Time on an interim visa while moving from one AEWV to another counts toward maximum continuous stay; interim time when moving from a student or visitor visa to an AEWV does not count, and the stay clock starts when the AEWV is approved. Time on visitor, student, post-study, partnership-based or working-holiday visas also does not count toward the AEWV stay cap. A higher-skilled five-year-cap job can increase the cap from three to five years or allow return before completing 12 months outside New Zealand where the rules allow.'
    ),
}
files = {
    'de_blue_card': 'a',
    'nl_startup': 'a',
    'uk_global_talent': 'a',
    'us_eb2_niw': 'a',
    'nz_aewv': 'a',
    'ie_critical_skills': 'c',
    'sg_employment_pass': 'd',
    'es_digital_nomad': 'b',
}
for vid, (fa, en) in rows.items():
    p = Path(f'tools/countries_{files[vid]}.py')
    s = p.read_text()
    i = s.index('            "' + vid + '"')
    j = s.index('        ),', i)
    t = s[i:j]
    t = t.replace('notes_fa=[', 'notes_fa=["' + fa + '", ', 1).replace('notes_en=[', 'notes_en=["' + en + '", ', 1)
    assert t != s[i:j], vid
    p.write_text(s[:i] + t + s[j:])
p = Path('tools/dataset_lib.py')
s = p.read_text()
assert s.count('DATASET_VERSION = "2.0.87"') == 1
p.write_text(s.replace('DATASET_VERSION = "2.0.87"', 'DATASET_VERSION = "2.0.88"'))
