from pathlib import Path

rows = {
    'ca_ee_fsw': (
        'از سوم نوامبر ۲۰۲۶ امتیاز پیشنهاد شغلی فقط برای شغل پرمزد واجد شرایط داده می‌شود: دست‌کم ۱٫۳ برابر میانهٔ شغل ۵۰ امتیاز، ۱٫۵ برابر ۷۰ امتیاز و دو برابر ۱۰۰ امتیاز می‌دهد. تجربهٔ کانادایی در شغل پرمزد نیز پس از دست‌کم دوازده ماه، بسته به سطح مزد ۲۰، ۴۰ یا ۷۰ امتیاز اضافه می‌گیرد و با امتیاز پیشنهاد شغلی جمع نمی‌شود. سقف عامل یکپارچه‌سازی بازار کار برای مجرد ۱۵۰ و برای دارای همسر همراه ۱۴۰ است؛ پرمزد بودن بر پایهٔ میانهٔ شغل سنجیده می‌شود، نه حقوق شخصی متقاضی. پیشنهاد واجد معمولاً باید تمام‌وقت و پیوسته برای دست‌کم یک سال پس از اقامت دائم باشد و پیشنهاد لغوشده اعتبار ندارد.',
        'From 3 November 2026, job-offer points are limited to qualifying high-wage occupations: 50 points at 1.3 times the occupational median, 70 at 1.5 times and 100 at 2 times. Eligible Canadian experience in a high-wage occupation can add 20, 40 or 70 points after at least 12 months depending on wage level, and it is not combined with job-offer points. The labour-market integration cap is 150 points without an accompanying spouse and 140 with one; high-wage status uses the occupation median, not the applicant’s own salary. A qualifying offer is generally full-time and continuous for at least one year after permanent residence, and a revoked offer no longer qualifies.'
    ),
    'nl_hsm': (
        'معیار کاهش‌یافتهٔ حقوق در سه حالت اعمال می‌شود: درخواست در دورهٔ اقامت جست‌وجوی کار پس از تحصیل، درخواست تا سه سال پس از فراغت یا دفاع دکتری برای دارندهٔ سابق آن اقامت، و درخواست تا سه سال پس از فراغت/دفاع یا پایان اقامت پژوهشی برای کسی که واجد شرایط آن اقامت بوده ولی آن را نداشته است. بازپرداخت هزینه‌ها و کمک‌های ثابت مثل ماه سیزدهم اگر در قرارداد باشد و هر ماه به حساب بانکی متقاضی واریز شود در محاسبه می‌آید؛ کمک‌هزینهٔ تعطیلات، پرداخت غیرنقدی و پرداخت نامطمئن مثل اضافه‌کاری یا انعام حساب نمی‌شود.',
        'The reduced salary criterion applies in three cases: applying during the orientation-year permit, applying within three years of graduation or doctoral defence after holding that permit, and applying within three years of graduation/doctoral defence or research-permit expiry for a person who met the orientation-year conditions but never held it. Reimbursements and fixed allowances such as a thirteenth month count only if in the contract and paid monthly into the worker’s bank account; holiday allowance, in-kind payment and uncertain non-regular pay such as overtime or tips do not count.'
    ),
    'uk_skilled_worker': (
        'آستانهٔ عمومی حقوق بر پایهٔ درآمد ناخالص واقعی تا سقف چهل‌وهشت ساعت در هفته محاسبه می‌شود؛ درآمد بالاتر از این سقف برای این آزمون شمرده نمی‌شود. نرخ‌ها به‌طور دوره‌ای بازبینی می‌شوند و افزایش نرخ، مجوز جاری را در مدت اعتبارش تغییر نمی‌دهد، اما برای گواهی حمایت جدید، درخواست تازه یا تمدید/اقامت دائم حسب مقررات انتقالی اعمال می‌شود. ورودهای فهرست کمبود موقت محدود و مشروط‌اند و در راهنمای فعلی تا پایان ۲۰۲۶ درج شده‌اند مگر اینکه توصیهٔ ادامه پذیرفته شود؛ دولت می‌تواند این تاریخ را جلو بیاورد.',
        'The general salary threshold is calculated from actual gross earnings for up to 48 hours per week; earnings beyond that cap do not count for this test. Rates are reviewed periodically and an increase does not change current permission during its validity, but it applies to new certificates of sponsorship, new applications or extensions/settlement under the relevant transitional rules. Temporary Shortage List entries are time-limited and shown in current guidance until the end of 2026 unless continuation is recommended; the government may bring that date forward.'
    ),
    'jp_engineer_specialist': (
        'از پانزدهم آوریل ۲۰۲۶ برای دسته‌های سه و چهار، اظهارنامهٔ نمایندهٔ نهاد پذیرنده لازم است. اگر کار عمدتاً بر زبان و تعامل حضوری استوار باشد، مثل ترجمه/تفسیر یا پذیرش هتل، مدرک توانایی زبان کاری در سطح میانی رو به بالا لازم می‌شود؛ برای ژاپنی، آزمون رسمی سطح دوم یا بالاتر و چند مدرک معادل تحصیلی/اقامتی به‌عنوان قرینهٔ کافی پذیرفته می‌شود. این مدرک زبان شرط عمومی همهٔ مشاغل فنی نیست و باید با نوع کار تطبیق داده شود.',
        'From 15 April 2026, category 3 and 4 organisations must also submit a declaration from the organisation’s representative. Where the work is mainly language-based and interpersonal, such as translation/interpretation or hotel front-desk work, evidence of upper-intermediate work-language ability is required; for Japanese, JLPT N2 or above and specified education/residence evidence can be treated as sufficient. This language evidence is not a general condition for every technical role and must match the actual duties.'
    ),
    'my_employment_pass': (
        'حقوق پایهٔ مشمول مالیات در مالزی ملاک است و کمک‌هزینه‌ها، مشوق‌ها، پاداش‌ها و حقوق پرداخت‌شده خارج از مالزی کنار گذاشته می‌شوند. از اول ژوئن ۲۰۲۶ درخواست‌های ردهٔ سه نیز واجد درخواست همراه هستند؛ این تغییر به معنی تضمین صدور مجوز همراه نیست. مدت درج‌شده در جدول، سقف سیاست برای همان کارفرما/سمت/رده است و نباید به‌عنوان مدت قطعی هر صدور خوانده شود.',
        'Only basic salary taxable in Malaysia counts; allowances, incentives, bonuses and salary paid outside Malaysia are excluded. From 1 June 2026, Category III applications are also eligible to apply for dependants, which does not guarantee a dependant pass. The table duration is a policy ceiling for the same employer, position and category and must not be read as the guaranteed length of every grant.'
    ),
    'qa_work_residence': (
        'پرداخت حقوق باید از مسیر سامانهٔ حمایت از مزد و به‌صورت بانکی انجام شود تا پرداخت کامل و به‌موقع قابل راستی‌آزمایی باشد. کارفرما پیش از سفر، تأیید استخدام از وزارت کار و ویزای ورود از وزارت کشور را می‌گیرد و پس از ورود، مجوز اقامت و کارت شناسایی از مسیر وزارت کشور صادر می‌شود؛ این مراحل با پیشنهاد شغلی به‌تنهایی یکی نیست.',
        'Wages must be paid through the Wage Protection System by bank transfer so full and timely payment can be verified. Before travel the employer obtains work approval from the Ministry of Labour and an entry visa from the Ministry of Interior; after arrival the residence permit and Qatar ID are issued through the Ministry of Interior. These steps are distinct from a job offer alone.'
    ),
}
files = {
    'ca_ee_fsw': 'a',
    'nl_hsm': 'a',
    'uk_skilled_worker': 'a',
    'jp_engineer_specialist': 'd',
    'my_employment_pass': 'd',
    'qa_work_residence': 'd',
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
assert s.count('DATASET_VERSION = "2.0.86"') == 1
p.write_text(s.replace('DATASET_VERSION = "2.0.86"', 'DATASET_VERSION = "2.0.87"'))
