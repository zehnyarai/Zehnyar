import type { AppContext } from '../types'
import { RESEARCH, isDecisionEvidence } from '../research'
import knowledge from '../data/knowledge.json'
import { fa } from '../api'

/** Catalog provenance, never a simulated live database or provider-connection status. */
export default function ResearchConnectionInfo({ ctx }: { ctx: Pick<AppContext, 'navigate'> }) {
  const eligible = RESEARCH.records.filter(isDecisionEvidence).length
  return (
    <details className="orchard-care" aria-label="پشتوانه علمی تحلیل">
      <summary>هوش مصنوعی و منابع علمی چگونه به تحلیل وصل‌اند؟</summary>
      <p>
        عکس و نتایج آزمایش، زمینه باغ و بسته‌ای کوچک از منابع مرتبط وارد تحلیل می‌شوند. پاسخ باید
        مشاهده، گفته باغدار و یافته پژوهش را جدا کند و برای ادعاهای پژوهشی منبع و محدودیت کاربرد
        بدهد. این اتصال در مسیر عکس و تفسیر خاک/آب است؛ صرفاً کتابخانه جداگانه نیست.
      </p>
      <p>
        مجموعه همراه برنامه: {fa(RESEARCH.records.length)} رکورد پژوهشی، {fa(eligible)} رکورد دارای
        حداقل شرایط ورود به بسته شواهد و {fa(knowledge.articles.length)} راهنمای آموزشی. این شمارش،
        گواهی کیفیت یا تأیید همه منابع نیست.
      </p>
      <p>
        بازیابی از مجموعه گزینش‌شده و نسخه‌دارِ ایران و جهان انجام می‌شود؛ جستجوی زنده یا اشتراک همه
        پایگاه‌های علمی فعال نیست. تازه‌ترین مقالات خودکار دریافت نمی‌شوند و پوشش جامع همه مناطق
        وجود ندارد.
      </p>
      <p>
        پاسخ متنی موفق فقط اتصال را می‌آزماید؛ دقت عکس باید جدا بررسی شود. اعتبار زراعی محلی هنوز
        تأیید نشده است. نیاز کودی از رنگ برگ تعیین نمی‌شود؛ آزمایش خاک، آب و بافت برگ با روش، تاریخ
        و زمینه باغ لازم است.
      </p>
      <button type="button" className="text-button" onClick={() => ctx.navigate('knowledge')}>
        مشاهده راهنماها و شناسنامه منابع
      </button>
    </details>
  )
}
