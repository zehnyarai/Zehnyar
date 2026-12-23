import { RESEARCH } from '../research'
import { CheckList } from './ui'

/** Resolve from the bundled registry, never from generated text or backup metadata. */
export default function StudyDetails({ sourceId }: { sourceId: string }) {
  const source = RESEARCH.records.find((r) => r.id === sourceId)
  const study = source?.study
  if (!study) return null
  return (
    <details className="quiet-details study-details">
      <summary>شناسنامهٔ آزمایش و حدود کاربرد</summary>
      <p className="muted">
        شناسنامهٔ منبع در فهرست فعلی؛ به معنی بازتحلیل گزارش ذخیره‌شده یا تأیید علمی اپ نیست.
      </p>
      <dl>
        {[
          ['نشریه', study.journal],
          ['طرح مطالعه', study.design],
          ['جمعیت و محل آزمون', study.population],
          ['مدت پیگیری', study.duration],
          ['گروه مقایسه', study.comparator],
          ['چه بخشی واقعاً مرور شده؟', study.review_scope],
        ].map(([label, value]) => (
          <div key={label}>
            <dt>
              <strong>{label}</strong>
            </dt>
            <dd>{value}</dd>
          </div>
        ))}
      </dl>
      <h4>پیامدهای بررسی‌شده</h4>
      <CheckList items={study.outcomes} />
      <h4>برای تطبیق با این باغ چه داده‌ای لازم است؟</h4>
      <CheckList items={study.required_context} />
      <h4>این مقاله چه چیزی را ثابت نمی‌کند؟</h4>
      <CheckList items={study.not_established} />
      <p dir="ltr">DOI: {source.doi}</p>
    </details>
  )
}
