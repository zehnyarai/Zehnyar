import OrchardContextDetails from './OrchardContextDetails'
import { orchardContextText } from '../orchardContext'
import StudyDetails from './StudyDetails'
import { RESEARCH } from '../research'
import ScientificBasis from './ScientificBasis'
import { scientificBasisText } from '../evidence'
import { IS_STANDALONE, assetUrl } from '../config'
import { ScientificPlan } from './scientific'
import { EXPERT_CONSULT_NOTE } from '../scientific'
import { useState } from 'react'
import {
  ArrowLeft,
  BookOpen,
  ChevronLeft,
  CircleAlert,
  Download,
  ExternalLink,
  Eye,
  FileSearch,
  FlaskConical,
  Leaf,
  ListChecks,
  ShieldCheck,
  Trash2,
} from 'lucide-react'
import type { AppContext, Article, Report } from '../types'
import { api, downloadText, errorMessage, fa, persianDate } from '../api'
import { Badge, CheckList, InfoBanner, Modal, Spinner } from './ui'

export function ArticleDetail({ article, onClose }: { article: Article; onClose: () => void }) {
  return (
    <Modal
      title="راهنمای مراقبت پسته"
      subtitle={`${article.category_label} · ${fa(article.reading_minutes)} دقیقه مطالعه`}
      onClose={onClose}
      wide
    >
      <article className="article-detail">
        <div className="article-detail-cover">
          <img src={article.image} alt="تصویر آموزشی تولیدشده از پسته" />
          <span>تصویر آموزشی تولیدشده؛ نمونه تشخیصی نیست</span>
        </div>
        <div className="article-detail-heading">
          <Badge>{article.category_label}</Badge>
          <span>
            <BookOpen size={14} />
            {fa(article.reading_minutes)} دقیقه
          </span>
        </div>
        <h1>{article.title}</h1>
        <p className="article-lead">{article.summary}</p>
        {article.sections.map((s, i) => (
          <section className="article-section" key={s.heading}>
            <span className="article-section-number">{fa(i + 1)}</span>
            <div>
              <h2>{s.heading}</h2>
              <p>{s.body}</p>
              {s.research_ids?.map((id) => {
                const source = RESEARCH.records.find((r) => r.id === id)
                return source ? (
                  <p key={id} className="section-description">
                    منبع این بخش:{' '}
                    <a href={source.url} target="_blank" rel="noreferrer">
                      {source.source_title}
                    </a>
                  </p>
                ) : null
              })}
            </div>
          </section>
        ))}
        <InfoBanner tone="warning">{article.disclaimer}</InfoBanner>
        {!!article.research_ids?.length && (
          <section aria-label="پشتوانهٔ مقاله‌ای راهنما">
            <h3>پشتوانهٔ مقاله‌ای این راهنما</h3>
            <p className="muted">
              ارتباط منبع و بخش آموزشی مشخص است؛ این ارجاع تأیید علمیِ تمام محتوای راهنما نیست.
            </p>
            {RESEARCH.records
              .filter((r) => article.research_ids?.includes(r.id))
              .map((r) => (
                <article className="evidence-source" key={r.id}>
                  <a href={r.url} target="_blank" rel="noreferrer">
                    {r.source_title}
                  </a>
                  <p>{r.finding}</p>
                  <p>محدودیت: {r.limitations}</p>
                  <StudyDetails sourceId={r.id} />
                </article>
              ))}
          </section>
        )}
        <div className="source-box">
          <h3>
            <ShieldCheck size={18} />
            منابع مطالعه و دامنه کاربرد
          </h3>
          {article.sources.map((source) => (
            <div key={source.url}>
              <a href={source.url} target="_blank" rel="noreferrer">
                {source.title}
                <ExternalLink size={14} />
              </a>
              <p>{source.scope}</p>
            </div>
          ))}
          <small>
            نسخه گردآوری: {article.version} · {persianDate(article.updated_at, { year: 'numeric' })}
            <br />
            {article.review_status}. تاریخ گردآوری به معنی بررسی زنده یا انتشار جدید منبع نیست.
          </small>
        </div>
      </article>
    </Modal>
  )
}

