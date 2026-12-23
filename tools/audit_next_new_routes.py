from pathlib import Path

rows = {
    'be_self_employed': (
        "در فلاندر، اگر نخستین درخواست کارت حرفه‌ای پس از یکم ژانویهٔ ۲۰۲۲ ثبت شده باشد، درخواست تمدید باید حداکثر شصت روز پیش از انقضای کارت ثبت شود؛ تأخیر می‌تواند باعث شود اقامت پیش از تمدید کارت منقضی شود و در آن صورت تمدید ممکن نیست و باید درخواست نخستِ تازه داد. تغییر اساسی فعالیت نیز اصلاح کارت محسوب نمی‌شود و درخواست نخستِ تازه می‌خواهد؛ تصمیم معمولاً ظرف صدوبیست روز پس از پذیرفتنی‌شدن پرونده اعلام می‌شود.",
        "In Flanders, if the first professional-card application was filed after 1 January 2022, renewal must be filed no later than 60 days before the card expires; filing late can let residence expire before the card is renewed, in which case renewal is no longer possible and a fresh first application is required. A significant change of activity is likewise treated as a fresh first application rather than an amendment; decisions are normally communicated within 120 days after the application is deemed admissible."
    ),
    'cn_q1_reunion': (
        "راهنمای رسمی ادارهٔ ملی مهاجرت برای اجازهٔ اقامت پیوست خانواده، مدرک هویتی فرد مورد دیدار و نامهٔ توضیح رابطهٔ خانوادگی را می‌خواهد. برای فرد زیر هجده سال یا بالای شصت سال، اجازه می‌تواند حداکثر سه سال اعتبار داشته باشد، اما اعتبار اجازهٔ فرد زیر هجده سال نباید از هجده‌سالگی او بگذرد؛ برای سایر افراد سقف ذکرشده دو سال است. این سقف‌ها مدت قطعی پروندهٔ فردی نیستند.",
        "NIA guidance for a family-reunion residence permit requires the visited person's identity certificate and a letter explaining the family relationship. A permit may last up to three years for a person under 18 or over 60, but a minor's permit must not expire after the 18th birthday; for other applicants the stated maximum is two years. These are ceilings, not a guaranteed duration in an individual case."
    ),
    'fi_employed_person': (
        "مجوز فرد شاغل برای حوزهٔ کاریِ همان شغل صادر می‌شود و اجازهٔ کار عمومی برای هر کارفرما نیست. افرادی که از راه شرکت صورتحساب‌ساز به‌صورت «کارآفرین سبک» کار می‌کنند با این مسیر مجوز نمی‌گیرند؛ کارفرما باید شرایط اشتغال را تکمیل و مهارت حرفه‌ای لازم برای شغل را مستند کند.",
        "An employed-person permit is granted for the field of employment of the job, not as a general work authorisation for any employer. People working through an invoicing service as 'light entrepreneurs' are not granted this permit; the employer must complete the terms of employment and document that the applicant has the professional skills required for the job."
    ),
    'fr_business': (
        "صفحهٔ رسمی خدمات عمومی فرانسه که در یکم ژوئن ۲۰۲۶ بررسی شده، برای ایجاد شرکت علاوه بر تأمین دست‌کم ۳۰٬۰۰۰ یورو برای پروژه، منابع کافی برای هزینهٔ زندگی متقاضی و خانواده را دست‌کم معادل حداقل دستمزد قانونی تمام‌وقت، یعنی ۲۲٬۴۰۴٫۲۰ یورو ناخالص سالانه، می‌داند. این مبلغ جدا از سرمایهٔ پروژه است و نباید با آن یکی گرفته شود.",
        "France's official Service-Public page, verified 1 June 2026, requires company-creation applicants, in addition to at least EUR 30,000 of project funding, to show sufficient resources for themselves and their family of at least the full-time legal minimum wage: EUR 22,404.20 gross per year. That living-resources amount is separate from, and must not be conflated with, the project funding."
    ),
    'ie_step': (
        "صفحهٔ رسمی برنامه هشدار می‌دهد که لابی‌گری یا تلاش برای اثرگذاری مستقیم بر فرایند ارزیابی، هم متقاضی و هم پروژهٔ مرتبط را رد صلاحیت می‌کند. کمیتهٔ ارزیابی توصیهٔ خود را به وزیر دادگستری می‌دهد و واسطه نمی‌تواند پذیرش طرح یا صدور اجازه را تضمین کند.",
        "The official STEP page warns that lobbying or canvassing will disqualify both the applicant and the associated project. The evaluation committee makes recommendations to the Minister for Justice; no intermediary can guarantee proposal acceptance or residence permission."
    ),
    'jp_specified_skilled': (
        "وبگاه رسمی پشتیبانی برنامه، برای نوع یک نوزده حوزه و برای نوع دو یازده حوزه فهرست می‌کند؛ بنابراین هر حوزهٔ نوع یک نسخهٔ نوع دو ندارد. مراقبت پرستاری، حمل‌ونقل خودرو، راه‌آهن، جنگل‌داری، صنعت چوب، بازیافت منابع، خدمات رخت‌شویی و انبار لجستیک در فهرست نوع یک دیده می‌شوند، اما در فهرست یازده‌حوزه‌ای نوع دو نیستند؛ واجد شرایط بودن باید برای همان حوزه و همان نوع وضعیت جداگانه بررسی شود.",
        "The official programme support site lists 19 fields for Specified Skilled Worker (i) but only 11 fields for Specified Skilled Worker (ii), so not every type-one field has a type-two counterpart. Nursing care, automobile transportation, railways, forestry, timber, resource recycling, linen services and logistics warehousing appear in the type-one list but not in the 11-field type-two list; eligibility must be checked separately for the exact field and status type."
    ),
    'kr_d2_student': (
        "جدول رسمی برنامهٔ تحصیل در کره برای دانشجوی کارشناسیِ واجد سطح زبان لازم، سقف روزهای هفته را بیست‌وپنج ساعت و پایان هفته و تعطیلات را بدون سقف ساعتی مشخص می‌کند و در دانشگاه معتبر یا با عملکرد تحصیلی ممتاز سقف روزهای هفته می‌تواند سی ساعت شود. برای ارشد و دکترا با سطح زبان لازم، سقف روزهای هفته سی ساعت و در حالت دانشگاه معتبر یا عملکرد ممتاز سی‌وپنج ساعت است؛ بدون سطح زبان لازم سقف پایین‌تر است و در همهٔ حالت‌ها اجازهٔ قبلی لازم است.",
        "The official Study in Korea table does not use one cap for every D-2 student: a bachelor's student who meets the Korean-language requirement may work 25 hours on weekdays with no stated hourly cap at weekends or during vacations, rising to 30 weekday hours at an accredited university or with excellent academic performance. A master's or doctoral student meeting the language requirement may work 30 weekday hours, or 35 in the accredited/excellent case; lower caps apply without the required language level, and prior permission remains necessary."
    ),
    'sg_entrepass': (
        "تمدید مجوز کارآفرینان را می‌توان از سه ماه پیش از انقضا آغاز کرد؛ نخستین تمدید حداکثر یک سال و تمدیدهای بعدی حداکثر دو سال اعتبار دارند و بیشتر پرونده‌ها ظرف هشت هفته بررسی می‌شوند. جدول رسمی هزینهٔ کسب‌وکار و نیروی محلی تا چرخهٔ یازدهم ادامه دارد و در چرخهٔ یازدهم ۱٬۱۵۰٬۰۰۰ دلار سنگاپور هزینهٔ سالانه و ده نیروی محلی می‌خواهد؛ نیروی محلی از متخصصان و مدیران واجد حقوق به‌علاوهٔ کارکنان دارای حقوق حداقلی محلی تقسیم بر سه محاسبه می‌شود و حداکثر دوازده نفر از گروه دوم شمرده می‌شوند.",
        "EntrePass renewal can start three months before expiry; the first renewal lasts up to one year and later renewals up to two years, with most cases decided within eight weeks. MOM's business-spending/local-workforce table runs to an 11th renewal cycle, which requires SGD 1,150,000 in annual total business spending and a local workforce figure of 10; local workforce is calculated as qualifying PMEs plus local-qualifying-salary employees divided by three, with no more than 12 of the latter counted."
    ),
}
files = {
    'be_self_employed': 'c',
    'cn_q1_reunion': 'd',
    'fi_employed_person': 'c',
    'fr_business': 'b',
    'ie_step': 'c',
    'jp_specified_skilled': 'd',
    'kr_d2_student': 'd',
    'sg_entrepass': 'd',
}
for vid, (fa, en) in rows.items():
    p = Path(f'tools/countries_{files[vid]}.py')
    s = p.read_text()
    i = s.index('            "' + vid + '"')
    j = s.index('        ),', i)
    t = s[i:j]
    assert 'notes_fa=[' in t and 'notes_en=[' in t, vid
    assert fa not in t and en not in t, vid
    t = t.replace('notes_fa=[', 'notes_fa=["' + fa + '", ', 1).replace('notes_en=[', 'notes_en=["' + en + '", ', 1)
    assert t != s[i:j], vid
    p.write_text(s[:i] + t + s[j:])
p = Path('tools/dataset_lib.py')
s = p.read_text()
assert s.count('DATASET_VERSION = "2.0.92"') == 1
p.write_text(s.replace('DATASET_VERSION = "2.0.92"', 'DATASET_VERSION = "2.0.93"'))
print('updated 8 routes; dataset version 2.0.93')
