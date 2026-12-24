import { ArrowLeft, Database, FileSearch, LockKeyhole, Sprout, Wallet } from 'lucide-react'
import type { AppContext } from '../types'
import { APP_VERSION, IS_STANDALONE } from '../config'
import { fa } from '../api'
import { analysisReadiness, dataPolicy } from '../trust'
import { RESEARCH, isDecisionEvidence } from '../research'

export default function Trust({ ctx }: { ctx: AppContext }) {
  const policy = dataPolicy(IS_STANDALONE)
  const readiness = analysisReadiness(ctx.data.services)
  const eligible = RESEARCH.records.filter(isDecisionEvidence).length
  return (
    <div className="trust-page">
      <section className="trust-page-hero">
        <span className="desk-eyebrow">
          <Sprout size={19} /> اعتماد با توضیح روشن، نه وعده بزرگ
        </span>
        <h1>شفافیت و حدود پستینو</h1>
        <p>چه چیزی ثبت می‌شود، چه چیزی تحلیل می‌شود و کجا باید از کارشناس کمک بگیرید؟</p>
        <span className="trust-pilot">
          نسخه {APP_VERSION.replace(/\d/g, (n) => fa(Number(n)))} رابط · پایلوت، بدون تأیید علمی
          محلی
        </span>
      </section>
      <section className="trust-facts" aria-label="وضعیت واقعی قابلیت‌ها">
        <article>
          <FileSearch size={23} />
          <h2>{readiness.label}</h2>
          <p>{readiness.detail}</p>
          <p>
            عکس، غلظت عناصر، علت قطعی بیماری یا نبود آفلاتوکسین را ثابت نمی‌کند. توصیه سم و کود
            نیازمند آزمایش و بررسی کارشناس محلی است.
          </p>
          <button className="text-button" onClick={() => ctx.startAnalysis()}>
            ثبت عکس یا درخواست بررسی <ArrowLeft size={16} />
          </button>
        </article>
        <article>
          <Database size={23} />
          <h2>منابع قابل بررسی، نه دانش بی‌خطا</h2>
          <p>
            {fa(RESEARCH.records.length)} رکورد پژوهشی و {fa(ctx.knowledge.articles.length)} راهنمای
            آموزشی همراه برنامه است؛ {fa(eligible)} رکورد حداقل شرایط ورود به بسته شواهد را دارند،
            نه گواهی کیفیت.
          </p>
          <p>
            مرور گزینشی ایران و جهان است، نه پوشش جامع یا جستجوی زنده تازه‌ترین مقالات. اعتبار زراعی
            خروجی‌ها در باغ‌های ایران هنوز تأیید نشده است.
          </p>
          <button className="text-button" onClick={() => ctx.navigate('knowledge')}>
            دیدن راهنماها و شناسنامه منابع <ArrowLeft size={16} />
          </button>
        </article>
        <article>
          <LockKeyhole size={23} />
          <h2>
            {IS_STANDALONE
              ? 'ذخیره روی دستگاه؛ تحلیل آنلاین با رضایت'
              : 'حساب سروری؛ با ذخیره محلی متفاوت است'}
          </h2>
          <p>{policy.storage}</p>
          <details>
            <summary>دقیقاً چه چیزی برای تحلیل فرستاده می‌شود؟</summary>
            <p>{policy.transmission}</p>
          </details>
          <button className="text-button" onClick={() => ctx.navigate('settings')}>
            مدیریت داده‌ها و خروجی‌ها <ArrowLeft size={16} />
          </button>
        </article>
        <article>
          <Wallet size={23} />
          <h2>اعتبار و پرداخت با توضیح روشن</h2>
          <p>{policy.billing}</p>
          <p>
            ارسال ناموفق تحلیل نباید یک نوبت موفق محسوب شود. سهمیه سرویس آنلاین و اعتبار داخل پستینو
            دو موضوع متفاوت‌اند؛ هزینه صفر یا دسترسی همیشگی تضمین نمی‌شود.
          </p>
          <button className="text-button" onClick={() => ctx.navigate('subscription')}>
            مشاهده سهمیه، مبلغ و رسیدها <ArrowLeft size={16} />
          </button>
        </article>
      </section>
      <section className="trust-boundaries">
        <h2>قبل از تصمیم مهم</h2>
        <ol>
          <li>
            <strong>نوع مدرک را ببینید.</strong> عکس ثبت‌شده، برداشت هوش مصنوعی، آزمایش و نظر
            کارشناس یکسان نیستند؛ نمایش گزارش به معنی تأیید کارشناس نیست.
          </li>
          <li>
            <strong>محدودیت را بخوانید.</strong> خبر، تجربه شخصی یا همبستگی پژوهش، اثبات اثر سم و
            کود در باغ شما نیست.
          </li>
          <li>
            <strong>اصل اطلاعات را نگه دارید.</strong> {policy.backup}
          </li>
          <li>
            <strong>وضعیت‌های اعلام‌نشده را فرض نکنید.</strong> داده دستی اقلیم، هشدار زنده آفت یا
            پیش‌بینی یخبندان نیست. اپ به‌تنهایی جای شبکه پشتیبانی انسانی یا بازدید کارشناس را
            نمی‌گیرد.
          </li>
        </ol>
        <p>
          این صفحه توضیح محصول است؛ گواهی رسمی، تضمین خسارت‌ندیدن یا جایگزین سیاست حقوقی نهایی نیست.
        </p>
      </section>
    </div>
  )
}
