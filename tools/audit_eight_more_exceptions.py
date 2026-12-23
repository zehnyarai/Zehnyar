from pathlib import Path

rows = {
    'au_190': (
        'سهمیهٔ نامزدی ایالت مجوز درخواست ویزا است، نه صدور ویزا؛ این سهمیه تعداد متقاضی اصلی جدیدی است که هر ایالت در سال برنامه می‌تواند نامزد کند و تعداد ویزاهای صادرشده در آن سال را تعیین نمی‌کند. برای سال برنامهٔ ۲۰۲۵ تا ۲۰۲۶ مجموع سهمیهٔ نامزدی ایالتی و قلمرویی بیست هزار و سیصد و پنجاه نفر اعلام شده که سهم زیرکلاس ۱۹۰ دوازده هزار و هشتصد و پنجاه نفر است؛ این ارقام ظرفیت نامزدی‌اند و تضمین دعوت یا صدور نیستند.',
        'State nomination allocation is permission to apply for a visa, not a visa grant; it is the number of new primary applicants each state or territory can nominate in a program year and does not determine how many visas are granted that year. For 2025–26 the total state/territory nomination allocation was 20,350, with 12,850 for subclass 190; these are nomination capacities, not guarantees of invitation or grant.'
    ),
    'ca_pnp': (
        'نامزدی باید به‌صورت الکترونیکی از سوی استان تأیید شود و متقاضی پس از دریافت پیام، سی روز تقویمی برای پذیرش یا رد آن دارد. با پذیرش، ششصد امتیاز اضافه داده می‌شود که سقف کل امتیازهای اضافه است؛ اگر امتیاز اضافهٔ پیشنهاد شغلی یا تحصیل کانادایی هم وجود داشته باشد، فقط ششصد امتیاز نامزدی اضافه می‌شود و امتیاز اضافهٔ دیگری روی آن نمی‌نشیند. رد یا بی‌توجهی به نامزدی، واجدیت برنامهٔ استانی را از بین می‌برد مگر استان دیگری نامزد کند، اما متقاضی در صورت واجدیت برنامهٔ فدرال دیگر در استخر می‌ماند.',
        'The nomination must be confirmed electronically by the province or territory, and the applicant has 30 calendar days to accept or reject it. On acceptance, 600 additional points are awarded, which is the maximum additional-points cap; job-offer or Canadian-study additional points are not added on top, and the 600 points can be awarded only once. Rejecting or ignoring a nomination removes PNP eligibility unless another province nominates the applicant, but the applicant remains in the pool if eligible for another federal program.'
    ),
    'de_chancenkarte': (
        'درخواست مجوز اقامت متناسب باید پیش از پایان اعتبار کارت فرصت ثبت شود؛ ثبت نشانی محل سکونت در آلمان نیز بخشی از روند است. کارت فرصت به شکل ویزا صادر می‌شود و برای همهٔ حالت‌ها باید تمکن مالی با حساب مسدود دست‌کم هزار و نود و یک یورو در ماه یا تعهدنامه اثبات شود. یافتن شغل به‌خودی‌خود مجوز اقامت بعدی را صادر نمی‌کند و درخواست عنوان متناسب جداگانه لازم است.',
        'The application for the appropriate residence permit must be submitted before the Opportunity Card expires; registering a home address in Germany is also part of the process. The card is issued as a visa, and in all cases financial means must be shown through a blocked account of at least EUR 1,091 per month or a declaration of commitment. Finding a job does not itself issue the next residence title; a separate application for the appropriate title is required.'
    ),
    'nl_orientation': (
        'برای شاخهٔ دانشگاه خارجی منتخب، نهاد آموزشی باید در دست‌کم دو فهرست رتبه‌بندی عمومی یا موضوعی از ناشران جداگانه در میان دویست نهاد برتر باشد؛ فهرست‌های یک ناشر واحد یک حساب می‌شوند. در همین شاخه، مدرک کارشناسی ارشد، پسادکتری یا دکتری باید به زبان انگلیسی یا هلندی انجام شده باشد یا متقاضی نمرهٔ زبان انگلیسی دست‌کم شش در آزمون بین‌المللی زبان انگلیسی یا مدرک معادل مقرراتی داشته باشد. این قید با شاخه‌های تحصیل در هلند یا پژوهش در هلند یکی نیست.',
        'For the designated foreign-institution branch, the institution must appear in the top 200 of at least two general or subject ranking lists from separate publishers; lists from the same publisher count as one. In that branch, the master’s, post-master’s or PhD must have been completed in English or Dutch, or the applicant must have an IELTS score of at least 6.0, a comparable English-test score, or the specified civic-integration document. This is distinct from the Dutch-study or Dutch-research branches.'
    ),
    'uk_innovator': (
        'ایدهٔ کسب‌وکار باید تازه باشد و متقاضی نمی‌تواند به کسب‌وکار در حال معامله بپیوندد؛ ایده باید نوآورانه، زیست‌پذیر و مقیاس‌پذیر باشد و برنامه باید ایجاد شغل و رشد در بازار ملی و بین‌المللی را نشان دهد. نامهٔ تأییدیه باید حداکثر سه ماه پیش از تاریخ درخواست صادر شده و پس گرفته نشده باشد. برای اقامت دائم، نامهٔ تأییدیه باید پیشرفت چشمگیر نسبت به طرح کسب‌وکار و ثبت کسب‌وکار در خانهٔ شرکت‌ها را تأیید کند.',
        'The business idea must be new; the applicant cannot join a business that is already trading. It must be innovative, viable and scalable, with a plan showing job creation and growth into national and international markets. The endorsement letter must have been issued no more than three months before the application date and must not have been withdrawn. For settlement, the endorsement letter must confirm significant achievements against the business plan and that the business is registered with Companies House.'
    ),
    'be_single_permit': (
        'کارفرمای مستقر در بلژیک درخواست را از طریق پیشخوان یکپارچه ثبت می‌کند و پرونده به‌طور خودکار به منطقهٔ ذی‌صلاح می‌رسد. منطقه رسید دریافت و کامل بودن پرونده را بررسی می‌کند؛ اگر پرونده ناقص باشد، پانزده روز برای تکمیل فرصت داده می‌شود و در غیر این صورت درخواست غیرقابل قبول اعلام می‌شود. پس از قابل قبول شدن، منطقه پانزده روز برای ارسال نسخه به ادارهٔ مهاجرت دارد و سپس منطقه و ادارهٔ مهاجرت چهار ماه برای تصمیم مشترک دارند که در پیچیدگی استثنایی قابل تمدید است؛ اگر در این مهلت تصمیم نامساعد گرفته نشود، مجوزها اعطاشده تلقی می‌شوند.',
        'The Belgian employer files through the one-stop counter and the file is automatically transferred to the competent region. The region confirms receipt and completeness; if incomplete, the applicant has 15 days to complete it or the application is inadmissible. After admissibility, the region has 15 days to send a copy to the Immigration Office, and the region and Immigration Office then have four months to decide jointly, extendable in exceptional complexity; if no unfavourable decision is made within that deadline, the authorisations are deemed granted.'
    ),
    'cn_r_talent': (
        'ویزای استعداد می‌تواند صفر، یک، دو یا چند بار ورود با اعتبار حداکثر پنج سال و اقامت حداکثر صدوهشتاد روز صادر شود. دارنده باید نامهٔ گواهی نهاد دعوت‌کننده و پذیرنده را ارائه کند و نهادهایی که سابقهٔ ثبت ندارند باید گواهی ثبت نیز بدهند؛ اقامت می‌تواند حداکثر صدوهشتاد روز تمدید شود. استعدادهای سطح بالا و متخصصان مورد نیاز فوری می‌توانند در شرایط مقرر ویزای بندری بگیرند و پس از ورود برای ویزای چندبار ورود یا اقامت تا پنج سال درخواست دهند.',
        'The talent visa may be issued as zero, single, double or multiple entry with validity up to five years and stay up to 180 days. Holders must submit a certification letter from the inviting and receiving entities; entities without filed records must also submit a registration certificate, and stay may be extended by up to 180 days. High-level talents and urgently needed specialists may, where the rules allow, obtain a port visa and after entry apply for multiple-entry visas or residence permits up to five years.'
    ),
    'fi_startup': (
        'صرف مالکیت شرکت مجوز اقامت نمی‌دهد؛ متقاضی باید در شرکت نوپا کار کند و کار باید در فنلاند انجام شود. هر عضو تیم باید جداگانه برای مجوز اقامت درخواست دهد، در حالی که درخواست بیانیهٔ واجدیت رایگان است و یک عضو تیم می‌تواند از طرف همه درخواست دهد. رسیدگی سریع فقط وقتی ممکن است که هزینهٔ رسیدگی پیش از ثبت درخواست پرداخت شده باشد؛ پرداخت هنگام مراجعه به نقطهٔ خدمات، مسیر سریع را تضمین نمی‌کند.',
        'Owning a company alone does not produce a residence permit; the applicant must work in the start-up company and the work must be done in Finland. Each team member applies individually for the residence permit, while the eligibility statement is free and one team member may apply for the whole team. Fast-track processing is available only if the processing fee is paid before submitting the application; paying at the service point does not guarantee fast-track.'
    ),
}
files = {
    'au_190': 'a',
    'ca_pnp': 'a',
    'de_chancenkarte': 'a',
    'nl_orientation': 'a',
    'uk_innovator': 'a',
    'be_single_permit': 'c',
    'cn_r_talent': 'd',
    'fi_startup': 'c',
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
assert s.count('DATASET_VERSION = "2.0.88"') == 1
p.write_text(s.replace('DATASET_VERSION = "2.0.88"', 'DATASET_VERSION = "2.0.89"'))