export function ReportDetail({
  report,
  ctx,
  onClose,
}: {
  report: Report
  ctx: AppContext
  onClose: () => void
}) {
  const [tab, setTab] = useState('observations')
  const [confirm, setConfirm] = useState(false)
  const [busy, setBusy] = useState(false)
  const d = report.data
  const record = ['local-storage', 'photo-storage'].includes(d.provider)
  async function download() {
    const text = [
      record
        ? 'پستینو — عکس و یادداشت؛ بدون تحلیل'
        : report.is_sample
          ? 'گزارش نمونه — تحلیل عکس شما نیست'
          : 'پستینو — گزارش غربالگری تصویر',
      d.title,
      report.orchard_name ?? '',
      persianDate(report.created_at, { year: 'numeric' }),
      d.summary,
      '\nمشاهدات:',
      ...d.observations,
      '\nفرضیه‌های احتمالی:',
      ...d.hypotheses.map((h) => `${h.name} — فرضیه، نه تشخیص قطعی\n${h.evidence}\n${h.next_step}`),
      '\nاقدام بعدی:',
      ...d.actions,
      '\nملاحظات تغذیه:',
      ...(d.nutrition_considerations ?? []),
      '\nراهبرد کیفیت و عملکرد:',
      ...(d.yield_quality_plan ?? []),
      '\nپایش و پیگیری:',
      ...(d.monitoring_plan ?? []),
      '\nمحدودیت‌ها:',
      ...(d.limitations ?? []),
      '\nبررسی تکمیلی:',
      ...d.needed_tests,
      '\nپرسش‌ها:',
      ...d.follow_up_questions,
      `\n${EXPERT_CONSULT_NOTE}`,
      d.disclaimer,
      `نسخه دانشنامه: ${d.knowledge_version}`,
      scientificBasisText(d.scientific_basis),
      orchardContextText(d.orchard_context),
    ].join('\n')
    try {
      const saved = await downloadText(
        `pestino-${report.is_sample ? 'SAMPLE-' : ''}${report.id.slice(0, 8)}.txt`,
        text
      )
      ctx.notify(saved ? 'نسخه متنی آماده شد.' : 'ذخیره فایل لغو شد.')
    } catch (e) {
      ctx.notify(errorMessage(e), 'error')
    }
  }
  async function remove() {
    setBusy(true)
    try {
      await api(`/reports/${report.id}`, { method: 'DELETE' })
      await ctx.refresh()
      onClose()
      ctx.notify(
        record
          ? 'عکس و یادداشت از ذخیره‌سازی دستگاه حذف شدند.'
          : 'تصویر و محتوای گزارش حذف شد. اعتبار مصرف‌شده بازنمی‌گردد.'
      )
    } catch (e) {
      ctx.notify(errorMessage(e), 'error')
    } finally {
      setBusy(false)
    }
  }
  const related = ctx.knowledge.articles.filter((a) => d.knowledge_ids.includes(a.id))
  return (
    <Modal
      title={d.title}
      subtitle={`${report.orchard_name ?? 'باغ مشخص نشده'} · ${report.tree_part} · ${persianDate(report.created_at, { year: 'numeric' })}`}
      onClose={onClose}
      wide
    >
      <div className="report-detail">
        {!!report.is_sample && (
          <InfoBanner tone="warning">
            <strong>گزارش نمونه؛ این نتیجه تحلیل عکس شما نیست.</strong> متن و امتیاز اطمینان صرفاً
            برای نمایش امکانات‌اند.
          </InfoBanner>
        )}
        <div className="report-summary">
          <div className="report-detail-image">
            <img
              src={report.image_url ?? assetUrl('/images/pistachio-leaves.jpg')}
              alt="تصویر گزارش"
            />
            {!!report.is_sample && <span>تصویر آموزشی تولیدشده</span>}
          </div>
          <div>
            <div className="report-summary-badges">
              <Badge
                tone={
                  record || d.is_pistachio !== true
                    ? 'gray'
                    : d.urgency === 'high'
                      ? 'red'
                      : d.urgency === 'medium'
                        ? 'amber'
                        : 'green'
                }
              >
                {record
                  ? 'ثبت عکس · بدون تحلیل'
                  : d.is_pistachio !== true
                    ? 'شناسایی پسته تأیید نشده'
                    : d.urgency === 'high'
                      ? 'ارجاع فوری به کارشناس'
                      : d.urgency === 'medium'
                        ? 'نیازمند بررسی تکمیلی'
                        : 'پیگیری معمول'}
              </Badge>
              {!!report.is_sample && <Badge tone="gray">نمونه نمایشی</Badge>}
            </div>
            <h3>{record ? 'پرونده عکس و یادداشت' : 'پاسخ علمی'}</h3>
            <p>{d.summary}</p>
            <p className="expert-note">
              <ShieldCheck size={16} /> {EXPERT_CONSULT_NOTE}
            </p>
            <div className="report-quality">
              <Eye size={14} />
              کیفیت / محدودیت تصویر: {d.quality}
            </div>
          </div>
        </div>
        {!!report.image_urls && report.image_urls.length > 1 && (
          <div className="report-gallery">
            {report.image_urls.map((url, i) => (
              <img key={i} src={url} alt={`زاویه ${fa(i + 1)} پرونده درخت`} />
            ))}
          </div>
        )}
        {report.context && (
          <div className="report-context">
            اطلاعات ثبت‌شده باغدار: {report.context.province || 'منطقه نامشخص'} ·{' '}
            {report.context.cultivar || 'رقم نامشخص'} · {report.context.stage || 'مرحله رشد نامشخص'}{' '}
            · مدت علائم: {report.context.duration || 'نامشخص'} روز
          </div>
        )}
        {!record && !report.is_sample && <ScientificBasis basis={d.scientific_basis} />}
        {!record && !report.is_sample && <OrchardContextDetails value={d.orchard_context} />}
        <div className="tabs report-tabs">
          {[
            ['observations', record ? 'یادداشت و محدودیت' : 'مشاهدات و احتمال‌ها', FileSearch],
            ['actions', 'اقدام و بررسی تکمیلی', ListChecks],
            ['sources', 'راهنماهای مرتبط', BookOpen],
          ].map(([id, label, Icon]) => {
            const TabIcon = Icon as typeof BookOpen
            return (
              <button
                className={tab === id ? 'active' : ''}
                onClick={() => setTab(id as string)}
                key={id as string}
              >
                <TabIcon size={16} />
                {label as string}
              </button>
            )
          })}
        </div>
        {tab === 'observations' && (
          <div className="report-tab-content">
            <h3>
              <Eye size={18} />
              {record ? 'یادداشت ثبت‌شده شما' : 'چه چیزی قابل مشاهده است؟'}
            </h3>
            <ul className="observation-list">
              {d.observations.map((o, i) => (
                <li key={i}>{o}</li>
              ))}
            </ul>
            <h3>
              <CircleAlert size={18} />
              {record ? 'تشخیص خودکار انجام نشده است' : 'فرضیه‌های محتمل، نه تشخیص قطعی'}
            </h3>
            {d.hypotheses.length ? (
              d.hypotheses.map((h) => (
                <div className="hypothesis" key={h.name}>
                  <header>
                    <strong>{h.name}</strong>
                    <Badge tone="amber">نیازمند تأیید</Badge>
                  </header>
                  <p>{h.evidence}</p>
                  <div className="hypothesis-next">
                    <ChevronLeft size={15} />
                    {h.next_step}
                  </div>
                </div>
              ))
            ) : (
              <p className="muted">
                {record
                  ? 'این نسخه فقط تصویر را نگهداری می‌کند؛ تحلیل هوشمند اجرا نشده است.'
                  : 'از این تصویر نمی‌توان فرضیه تشخیصی قابل اتکا ارائه کرد.'}
              </p>
            )}
            {!record && (
              <p className="confidence-disclaimer">
                این فرضیه‌ها دقت علمیِ اندازه‌گیری‌شده یا تشخیص قطعی نیستند؛ درصد اطمینان غیرکالیبره
                نمایش داده نمی‌شود.
              </p>
            )}
          </div>
        )}
        {tab === 'actions' && (
          <div className="report-tab-content">
            <h3>
              <ListChecks size={18} />
              قدم‌های بعدی و کم‌خطر
            </h3>
            <CheckList items={d.actions} />
            <h3>
              <FlaskConical size={18} />
              چه بررسی‌هایی کم داریم؟
            </h3>
            <ul className="observation-list">
              {d.needed_tests.length ? (
                d.needed_tests.map((t, i) => <li key={i}>{t}</li>)
              ) : (
                <li>نیاز به آزمایش با نظر کارشناس و زمینه باغ تعیین می‌شود.</li>
              )}
            </ul>
            <h3>برای دقیق‌تر شدن بررسی</h3>
            <ul className="observation-list">
              {d.follow_up_questions.map((q, i) => (
                <li key={i}>{q}</li>
              ))}
            </ul>
            {!record && (
              <div className="report-growth-section">
                {[
                  ['ملاحظات تغذیه و آزمایش', d.nutrition_considerations],
                  ['راهبرد کیفیت و محصول', d.yield_quality_plan],
                  ['برنامه پایش', d.monitoring_plan],
                  ['محدودیت‌های نتیجه', d.limitations],
                ].map(([label, items]) =>
                  Array.isArray(items) && items.length ? (
                    <section key={label as string}>
                      <h3>{label as string}</h3>
                      <CheckList items={items as string[]} />
                    </section>
                  ) : null
                )}
              </div>
            )}
            {record && report.context && <ScientificPlan context={report.context} ctx={ctx} />}
            <button
              className="button secondary"
              onClick={() => {
                onClose()
                ctx.openTask()
              }}
            >
              ثبت یادآور برای پیگیری
              <ArrowLeft size={16} />
            </button>
          </div>
        )}
        {tab === 'sources' && (
          <div className="report-tab-content">
            <p className="muted">
              راهنماها آموزشی‌اند. نسخه دانشنامه استفاده‌شده: {d.knowledge_version}
            </p>
            {related.map((a) => (
              <button
                className="related-guide"
                key={a.id}
                onClick={() => {
                  onClose()
                  ctx.openArticle(a)
                }}
              >
                <span>
                  <Leaf size={18} />
                </span>
                <div>
                  <strong>{a.title}</strong>
                  <small>
                    {a.category_label} · {fa(a.reading_minutes)} دقیقه مطالعه
                  </small>
                </div>
                <ArrowLeft size={17} />
              </button>
            ))}
          </div>
        )}
        <div className="report-disclaimer">
          <ShieldCheck size={18} />
          <p>{d.disclaimer}</p>
        </div>
        <div className="modal-actions">
          <button className="button primary" onClick={download}>
            <Download size={16} />
            دریافت گزارش متنی
          </button>
          {report.id !== 'example' && (
            <button className="button danger ghost" onClick={() => setConfirm(!confirm)}>
              <Trash2 size={15} />
              حذف گزارش و تصویر
            </button>
          )}
        </div>
        {confirm && (
          <div className="delete-confirm">
            <p>
              {record
                ? 'عکس و یادداشت از دستگاه حذف می‌شوند. بدون پشتیبان قابل بازگردانی نیستند.'
                : 'تصویر و محتوای گزارش حذف می‌شود. برای جلوگیری از تغییر سقف اعتبار، سابقه مصرف بدون متن و تصویر نگه داشته می‌شود.'}
            </p>
            <button
              className="button danger small"
              disabled={busy}
              onClick={() => {
                void remove()
              }}
            >
              {busy ? <Spinner /> : 'تأیید حذف'}
            </button>
            <button className="text-button" disabled={busy} onClick={() => setConfirm(false)}>
              انصراف
            </button>
          </div>
        )}
      </div>
    </Modal>
  )
}

