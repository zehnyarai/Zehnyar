from pathlib import Path

rows = {
    'au_sid': (
        'دارندگان این ویزا می‌توانند از همهٔ جریان‌ها برای مسیر گذار اقامت موقت به اقامت دائم کارفرمایی نامزد شوند و همهٔ اشتغال تمام‌وقت با حمایت کارفرما در سه سال پیش از درخواست، در صورت داشتن ویزای مربوط یا ویزای پل واجد، برای شرط دو سال سابقه در آن مسیر حساب می‌شود. جریان مهارت تخصصی برای گروه‌های شغلی اصلی یک، دو، چهار، پنج و شش که بالاتر از حد درآمد این جریان باشند در دسترس است. این مسیر گذار به اقامت دائم خودکار نیست و شرط‌های جداگانهٔ آن باید بررسی شود.',
        'SID holders in any stream can be nominated for the Employer Nomination Scheme Temporary Residence Transition stream, and all sponsored full-time employment on a subclass 457, 482 or eligible bridging visa in the three years before application counts toward that stream’s two-year work requirement. The Specialist Skills stream is available for ANZSCO major groups 1, 2, 4, 5 and 6 earning above the Specialist Skills income threshold. This is not automatic permanent residence; its separate conditions must be checked.'
    ),
    'ca_study': (
        'برای سال ۲۰۲۶ سقف صدور مجوز تحصیل چهارصد و هشت هزار فقره اعلام شده که صدوهشتاد هزار فقره برای متقاضیان نیازمند نامهٔ تأیید استانی است؛ تعداد فضای درخواست برای این گروه سیصد و نه هزار و ششصد و هفتاد فقره است. این ارقام فضای درخواست‌اند، نه تضمین صدور، و استان‌ها فضای خود را میان مؤسسات آموزشی مجاز توزیع می‌کنند. درخواست‌های دکتری از خارج کانادا معمولاً در دو هفته پردازش می‌شوند، اما این سرعت برای همهٔ پرونده‌ها تضمین نیست.',
        'For 2026, IRCC expects to issue up to 408,000 study permits, including 180,000 for PAL/TAL-required applicants; application spaces for that group total 309,670. These are application spaces, not issuance guarantees, and provinces distribute their spaces to designated learning institutions. Doctoral applications from outside Canada are normally processed in two weeks, but that speed is not guaranteed for every file.'
    ),
    'de_student': (
        'هزینهٔ ویزای تحصیل هفتاد و پنج یورو است و هزینه‌های مجوز اقامت ممکن است تا صد یورو اضافه شود؛ این هزینه‌ها جدا از تمکن حساب مسدود است. پس از ورود باید نشانی محل سکونت در ادارهٔ ثبت ساکنان ثبت و برای مجوز اقامت نزد ادارهٔ اتباع خارجی وقت گرفته شود. پذیرش دانشگاه به‌تنهایی مجوز اقامت نیست و درخواست عنوان اقامت متناسب جداگانه لازم است.',
        'The study visa fee is EUR 75 and residence-permit fees may add up to EUR 100; these are separate from blocked-account funds. After arrival, the home address must be registered and an appointment made with the foreigners authority for the residence permit. University admission alone is not a residence permit; a separate application for the appropriate residence title is required.'
    ),
    'nl_student': (
        'هزینهٔ درخواست نخست یا تغییر هدف اقامت تحصیل دویست و پنجاه و چهار یورو است و تمدید نیز همین مبلغ را دارد. درآمد باید مستقل، پایدار و کافی باشد؛ ادارهٔ مهاجرت برای کافی بودن از مبالغ لازم ماهانه استفاده می‌کند. اگر درآمد از دارایی باشد، سود پس‌انداز و سرمایه‌گذاری سالانه به ماهانه تبدیل می‌شود و باید دست‌کم مبلغ لازم با کمک‌هزینهٔ تعطیلات را پوشش دهد.',
        'The fee for a first study application or change of purpose is EUR 254, and extension is also EUR 254. Income must be independent, sustainable and sufficient; the IND uses the monthly required amounts to test sufficiency. If income comes from assets, annual savings and investment gains are converted to a monthly amount and must at least meet the required amount with holiday allowance.'
    ),
    'uk_student': (
        'مسیر فارغ‌التحصیل بدون حمایت کارفرما است و مسیر اقامت دائم نیست. متقاضی باید آخرین بار توسط حامی دانشجوییِ ارائه‌دهندهٔ آموزش عالی با سابقهٔ پایبندی حمایت شده باشد، دوره را با موفقیت تمام کرده باشد و حامی تا تاریخ درخواست اتمام دوره را به وزارت کشور اطلاع داده باشد. اگر متقاضی پیش‌تر مجوز تمدید دکتری یا فارغ‌التحصیل گرفته باشد، دوباره واجد نیست؛ در صورت بورسیه یا حمایت دولتی شامل شهریه و هزینهٔ زندگی در دوازده ماه پیش، رضایت کتبی آن نهاد لازم است.',
        'The Graduate route is unsponsored and is not a route to settlement. The applicant must have last been sponsored by a Student sponsor that is a higher-education provider with a track record of compliance, must have successfully completed the course, and the sponsor must have notified the Home Office of completion by the application date. A person previously granted Doctorate Extension Scheme or Graduate permission is not eligible again; where a government or international scholarship covered fees and living costs in the previous 12 months, written consent is required.'
    ),
    'fr_talent': (
        'برای ایجاد شرکت، دو مسیر جدا وجود دارد: مجوز اقامت موقت با عنوان کارآفرین/حرفه‌ای و کارت اقامت چندساله با عنوان استعداد: سازندهٔ شرکت. کارت چندسالهٔ استعداد حداکثر چهار سال اعتبار دارد و تمدید آن مانند درخواست اولیه انجام می‌شود. اگر متقاضی از قبل کارت اقامت، کارت اقامت بلندمدت اتحادیه اروپا یا کارت چندسالهٔ استعداد داشته باشد، برای برخی درخواست‌های کارآفرینی/حرفه‌ای نیازی به اقدام دوباره نیست؛ این معافیت به همهٔ زیرمسیرها تعمیم داده نمی‌شود.',
        'For company creation there are two distinct routes: a temporary residence permit as entrepreneur/professional and a multi-year residence card as Talent: company creator. The multi-year Talent card lasts up to four years and is renewed in the same way as the initial application. If the applicant already holds a residence card, an EU long-term card or a multi-year Talent card, some entrepreneur/professional steps may not be needed; this is not a blanket exemption for every Talent subroute.'
    ),
    'pt_highly_qualified': (
        'در شاخهٔ فعالیت بسیار تخصصیِ کارمندی، قرارداد یا وعدهٔ معتبر دست‌کم شش ماهه لازم است و حقوق باید دست‌کم یک‌ونیم برابر میانگین سالانهٔ حقوق ناخالص ملی یا سه برابر شاخص حمایت اجتماعی باشد. برای فعالیت‌های گروه‌های بین‌المللی اول و دوم، حداقل حقوق یک‌ونیم برابر نیست؛ یک‌ودو دهم برابر میانگین سالانه یا دو برابر شاخص حمایت اجتماعی ملاک است. در حرفهٔ دارای مقررات باید مجوز حرفه در پرتغال و در حرفهٔ بدون مقررات باید صلاحیت حرفه‌ای بالا برای همان فعالیت اثبات شود.',
        'For subordinate highly qualified activity, a valid contract or promise of at least six months is required and salary must be at least 1.5 times the national average annual gross salary or three times the social-support index. For activities in the first and second international category groups, the floor is 1.2 times the national average annual gross salary or two times the social-support index. Regulated professions require proof of authorisation to practise in Portugal; unregulated professions require proof of high professional qualifications for the specified activity or sector.'
    ),
    'sg_one_pass': (
        'دارندگان این مجوز از چارچوب امتیازی تکمیل‌پذیری و الزام آگهی عادلانهٔ شغل معاف‌اند. آن‌ها می‌توانند هم‌زمان چند شرکت را راه‌اندازی، اداره و در آن‌ها کار کنند، مشروط به شروط قرارداد استخدامی، و با تغییر شغل نیازی به درخواست دوبارهٔ مجوز ندارند. همسر دارنده می‌تواند برای کار با نامهٔ رضایت درخواست دهد. این انعطاف‌ها به معنی معافیت از مالیات یا تضمین تمدید نیست.',
        'Holders are exempt from COMPASS and Fair Consideration Framework job-advertising requirements. They may concurrently start, operate and work for multiple companies, subject to employment-contract terms, and do not need to reapply for a pass when changing jobs. The holder’s spouse may apply to work on a Letter of Consent. These flexibilities do not exempt the holder from income tax or guarantee renewal.'
    ),
}
files = {
    'au_sid': 'a',
    'ca_study': 'a',
    'de_student': 'a',
    'nl_student': 'a',
    'uk_student': 'a',
    'fr_talent': 'b',
    'pt_highly_qualified': 'c',
    'sg_one_pass': 'd',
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
assert s.count('DATASET_VERSION = "2.0.89"') == 1
p.write_text(s.replace('DATASET_VERSION = "2.0.89"', 'DATASET_VERSION = "2.0.90"'))
