import { ORCHARD_STAGES } from '../orchardContext'
import OrchardCare from '../components/OrchardCare'
import { useCallback, useEffect, useRef, useState } from 'react'
import {
  ArrowLeft,
  Bug,
  Camera,
  FileImage,
  Info,
  ShieldCheck,
  Trash2,
  Upload,
  Wallet,
} from 'lucide-react'
import type { AppContext, Report } from '../types'
import { IS_STANDALONE } from '../config'
import { api, checkImage, errorMessage, fa, takePhoto } from '../api'
import { Spinner } from '../components/ui'
import Paywall, { isQuotaError } from '../components/Paywall'
import type { QuotaPayload } from '../quota'
import { ScientificPlan } from '../components/scientific'
import { EMPTY_CONTEXT, SYMPTOMS, validateContext } from '../scientific'
import type { DiagnosticContext } from '../scientific'
import {
  capturePhoto,
  fileFromCaptured,
  isUnreadableFile,
  PhotoReadError,
  previewUrl,
} from '../photoCapture'
import type { CapturedPhoto } from '../photoCapture'

const PARTS = ['برگ', 'میوه', 'شاخه و تنه', 'کل درخت', 'ریشه و طوقه', 'گل و جوانه']
const STAGES = ORCHARD_STAGES
export default function Analysis({
  ctx,
  initialFile,
  initialOrchard,
}: {
  ctx: AppContext
  initialFile?: File
  initialOrchard?: string
}) {
  // Photos are copied into memory at pick time (see photoCapture.ts): keeping only the
  // File object meant Android had already revoked the picker handle by the time the
  // farmer tapped «تحلیل تصویر», and the screen failed with a raw English read error.
  const [photos, setPhotos] = useState<CapturedPhoto[]>([])
  const [reading, setReading] = useState(false)
  const [orchard, setOrchard] = useState(initialOrchard ?? '')
  const [part, setPart] = useState('برگ')
  const [notes, setNotes] = useState('')
  const [context, setContext] = useState<DiagnosticContext>({ ...EMPTY_CONTEXT, symptoms: [] })
  const [plan, setPlan] = useState<DiagnosticContext | null>(null)
  const [consent, setConsent] = useState(false)
  const [needConsent, setNeedConsent] = useState(false)
  const [quota, setQuota] = useState<QuotaPayload | null>(null)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')
  const [drag, setDrag] = useState(false)
  const upload = useRef<HTMLInputElement>(null),
    camera = useRef<HTMLInputElement>(null),
    consentBox = useRef<HTMLInputElement>(null)
  // In the offline edition this reflects the owner's own on-device key.
  const configured = ctx.data.services.vision_configured
  // Two free analyses, then the paid package; the counter lives on this device.
  const loadQuota = useCallback(async () => {
    if (!IS_STANDALONE) return
    try {
      setQuota(await api<QuotaPayload>('/local/quota'))
    } catch {
      /* keep the last known view; the analysis call itself enforces the quota */
    }
  }, [])
  useEffect(() => {
    void loadQuota()
  }, [loadQuota])
  const blocked = IS_STANDALONE && quota?.blocked === true
  // Previews come from the in-memory copy, so a revoked picker handle cannot blank them.
  const [previews, setPreviews] = useState<string[]>([])
  useEffect(() => {
    const urls = photos.map(previewUrl)
    setPreviews(urls)
    return () => urls.forEach((url) => URL.revokeObjectURL(url))
  }, [photos])
  const files = photos
  const capture = useCallback(
    async (incoming: File[]) => {
      if (!incoming.length) return
      const invalid = incoming.map(checkImage).find(Boolean)
      if (invalid) {
        setError(invalid)
        return
      }
      if (photos.length + incoming.length > 4) {
        setError('حداکثر چهار تصویر: علامت نزدیک، پشت برگ، نمای تاج و بخش مرتبط.')
        return
      }
      setReading(true)
      setError('')
      try {
        const captured: CapturedPhoto[] = []
        for (const file of incoming) captured.push(await capturePhoto(file))
        setPhotos((old) => [...old, ...captured].slice(0, 4))
      } catch (e) {
        setError(
          e instanceof PhotoReadError || isUnreadableFile(e)
            ? e instanceof Error
              ? e.message
              : 'عکس خوانده نشد؛ دوباره انتخاب کنید.'
            : errorMessage(e)
        )
      } finally {
        setReading(false)
      }
    },
    [photos.length]
  )
  // A photo passed in from another screen is copied right away as well.
  useEffect(() => {
    if (initialFile) void capture([initialFile])
    // The first render only; later picks go through the inputs.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])
  function select(incoming: File[]) {
    void capture(incoming)
  }
  function update<K extends keyof DiagnosticContext>(key: K, value: DiagnosticContext[K]) {
    setContext((old) => ({ ...old, [key]: value }))
    setPlan(null)
  }
  function chooseOrchard(value: string) {
    setOrchard(value)
    const o = ctx.data.orchards.find((o) => o.id === value)
    setContext((old) => ({
      ...old,
      stage: '',
      province: o?.province ?? '',
      cultivar: o?.cultivar ?? '',
      age: o ? String(o.age) : '',
      irrigation: o?.irrigation ?? '',
    }))
    setPlan(null)
  }
  async function submit(mode: 'analyze' | 'save') {
    if (busy || reading || !photos.length) return
    setError('')
    if (mode === 'analyze' && !configured) {
      setError(
        'تحلیل عکس هنوز فعال نشده است؛ عکس‌ها را می‌توانید ذخیره کنید و برنامه بررسی و مراقبت را ببینید.'
      )
      return
    }
    if (mode === 'analyze' && !consent) {
      // The consent box used to be hidden in the offline edition, so this dead end was the
      // only thing a farmer could reach. Now the box is always on screen and we take the
      // owner straight to it instead of only printing an error.
      setNeedConsent(true)
      if (IS_STANDALONE)
        setError(
          'برای شروع، کادر «رضایت آگاهانه» را در همین صفحه تیک بزنید؛ بدون آن هیچ عکسی به سرویس تحلیل فرستاده نمی‌شود.'
        )
      else setError('ارسال تصاویر و اطلاعات باغ به سرویس تحلیل نیاز به تأیید آگاهانه شما دارد.')
      // jsdom has no scrollIntoView; the focus hint is what the tests assert.
      consentBox.current?.scrollIntoView?.({ block: 'center', behavior: 'smooth' })
      consentBox.current?.focus()
      return
    }
    // The offline edition has no server account: the photos stay on this phone, so a
    // login prompt here used to swallow the tap and make «تحلیل عکس» look dead.
    if (mode === 'analyze' && !IS_STANDALONE && (!ctx.data.user || ctx.data.user.is_demo)) {
      ctx.openAuth()
      return
    }
    let checked: DiagnosticContext
    try {
      checked = validateContext(context)
    } catch (e) {
      setError(errorMessage(e))
      return
    }
    setBusy(true)
    // Fresh in-memory Files: identical bytes, but no dependency on the picker's handle.
    const uploads = photos.map(fileFromCaptured)
    const body = new FormData()
    body.append('image', uploads[0])
    uploads.slice(1).forEach((file) => body.append('additional_images', file))
    body.append('orchard_id', orchard)
    body.append('tree_part', part)
    body.append('notes', notes)
    body.append('context', JSON.stringify(checked))
    body.append('consent', String(consent))
    try {
      // Offline edition: the photo set is stored on the device first, then screened with
      // the owner's own key. A failed screening never destroys the saved photos.
      const saved = await api<Report>(
        IS_STANDALONE ? '/local/photos' : mode === 'analyze' ? '/analyses' : '/photos',
        { method: 'POST', body }
      )
      const report =
        IS_STANDALONE && mode === 'analyze'
          ? await api<Report>('/local/analyses', {
              method: 'POST',
              body: JSON.stringify({ report_id: saved.id, consent }),
            })
          : saved
      ctx.openReport(report)
      try {
        await ctx.refresh()
      } catch {
        ctx.notify(
          'گزارش دریافت شد؛ بازخوانی موجودی/تاریخچه ممکن نشد. دوباره تحلیل ارسال نکنید.',
          'error'
        )
      }
      ctx.notify(
        mode === 'analyze'
          ? 'پاسخ علمی آماده شد؛ عکس‌ها روی دستگاه ذخیره شدند. برای اطمینان بیشتر با کارشناس باغ پسته مشورت کنید.'
          : 'پرونده عکس و اطلاعات ذخیره شد؛ تصویر تحلیل نشده است.',
        'success'
      )
    } catch (e) {
      if (isQuotaError(e)) {
        await loadQuota()
        setError('')
        ctx.notify('تحلیل‌های رایگان این دستگاه تمام شده؛ برای ادامه یک بسته تهیه کنید.', 'info')
      } else {
        setError(errorMessage(e))
      }
    } finally {
      setBusy(false)
      if (mode === 'analyze') void loadQuota()
    }
  }
  return (
    <div className="reference-page scan-page">
      <div className="reference-heading">
        <span className="feature-icon red">
          <Bug size={28} />
        </span>
        <div>
          <h1>اسکن و تشخیص احتمال آفت</h1>
          <p>عکس برگ، میوه، شاخه، تنه یا هر بخش درخت پسته را همراه اطلاعات باغ ثبت کنید.</p>
        </div>
      </div>
      {IS_STANDALONE && !configured && (
        <p className="activation-line">
          <Info size={16} /> تحلیل هوشمند هنوز راه‌اندازی نشده است؛ مدیر آن را از «پنل مدیر» فعال
          می‌کند. ذخیرهٔ عکس و برنامهٔ بررسی بدون آن هم کار می‌کند.
        </p>
      )}
      <section className="reference-card scan-card">
        <div
          className={`reference-dropzone ${drag ? 'is-dragging' : ''} ${files.length ? 'with-previews' : ''}`}
          onDragOver={(e) => {
            e.preventDefault()
            setDrag(true)
          }}
          onDragLeave={() => setDrag(false)}
          onDrop={(e) => {
            e.preventDefault()
            setDrag(false)
            if (!busy) select(Array.from(e.dataTransfer.files))
          }}
        >
          {files.length ? (
            <div className="photo-grid">
              {files.map((file, i) => (
                <figure key={`${file.name}-${i}`}>
                  <img src={previews[i]} alt={`تصویر انتخاب‌شده ${fa(i + 1)} برای بررسی`} />
                  <figcaption>
                    <FileImage size={14} />
                    <span>
                      {i === 0 ? 'تصویر اصلی' : 'زاویه تکمیلی'} · {file.name}
                    </span>
                    <button
                      type="button"
                      className="icon-button"
                      aria-label={`حذف تصویر ${i + 1}`}
                      disabled={busy || reading}
                      onClick={() => setPhotos((old) => old.filter((_, j) => j !== i))}
                    >
                      <Trash2 size={16} />
                    </button>
                  </figcaption>
                </figure>
              ))}
            </div>
          ) : (
            <>
              <span className="camera-circle">
                <Camera size={34} />
              </span>
              <h2>عکس برگ یا هر قسمت درخت را اینجا بارگذاری کنید</h2>
              <p>JPG، PNG یا WebP — هر تصویر حداکثر ۶ مگابایت</p>
              <p className="muted">تا ۴ زاویه از یک مسئله؛ نمای نزدیک، پشت برگ و نمای کامل درخت</p>
            </>
          )}
          {reading && (
            <p className="muted reading-line">
              <Spinner /> خواندن عکس روی همین دستگاه…
            </p>
          )}
          <div className="upload-actions">
            <button
              className="button secondary"
              disabled={busy || reading || files.length >= 4}
              onClick={() => upload.current?.click()}
            >
              <Upload size={18} />
              {files.length ? 'افزودن زاویه دیگر' : 'انتخاب فایل'}
            </button>
            <button
              className="button secondary"
              disabled={busy || reading || files.length >= 4}
              onClick={() =>
                void takePhoto(
                  () => camera.current?.click(),
                  (file) => select([file])
                ).catch((e) => setError(errorMessage(e)))
              }
            >
              <Camera size={18} />
              گرفتن عکس
            </button>
          </div>
        </div>
        <input
          ref={upload}
          type="file"
          hidden
          multiple
          accept="image/jpeg,image/png,image/webp"
          aria-label="انتخاب تصاویر درخت"
          onChange={(e) => {
            select(Array.from(e.target.files ?? []))
            e.target.value = ''
          }}
        />
        <input
          ref={camera}
          type="file"
          hidden
          accept="image/*"
          capture="environment"
          aria-label="دوربین درخت"
          onChange={(e) => {
            select(Array.from(e.target.files ?? []))
            e.target.value = ''
          }}
        />
      </section>
      <section className="reference-card diagnostic-form">
        <h2>
          <LeafIcon /> چند نکتهٔ کوتاه
        </h2>
        <div className="reference-form-grid">
          <label>
            باغ
            <select value={orchard} onChange={(e) => chooseOrchard(e.target.value)} disabled={busy}>
              <option value="">بدون باغ مشخص</option>
              {ctx.data.orchards.map((o) => (
                <option value={o.id} key={o.id}>
                  {o.name}
                </option>
              ))}
            </select>
          </label>
          <label>
            بخش درخت
            <select value={part} onChange={(e) => setPart(e.target.value)} disabled={busy}>
              {PARTS.map((p) => (
                <option key={p}>{p}</option>
              ))}
            </select>
          </label>
        </div>
        <OrchardCare
          orchards={ctx.data.orchards}
          orchardId={orchard}
          stage={context.stage}
          assessment={{ part, symptoms: context.symptoms }}
        />
        <fieldset className="symptoms-fieldset" disabled={busy}>
          <legend>چه نشانه‌هایی خودتان مشاهده کرده‌اید؟</legend>
          <div className="symptom-options">
            {SYMPTOMS.map((s) => (
              <label key={s.id}>
                <input
                  type="checkbox"
                  checked={context.symptoms.includes(s.id)}
                  onChange={(e) =>
                    update(
                      'symptoms',
                      e.target.checked
                        ? [...context.symptoms, s.id]
                        : context.symptoms.filter((id) => id !== s.id)
                    )
                  }
                />
                {s.label}
              </label>
            ))}
          </div>
        </fieldset>
        <details className="advanced-fields">
          <summary>زمینهٔ باغ و جزئیات بیشتر (اختیاری) — دقت بررسی را بالا می‌برد</summary>
          <p className="muted">
            خالی گذاشتن اشکالی ندارد؛ نتیجه فقط کلی‌تر می‌شود. هیچ فیلدی اجباری نیست.
          </p>
          <div className="reference-form-grid">
            <label>
              استان / منطقه
              <input
                value={context.province}
                maxLength={160}
                onChange={(e) => update('province', e.target.value)}
                placeholder="مثلاً کرمان، رفسنجان"
                disabled={busy}
              />
            </label>
            <label>
              رقم و پایه (اگر می‌دانید)
              <input
                value={context.cultivar}
                maxLength={160}
                onChange={(e) => update('cultivar', e.target.value)}
                placeholder="مثلاً احمدآقایی؛ پایه نامشخص"
                disabled={busy}
              />
            </label>
            <label>
              سن درخت (سال)
              <input
                type="number"
                min="0"
                max="150"
                value={context.age}
                onChange={(e) => update('age', e.target.value)}
                placeholder="نامشخص"
                disabled={busy}
              />
            </label>
            <label>
              مرحله رشد
              <select
                value={context.stage}
                onChange={(e) => update('stage', e.target.value)}
                disabled={busy}
              >
                <option value="">نامشخص</option>
                {STAGES.map((s) => (
                  <option key={s}>{s}</option>
                ))}
              </select>
            </label>
            <label>
              مدت شروع علائم (روز)
              <input
                type="number"
                min="0"
                max="3650"
                value={context.duration}
                onChange={(e) => update('duration', e.target.value)}
                placeholder="نامشخص"
                disabled={busy}
              />
            </label>
            <label>
              درگیری تقریبی باغ (%)
              <input
                type="number"
                min="0"
                max="100"
                value={context.affected_percent}
                onChange={(e) => update('affected_percent', e.target.value)}
                placeholder="مشاهده شما، نه محاسبه تصویر"
                disabled={busy}
              />
            </label>
            <label>
              پراکندگی علائم
              <select
                value={context.distribution}
                onChange={(e) => update('distribution', e.target.value)}
                disabled={busy}
              >
                <option value="">نامشخص</option>
                {[
                  'یک شاخه',
                  'یک درخت',
                  'چند درخت پراکنده',
                  'یک ردیف یا لکه باغ',
                  'بخش عمده باغ',
                ].map((s) => (
                  <option key={s}>{s}</option>
                ))}
              </select>
            </label>
            <label>
              روش / آخرین آبیاری
              <input
                value={context.irrigation}
                maxLength={160}
                onChange={(e) => update('irrigation', e.target.value)}
                placeholder="روش، تاریخ و مشکل احتمالی"
                disabled={busy}
              />
            </label>
          </div>
          <label className="full-label">
            سابقه کود، سم، تنش هوا یا آزمایش اخیر
            <textarea
              value={context.recent_inputs}
              maxLength={1000}
              rows={3}
              onChange={(e) => update('recent_inputs', e.target.value)}
              placeholder="نام و تاریخ مصرف، تنش اخیر و نتیجه آزمایش در صورت وجود؛ بدون اطلاعات شخصی"
              disabled={busy}
            />
          </label>
          <label className="full-label">
            توضیحات اختیاری
            <textarea
              value={notes}
              maxLength={1000}
              rows={3}
              onChange={(e) => setNotes(e.target.value)}
              placeholder="روند علائم، هدف شما و اطلاعاتی که در عکس معلوم نیست…"
              disabled={busy}
            />
            <span className="character-count">{fa(notes.length)} / ۱٬۰۰۰</span>
          </label>
        </details>
        <label className={needConsent && !consent ? 'consent-check attention' : 'consent-check'}>
          <input
            ref={consentBox}
            type="checkbox"
            checked={consent}
            onChange={(e) => {
              setConsent(e.target.checked)
              if (e.target.checked) {
                setNeedConsent(false)
                setError('')
              }
            }}
            disabled={busy}
          />
          <span>
            {IS_STANDALONE ? (
              <>
                با تیک‌زدن این کادر اجازه می‌دهم تصویر بدون EXIF/GPS و اطلاعات باغ، برای بررسی به
                سرویس تحلیل ارسال شود. داده اقلیم دستی هم‌استان، آزمایش‌های مرتبط و تجربه‌های همین
                باغ که اجازه استفاده داده‌ام نیز با برچسب تأییدنشده ارسال می‌شوند. نتیجه احتمالی است
                و باید با کارشناس باغ پسته یا آزمایش محلی تأیید شود.
              </>
            ) : (
              <>
                اجازه می‌دهم تصاویرِ بازتولیدشده بدون EXIF/GPS و اطلاعات باغ و آزمایش‌های مرتبط برای
                بررسی به سرویس تحلیل ارسال شوند؛ شامل داده اقلیم دستی هم‌استان، آزمایش‌های مرتبط و
                تجربه‌های همین باغ که اجازه استفاده داده‌ام، با برچسب تأییدنشده. نتیجه احتمالی است و
                باید با کارشناس تأیید شود.
              </>
            )}
          </span>
        </label>
        {error && (
          <div className="form-error" role="alert">
            {error}
            {error.includes('وارد حساب') && (
              <button className="text-button" onClick={ctx.openAuth}>
                ورود به حساب
                <ArrowLeft size={15} />
              </button>
            )}
          </div>
        )}
        {IS_STANDALONE && quota && (
          <p className={blocked ? 'quota-chip blocked' : 'quota-chip'}>
            <Wallet size={15} />
            {blocked
              ? 'تحلیل‌های رایگان تمام شده؛ پرونده‌ها و عکس‌ها بدون محدودیت کار می‌کنند.'
              : `تحلیل رایگان باقی‌مانده: ${fa(quota.free_left)} از ${fa(quota.free_limit)}`}
            {quota.credits > 0 && ` · بستهٔ خریداری‌شده: ${fa(quota.credits)}`}
          </p>
        )}
        {blocked && quota && <Paywall ctx={ctx} quota={quota} onUnlocked={loadQuota} />}
        <div className="analysis-main-actions">
          <button
            className="button primary"
            disabled={busy || reading || !files.length || blocked}
            onClick={() => void submit('analyze')}
          >
            {busy ? (
              <Spinner />
            ) : (
              <>
                <Bug size={19} />
                تحلیل تصویر و بررسی احتمال آفت
              </>
            )}
          </button>
          <button
            className="button secondary"
            disabled={busy || reading || !files.length}
            onClick={() => void submit('save')}
          >
            <Upload size={18} />
            ذخیره پرونده بدون تحلیل
          </button>
          <button
            className="button secondary"
            disabled={busy}
            onClick={() => {
              try {
                setPlan(validateContext(context))
                setError('')
              } catch (e) {
                setError(errorMessage(e))
              }
            }}
          >
            <ShieldCheck size={18} />
            نمایش برنامه بررسی و مراقبت
          </button>
        </div>
      </section>
      {plan && <ScientificPlan context={plan} ctx={ctx} />}
    </div>
  )
}
function LeafIcon() {
  return <ShieldCheck size={22} />
}
