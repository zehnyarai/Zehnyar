import { orchardContextText } from '../orchardContext'
export default function OrchardContextDetails({ value }: { value: unknown }) {
  const text = orchardContextText(value)
  return text ? (
    <details className="orchard-care saved-orchard-context">
      <summary>زمینه باغ و تجربه‌های استفاده‌شده هنگام این تحلیل</summary>
      <p style={{ whiteSpace: 'pre-wrap' }}>{text}</p>
    </details>
  ) : null
}
