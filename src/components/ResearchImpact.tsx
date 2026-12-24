import { linkedResearchClaims } from '../evidence'
import type { ScientificBasis } from '../evidence'

/** One concise, case-linked implication near the answer; methods stay in the existing disclosure. */
export default function ResearchImpact({ basis }: { basis?: ScientificBasis }) {
  if (basis?.case_linkage !== 'structural-only') return null
  const first = linkedResearchClaims(basis)[0]
  if (!first)
    return (
      <p className="research-impact-gap">
        برای این پاسخ، ادعای پژوهشیِ متصل به داده‌های همین درخواست ثبت نشده است؛ این به معنی نبود
        پژوهش در جهان نیست.
      </p>
    )
  return (
    <aside className="research-impact" aria-label="اثر پژوهش در این پاسخ">
      <strong>پژوهش چه اثری بر این پاسخ دارد؟</strong>
      <p>{first.claim.decision_impact}</p>
      <small>
        برداشت پیشنهادی از مطالعه؛ نه تأیید مستقل تشخیص. جزئیات در «منطق بررسی و پشتوانهٔ علمی».
      </small>
    </aside>
  )
}
