from pathlib import Path

rows = {
    'au_491': (
        'در شاخهٔ حمایت خویشاوند، حامی باید با اظهارنامهٔ رسمی تعهد کند که تا دو سال پس از صدور ویزا یا نخستین ورود، در حد لازم برای سکونت و امور مالی کمک کند، مسئول تعهدات مالی متقاضی در برابر دولت و رعایت قوانین کار و شرایط ویزا باشد؛ هر عضو خانوادهٔ متقاضی نیز باید جداگانه زیر همین حمایت باشد. حامی باید دست‌کم هجده سال داشته، شهروند یا مقیم دائم استرالیا یا شهروند واجد نیوزیلند و معمولاً ساکن منطقهٔ مشخص‌شده باشد و نسبت خانوادگیِ فهرست رسمی را داشته باشد.',
        'In the family-sponsored branch, the sponsor must sign a statutory declaration undertaking to assist with accommodation and finances as necessary for two years after grant or first entry, accept responsibility for the applicants’ financial obligations to the Commonwealth and for compliance with employment law and visa conditions; each family-unit applicant must also be sponsored. The sponsor must be at least 18, an Australian citizen/permanent resident or eligible New Zealand citizen, usually resident in a designated regional area, and within the official list of eligible relatives.'
    ),
    'ca_work': (
        'اگر شغلِ درج‌شده روی مجوز کارفرما-محور از دست برود، دارنده باید کار برای همان کارفرما و هر کارفرمای دیگر را متوقف کند؛ ادامهٔ کار فقط با پیشنهاد تازه، درخواست تغییر شرایط و دریافت مجوز تازه یا ایمیل اجازهٔ کار ممکن است. اگر پیشنهاد تازه یا درخواست برنامهٔ دیگری نباشد، باید تا تاریخ «باید ترک کند» درج‌شده روی مجوز، کانادا را ترک کند؛ برای ماندن به‌عنوان بازدیدکننده نیز رکورد بازدیدکننده لازم است.',
        'If the job named on an employer-specific permit is lost, the holder must stop working for that and any other employer; work can resume only with a new offer, an application to change conditions, and a new permit or an emailed work authorization. Without a new offer or another immigration application, the holder must leave by the “must leave by” date on the permit; staying as a visitor requires a visitor record.'
    ),
    'de_self_employed': (
        'مجوز خوداشتغالی در آغاز حداکثر سه سال صادر می‌شود و در صورت موفقیت ایده و توان تأمین هزینهٔ خود و خانواده قابل تمدید است. پس از سه سال، بنیان‌گذار کسب‌وکار می‌تواند برای اقامت دائم درخواست دهد، اما این بازه برای حرفه‌های آزاد پنج سال است؛ پس عدد سه سال را به همهٔ خوداشتغالان تعمیم ندهید.',
        'A self-employment residence permit is initially granted for up to three years and can be extended if the idea succeeds and the holder can support themselves and their family. A business founder may apply for a settlement permit after three years, but liberal-profession freelancers generally need five years; do not apply the three-year founder rule to every self-employed person.'
    ),
    'nl_blue_card': (
        'مهلت تصمیم کارت آبی یکسان نیست: برای درخواستِ حامی شناخته‌شده، جابه‌جایی بلندمدت و اعضای خانواده‌ای که هم‌زمان درخواست می‌دهند سی روز است؛ اگر متقاضی از برخی عناوین اقامت فعلیِ کار، پژوهش یا کارت آبی می‌آید چهل‌وپنج روز و در سایر حالت‌ها نود روز است. اگر تغییر کارفرما هم‌زمان با تمدید باشد، برای بخش تمدید مهلت نودروزهٔ جدا اعمال می‌شود.',
        'Blue Card decision periods are not uniform: 30 days for a recognised sponsor, long-term mobility and family members applying at the same time; 45 days for applicants coming from specified current work, research or Blue Card permits; and 90 days in other cases. If an employer change is combined with an extension, the extension part has its own 90-day decision period.'
    ),
    'be_blue_card': (
        'آستانهٔ حقوق کارت آبی در بلژیک منطقه‌ای است؛ در والونیا برای سال ۲۰۲۶ حقوق ناخالص سالانهٔ عمومی شصت‌وهشت هزار و هشتصد و پانزده یورو و برای فرد کم‌تجربه پنجاه‌وپنج هزار و پنجاه‌ودو یورو اعلام شده است. مجوز حداکثر سی‌وشش ماه و قابل تمدید است؛ در سال نخست، شروع کار نزد کارفرمای تازه فقط سی روز پس از ارسال مدارک و در صورت نبود رد ممکن است، اما پس از یک سال اشتغال می‌توان با ارسال مدارک شروع کرد.',
        'Blue Card salary thresholds in Belgium are regional; in Wallonia for 2026 the general gross annual threshold is EUR 68,815 and the junior threshold is EUR 55,052. Authorisation lasts up to 36 months and is renewable; during the first year, work for a new employer may start only 30 days after the required documents are submitted and no refusal is notified, whereas after one year of employment it may start once the documents are submitted.'
    ),
    'cn_work_residence': (
        'برای کار بیش از نود روز، پس از ورود باید ظرف سی روز از ادارهٔ امور اتباع خارجیِ محل کارفرما مجوز کار اتباع خارجی گرفت و فقط در بازهٔ اعتبار آن کار کرد. تمدید مجوز کار باید سی روز پیش از انقضا درخواست شود و تغییر نام، شمارهٔ گذرنامه یا سمت باید ظرف ده روز کاری اعلام شود؛ این مهلت‌ها جدا از مهلت سی‌روزهٔ درخواست اجازهٔ اقامت پس از ورودند.',
        'For work over 90 days, the Foreigner’s Work Permit must be obtained from the foreigner-work administration where the employer is located within 30 days after entry, and work is allowed only within its validity. Extension must be requested 30 days before expiry, and changes to name, passport number or position must be reported within 10 working days; these deadlines are separate from the 30-day post-entry residence-permit application deadline.'
    ),
    'fi_specialist': (
        'مسیر سریع متخصص فقط برای نخستین مجوز و هنگامی است که متقاضی هنوز در فنلاند نباشد؛ هزینه باید در سامانه پرداخت شود، کارفرما شرایط اشتغال را ظرف دو روز کاری تکمیل کند و متقاضی ظرف پنج روز کاری هویتش را اثبات کند. هم‌زمان می‌توان برای ویزای دی درخواست داد تا پس از صدور مجوز، بدون انتظار کارت اقامت وارد فنلاند شد.',
        'Specialist fast track is only for a first permit and only if the applicant is not already in Finland; the fee must be paid in the online service, the employer must add the terms of employment within two working days, and the applicant must prove identity within five working days. A D visa can be requested at the same time so the holder can travel to Finland immediately after the permit is granted without waiting for the residence-permit card.'
    ),
    'fr_student': (
        'از اول اوت ۲۰۲۶ حداقل منابع مالی ویزای بلندمدت دانشجویی به هشتصد و هفتاد و هفت یورو و پنجاه سنت در ماه افزایش یافته و جایگزین ششصد و پانزده یورو شده است. این مبلغ را می‌توان با پس‌انداز شخصی، ضامن مالی، بورسیه یا مدارک پذیرفته‌شدهٔ مقام فرانسوی اثبات کرد؛ درآمد فرضیِ کار دانشجویی جای اثبات اولیهٔ تمکن نیست.',
        'From 1 August 2026, the minimum resources for a long-stay student visa increased to EUR 877.50 per month, replacing EUR 615. The amount can be shown through personal savings, a financial guarantor, a scholarship or other documents accepted by the French authorities; prospective student-job income is not a substitute for initial proof of funds.'
    ),
}
files = {
    'au_491': 'a',
    'ca_work': 'a',
    'de_self_employed': 'a',
    'nl_blue_card': 'a',
    'be_blue_card': 'c',
    'cn_work_residence': 'd',
    'fi_specialist': 'c',
    'fr_student': 'b',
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
assert s.count('DATASET_VERSION = "2.0.90"') == 1
p.write_text(s.replace('DATASET_VERSION = "2.0.90"', 'DATASET_VERSION = "2.0.91"'))
