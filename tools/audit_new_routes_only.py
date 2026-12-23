from pathlib import Path

rows = {
    'au_student': (
        'دانشجوی زیر هجده سال باید تا هجده‌سالگی ترتیبات رفاهی پیوسته داشته باشد: یا سرپرست نامزدشدهٔ واجد، یا تأییدیهٔ اسکان و رفاه مناسب از ارائه‌دهندهٔ آموزش. ورود پیش از تاریخ آغاز رفاه یا تغییر ترتیبات بدون تأیید کتبی ارائه‌دهنده می‌تواند شرط ویزا را نقض کند؛ اگر چند ارائه‌دهنده باشد، میان دوره‌های رفاه نباید فاصله باشد.',
        'A student under 18 must have continuous welfare arrangements until turning 18: either an eligible nominated guardian or a Confirmation of Appropriate Accommodation and Welfare (CAAW) from the education provider. Entering before the welfare start date or changing arrangements without the provider’s written approval can breach visa conditions; where there are multiple providers, welfare dates must not leave a gap.'
    ),
    'be_student': (
        'تحصیل متوسطه برای تبعهٔ غیراروپایی «وضعیت دانشجویی» آموزش عالی محسوب نمی‌شود و از مسیر جداگانهٔ مواد نه و سیزده بررسی می‌شود: باید نبودِ برنامهٔ مشابه در کشور محل اقامت، حضور خویشاوند تا درجهٔ سومِ مجاز به اقامت در بلژیک دست‌کم برای مدت تحصیل و برای زیر هجده سال رضایت والدین یا سرپرست اثبات شود. پس از صدور ویزای بلندمدت، مراجعه به شهرداری محل اقامت ظرف هشت روز لازم است.',
        'Secondary study by a non-EU national is not higher-education “student status” and is assessed separately under Articles 9 and 13: the applicant must show that the intended programme does not exist in the country of residence, that a relative up to the third degree authorised to stay in Belgium is present for at least the study duration, and, if under 18, parental or guardian authorisation. After a D visa is granted, the student must present at the municipality of residence within 8 days of arrival.'
    ),
    'cn_x1_student': (
        'طبق راهنمای رسمی، تصمیم دربارهٔ اجازهٔ اقامت باید ظرف پانزده روز کاری گرفته شود و اجازهٔ اقامت غیرکاری می‌تواند از صدوهشتاد روز تا پنج سال اعتبار داشته باشد؛ اگر محل اقامت هتل نباشد، ثبت محل سکونت نزد پلیس محلی ظرف بیست‌وچهار ساعت لازم است. این بازهٔ اعتبار جای مدت واقعی دوره و تصمیم پروندهٔ تحصیلی نیست.',
        'Official guidance states that a residence-permit decision should be made within 15 working days and a non-work residence permit may be valid from 180 days to five years; if the accommodation is not a hotel, residence registration at the local police station is required within 24 hours. That validity range does not replace the actual course length or the study-permit decision in the individual case.'
    ),
    'fi_student': (
        'مجوز تحصیل برای دوره‌ای که عمدتاً آموزش آنلاین یا از راه دور است و حضور در فنلاند را لازم ندارد صادر نمی‌شود. برای مدرک آموزش عالی، مجوز پیوسته و شهرداری محل اقامت ممکن است؛ برای دوره‌های دیگر معمولاً مجوز موقت صادر می‌شود. تحصیل پس از کارشناسی ارشد برای پژوهش در شاخهٔ پژوهشگر بررسی می‌شود، نه این مسیر دانشجویی.',
        'A study residence permit is not granted for studies that mainly consist of online distance learning and do not require staying in Finland. A higher-education degree can lead to a continuous A permit and a municipality of residence, while other studies generally lead to a temporary B permit. Postgraduate studies after a master’s degree are assessed under the researcher route, not this student route.'
    ),
    'ie_general_employment': (
        'قانون جدید تغییر کارفرما را پس از نه ماه بدون درخواست مجوز تازه ممکن می‌کند، اما فقط در همان نوع اشتغالِ کد چهاررقمی مجوز عمومی؛ مجوز باید هنگام درخواست دست‌کم دو ماه اعتبار داشته باشد. حداکثر سه تغییر کارفرما مجاز است، شروع کار تازه باید ظرف یک ماه از صدور دوباره باشد و پیش از دریافت مجوز به‌روزشده نمی‌توان شروع کرد؛ برای این تغییر آزمون نیاز بازار کار لازم نیست.',
        'The newer change-of-employer route allows movement after nine months without a fresh permit application, but only within the same four-digit SOC type of employment on a General Employment Permit; the permit must still have at least two months to run when applying. At most three employer changes may be granted, the new job must start within one month of reissue, work cannot begin before the updated permit is received, and no labour market needs test is required for that change.'
    ),
    'jp_hsp': (
        'امتیاز بالا مسیر اقامت دائم را هم کوتاه می‌کند: دارندهٔ هفتاد امتیاز پس از سه سال و دارندهٔ هشتاد امتیاز پس از یک سال می‌تواند برای اقامت دائم درخواست دهد، مشروط به سایر شروط اقامت دائم. امتیاز باید در زمان‌های مرجع مقرر با جدول و مدارک رسمی اثبات شود؛ امتیاز اپ یا رسیدن لحظه‌ای به عدد کافی نیست.',
        'High points also shorten the permanent-residence residence period: a person recognised at 70 points may apply after three years, and at 80 points after one year, subject to the other permanent-residence requirements. Points must be evidenced with the official table and supporting documents at the prescribed reference times; an app score or a momentary claimed total is not enough.'
    ),
    'kr_e7_special_activity': (
        'اطلاعیهٔ رسمی وزارت دادگستری برای اول فوریه تا سی‌ویکم دسامبر ۲۰۲۶ حداقل حقوق سالانه را این‌گونه تعیین کرده است: حرفه‌ای ۳۱٬۱۲۰٬۰۰۰ وون، نیمه‌حرفه‌ای و نیروی عمومی هرکدام ۲۵٬۸۹۰٬۰۰۰ وون و نیروی ماهر امتیازی ۲۶٬۰۰۰٬۰۰۰ وون. مشاغلی که وزیر برای حفاظت از اشتغال داخلی معیار جداگانه داده از این جدول مستثنا هستند و تا پایان ژانویهٔ ۲۰۲۶ معیار قبلی اعمال می‌شد.',
        'The Ministry of Justice notice for 1 February to 31 December 2026 sets annual salary floors at KRW 31,120,000 for professionals, KRW 25,890,000 each for semi-professionals and general skilled workers, and KRW 26,000,000 for points-based skilled workers. Occupations for which the Minister has set separate standards to protect domestic employment are excluded from this table; before 1 February 2026 the previous standards applied until 31 January 2026.'
    ),
    'sg_s_pass': (
        'مدت نخستین مجوز حداکثر دو سال و تمدید حداکثر سه سال است، اما اعتبار هیچ‌گاه از یک ماه پیش از انقضای گذرنامه دیرتر نیست. برای کارکنانی که در خوابگاه‌های هفت‌نفره یا بیشتر می‌مانند یا در بخش‌های ساخت‌وساز، کشتی‌سازی دریایی و فرآیندی کار می‌کنند، کارفرما باید پیش از صدور یا تمدید طرح مراقبت اولیه را بخرد و خرید را اعلام کند؛ بیمهٔ درمانی جدا از این تکلیف است.',
        'A first S Pass lasts up to two years and renewals up to three years, but validity can never extend beyond one month before passport expiry. For workers staying in dormitories accommodating seven or more people or working in construction, marine shipyard or process sectors, the employer must buy a Primary Care Plan and declare the purchase before the pass is issued or renewed; medical insurance is a separate obligation.'
    ),
}
files = {
    'au_student': 'a',
    'be_student': 'c',
    'cn_x1_student': 'd',
    'fi_student': 'c',
    'ie_general_employment': 'c',
    'jp_hsp': 'd',
    'kr_e7_special_activity': 'd',
    'sg_s_pass': 'd',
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
assert s.count('DATASET_VERSION = "2.0.91"') == 1
p.write_text(s.replace('DATASET_VERSION = "2.0.91"', 'DATASET_VERSION = "2.0.92"'))