export function HelpModal({
  onClose,
  privacy = false,
}: {
  onClose: () => void
  privacy?: boolean
}) {
  return (
    <Modal
      title={privacy ? 'حریم خصوصی و حدود استفاده' : 'از یک عکس، تا یک قدم آگاهانه'}
      subtitle={
        privacy
          ? 'پیش‌نویس سیاست نسخه آزمایشی؛ نیازمند بررسی پیش از انتشار'
          : 'راهنمای شروع کار با پستینو'
      }
      onClose={onClose}
    >
      {privacy ? (
        <div className="legal-copy">
          <h3>اطلاعاتی که ذخیره می‌شود</h3>
          <p>
            {IS_STANDALONE
              ? 'اطلاعات باغ، یادآورها، عکس‌ها، آزمایش‌ها و مشاهدات بازار و اقلیم فقط در ذخیره‌سازی همین دستگاه‌اند. ورود اینترنتی یا همگام‌سازی ندارید. پاک‌کردن داده‌های برنامه یا مرورگر، یا حذف برنامه می‌تواند همه داده‌ها را از بین ببرد. دستگاه را با قفل صفحه محافظت کنید و نسخه پشتیبان بگیرید.'
              : 'اطلاعات حساب، مشخصات باغ، یادآورها و گزارش‌های شما در سرور ذخیره می‌شوند. در این نسخه موقعیت دقیق GPS دریافت نمی‌شود. عکس واقعی فقط برای صاحب حساب قابل دریافت است.'}
          </p>
          <h3>ارسال تصویر با رضایت شما</h3>
          <p>
            {IS_STANDALONE
              ? 'هیچ عکس یا مشخصات باغی از این نسخه برای سرور، پرداخت یا سرویس تحلیل ارسال نمی‌شود. عکس ذخیره‌شده از پیکسل‌ها دوباره ساخته می‌شود و اطلاعات EXIF/GPS اصلی در آن کپی نمی‌شوند. لینک منابع خارجی، در صورت انتخاب خودتان، با اینترنت باز می‌شود.'
              : 'پس از تأیید شما، تصاویر، اطلاعات زمینه باغ و حداکثر سه آزمایش مرتبط برای تفسیر به سرویس تحلیل ارسال می‌شوند. اطلاعات EXIF و موقعیت فایل پیش از ذخیره و ارسال حذف می‌شوند. شرایط نگهداری سرویس خارجی باید پیش از عرضه عمومی اعلام و بررسی شود.'}
          </p>
          <h3>حذف عکس و گزارش</h3>
          <p>
            {IS_STANDALONE
              ? 'از پرونده عکس می‌توانید آن را حذف کنید. در بخش داده‌ها و پشتیبان، حذف همه داده‌های محلی هم در دسترس است. فایل‌های پشتیبان قبلی مستقل‌اند و باید جداگانه توسط شما حذف شوند؛ این فایل‌ها رمزگذاری نشده‌اند.'
              : 'از داخل گزارش می‌توانید تصویر و محتوای آن را حذف کنید. یک سابقه بدون محتوا برای محاسبه اعتبار نگه داشته می‌شود. تصاویر رسید و سوابق پرداخت خصوصی‌اند و تنها صاحب حساب و مدیر مجاز آنها را می‌بینند؛ آنها و رویدادهای امنیتی جدا نگهداری می‌شوند. مدت نگهداری و درخواست حذف اسناد مالی هنوز برای عرضه عمومی نهایی نشده است. حذف کامل حساب و سیاست نگهداری پشتیبان‌ها باید پیش از عرضه عمومی تکمیل شود.'}
          </p>
          <h3>محدودیت علمی</h3>
          <p>
            این ابزار غربالگری احتمالی است. هیچ عکس یا امتیاز اطمینانی جای آزمایش، بازدید کارشناس،
            بررسی مجوز سم و ارزیابی ایمنی محصول را نمی‌گیرد. دانشنامه اولیه هنوز تأیید تخصصی محلی
            ندارد.
          </p>
          <h3>حالت آزمایشی</h3>
          <p>
            {IS_STANDALONE
              ? 'نسخه مستقل با دفتر باغ خالی شروع می‌شود. عکس ثبت‌شده، تشخیص نیست و هیچ وجه یا اشتراکی دریافت نمی‌شود. تصاویر آموزشی تولیدشده‌اند و مدرک تشخیص نیستند.'
              : 'باغ‌ها، گزارش‌ها و تراکنش‌های نمونه مشخص هستند. تا تنظیم درگاه و سرویس، پرداخت و تحلیل واقعی انجام نمی‌شود. تصاویر آموزشی برنامه تولیدشده‌اند و مدرک تشخیص نیستند.'}
          </p>
        </div>
      ) : (
        <>
          <div className="help-intro">
            <Leaf size={32} />
            <h3>همراه باغت باش، نه فقط موقع برداشت.</h3>
            <p>پستینو مشاهده‌ها و برنامه مراقبت را یک‌جا نگه می‌دارد.</p>
          </div>
          {[
            [
              '۱',
              'باغت را بشناسان',
              'شهر، رقم، سن درخت‌ها و نوع آبیاری را ثبت کن. داده‌های نمونه جای اطلاعات باغ واقعی نیستند.',
            ],
            [
              '۲',
              'عکس روشن بگیر',
              'برای شروع، یک عکس نزدیک و بدون فیلتر از بخش مورد نظر بفرست. توضیح کوتاه از زمان شروع علائم مفید است.',
            ],
            [
              '۳',
              'با احتیاط نتیجه را دنبال کن',
              'مشاهدات را از احتمال‌ها جدا ببین. برای سم، کود یا آسیب جدی، از کارشناس محلی و آزمایش کمک بگیر.',
            ],
            [
              '۴',
              'پیگیری را فراموش نکن',
              'در تقویم یادآور بساز و تصاویر بعدی را با تاریخچه مقایسه کن.',
            ],
          ].map(([n, title, text]) => (
            <div className="help-step" key={n}>
              <span>{n}</span>
              <div>
                <h3>{title}</h3>
                <p>{text}</p>
              </div>
            </div>
          ))}
          <InfoBanner tone="warning">
            {IS_STANDALONE
              ? 'این نسخه مستقل رایگان است؛ بدون سرور نصب و اجرا می‌شود. تحلیل هوشمند و پرداخت واقعی ندارد. تأیید علمی و آزمون دستگاه واقعی همچنان لازم‌اند.'
              : 'این نسخه یک پایلوت قابل توسعه است؛ سرویس‌ها، تأیید علمی و مراحل انتشار اندروید هنوز نیاز به تکمیل دارند.'}
          </InfoBanner>
        </>
      )}
    </Modal>
  )
}
