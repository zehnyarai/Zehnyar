import { useId, useState } from 'react'
import { ACCESS_LABELS, RESEARCH } from '../research'
import { assessmentTopics, IRAN_ASSESSMENT } from '../iranAssessment'
import type { AssessmentContext } from '../iranAssessment'
import StudyDetails from './StudyDetails'

/** A single collapsed entry. No network call, new form, score, prescription or diagnostic inference. */
export default function IranAssessment({ context = {} }: { context?: AssessmentContext }) {
  const topics = assessmentTopics(context)
  // Reset reading choice on an actual context change, not on unrelated form edits.
  return <AssessmentPanel key={topics.map((t) => t.id).join('|')} topics={topics} />
}
function AssessmentPanel({ topics }: { topics: ReturnType<typeof assessmentTopics> }) {
  const [choice, setChoice] = useState(topics[0]?.id ?? '')
  const titleId = useId()
  const selected = topics.find((t) => t.id === choice) ?? topics[0]
  if (!selected) return null
  const sources = selected.source_ids.flatMap((id) => RESEARCH.records.filter((r) => r.id === id))
  return (
    <details className="iran-assessment">
      <summary>پژوهش ایران؛ برای ارزیابی چه چیزی ثبت کنم؟</summary>
      <p className="muted">
        {IRAN_ASSESSMENT.scope} موضوع‌ها برای مرور مرتب شده‌اند، نه تشخیص از عکس یا تأیید وجود آفت و
        کمبود.
      </p>
      {topics.length > 1 && (
        <label className="iran-assessment-choice">
          موضوع برای مرور
          <select value={selected.id} onChange={(e) => setChoice(e.target.value)}>
            {topics.map((t) => (
              <option key={t.id} value={t.id}>
                {t.label}
              </option>
            ))}
          </select>
        </label>
      )}
      <section aria-labelledby={titleId}>
        <h3 id={titleId}>{selected.label}</h3>
        <p>{selected.finding}</p>
        <h4>برای گفت‌وگو با کارشناس</h4>
        <ul>
          {selected.checks.map((item) => (
            <li key={item}>{item}</li>
          ))}
        </ul>
        <p className="iran-assessment-limit">
          <strong>حد کاربرد: </strong>
          {selected.limit}
        </p>
        <details className="iran-assessment-sources">
          <summary>منبع و شرایط مطالعه</summary>
          <p className="muted">
            این چک‌لیست تلفیق آموزشی است، نه پروتکل نمونه‌برداری مصوب یا بازتحلیل داده مقاله. نام
            شهر به‌تنهایی تطبیق مطالعه با باغ شما را ثابت نمی‌کند.
          </p>
          {sources.map((r) => (
            <article key={r.id}>
              <h4>
                {r.title} · {r.published_label}
              </h4>
              <p>
                {r.region} · {ACCESS_LABELS[r.access]}
              </p>
              <p>{r.limitations}</p>
              <StudyDetails sourceId={r.id} />
              <a href={r.url} target="_blank" rel="noreferrer">
                مشاهده اصل مقاله: {r.source_title}
              </a>
              <p className="iran-assessment-doi" dir="ltr">
                DOI: {r.doi}
              </p>
            </article>
          ))}
        </details>
      </section>
    </details>
  )
}
