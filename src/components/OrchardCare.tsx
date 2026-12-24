import IranAssessment from './IranAssessment'
import type { AssessmentContext } from '../iranAssessment'
import { useState } from 'react'
import { IRAN_MANAGEMENT, ORCHARD_STAGES, orchardContext } from '../orchardContext'
import type { Orchard } from '../types'
import { RESEARCH } from '../research'

/** Educational planning, available offline. Never infer the stage from a month/province. */
export default function OrchardCare({
  orchards,
  orchardId,
  stage,
  assessment,
  showAssessment = true,
}: {
  orchards: Orchard[]
  orchardId?: string
  stage?: string
  showAssessment?: boolean
  assessment?: AssessmentContext
}) {
  const [selected, setSelected] = useState('')
  const [observedStage, setObservedStage] = useState('')
  const orchard = orchards.find((o) => o.id === (orchardId ?? selected))
  const pack = orchardContext(orchard, {}, stage ?? observedStage)
  const guide = pack.stage_guide
  const labels: Record<string, string> = {
    province: 'استان',
    city: 'شهر',
    cultivar: 'رقم',
    rootstock: 'پایه',
    soil_texture: 'بافت خاک',
    drainage: 'زهکشی',
    phenology: 'مرحله رشد',
    phenology_date: 'تاریخ مشاهده مرحله',
  }
  return (
    <details className="reference-card orchard-care">
      <summary>راهنمای مراقبت باغ در شرایط ایران — بر اساس مرحله رشد</summary>
      <p className="muted">
        {IRAN_MANAGEMENT.scope} ماه و استان به‌تنهایی زمان آبدهی، کوددهی یا آفت‌کشی را تعیین
        نمی‌کنند.
      </p>
      {orchardId === undefined && (
        <label>
          باغ برای تطبیق راهنما
          <select
            value={selected}
            onChange={(e) => {
              setSelected(e.target.value)
              setObservedStage('')
            }}
          >
            <option value="">بدون باغ مشخص</option>
            {orchards.map((o) => (
              <option value={o.id} key={o.id}>
                {o.name}
              </option>
            ))}
          </select>
        </label>
      )}
      {stage === undefined && (
        <label>
          مرحله‌ای که اکنون مشاهده کرده‌اید (صرفاً برای مرور راهنما)
          <select value={observedStage} onChange={(e) => setObservedStage(e.target.value)}>
            <option value="">از مشاهده تاریخ‌دار پرونده / نامشخص</option>
            {ORCHARD_STAGES.map((s) => (
              <option key={s}>{s}</option>
            ))}
          </select>
        </label>
      )}
      {orchard?.phenology && (
        <p>
          آخرین مرحله ثبت‌شده: {orchard.phenology} —{' '}
          {orchard.phenology_date || 'بدون تاریخ؛ برای زمان‌بندی قابل استفاده نیست'}. مرحله امروز
          باید دوباره تأیید شود.
        </p>
      )}
      {!!pack.missing_profile.length && (
        <p className="muted">
          برای تطبیق دقیق‌تر در «ویرایش باغ» تکمیل کنید:{' '}
          {pack.missing_profile.map((k) => labels[k] ?? k).join('، ')}. هیچ مقدار خالی صفر یا طبیعی
          فرض نمی‌شود.
        </p>
      )}
      {guide ? (
        <>
          <h3>
            {guide.stage} · {guide.window}
          </h3>
          <ul>
            {[
              ['آبیاری', guide.irrigation],
              ['تغذیه', guide.nutrition],
              ['آفات', guide.pest_monitoring],
              ['رسیدگی', guide.care],
            ].map(([title, text]) => (
              <li key={title}>
                <strong>{title}: </strong>
                {text}
              </li>
            ))}
          </ul>
        </>
      ) : (
        <p>
          مرحله رشد نامشخص است؛ برای نمایش مراقبت متناسب، مشاهده فعلی را انتخاب کنید. برنامه از روی
          تاریخ گوشی حدس زده نمی‌شود.
        </p>
      )}
      <p>
        عکس برگ، اندازه‌گیری عناصر نیست. برای نتیجه علمی، روش و تاریخ آزمایش خاک/آب، نمونه برگ و
        سوابق آبدهی و مصرف نهاده‌ها لازم‌اند. اپ هواشناسی زنده و تأیید کارشناس محلی ندارد.
      </p>
      {showAssessment && (
        <IranAssessment context={{ ...assessment, stage: stage ?? observedStage }} />
      )}
      <details>
        <summary>پژوهش‌های پایه و محدودیت تعمیم</summary>
        <p>
          این چک‌لیست تلفیق آموزشی منابع است؛ هر مقاله پشتوانه تمام بندها نیست. شرایط مطالعه و
          محدودیت‌ها در بخش پژوهش‌ها قابل بررسی‌اند.
        </p>
        {RESEARCH.records
          .filter((r) => IRAN_MANAGEMENT.research_ids.includes(r.id))
          .map((r) => (
            <p key={r.id}>
              <a href={r.url} target="_blank" rel="noreferrer">
                {r.title} ({r.year})
              </a>
              <br />
              {r.limitations}
            </p>
          ))}
      </details>
    </details>
  )
}
