import labels from './data/case-reference-labels.json'
export interface CaseReference {
  id: string
  label: string
}
const obj = (value: unknown): Record<string, unknown> =>
  value && typeof value === 'object' && !Array.isArray(value)
    ? (value as Record<string, unknown>)
    : {}
const present = (value: unknown): boolean =>
  typeof value === 'string' ? !!value.trim() : typeof value === 'number' && Number.isFinite(value)

/** Labels only, never copies values or identifies image contents. Missing is not measured. */
export function caseReferences(context: unknown, imageCount = 0): CaseReference[] {
  const root = obj(context)
  const out: CaseReference[] = []
  for (let i = 0; i < Math.min(4, Math.max(0, Math.floor(imageCount))); i++)
    out.push({ id: `image:${i + 1}`, label: `تصویر ارسالی ${i + 1}؛ محتوای آن نیازمند بررسی است` })
  const sample = obj(root.user_entered_laboratory ?? root.sample)
  const values = obj(sample.values)
  for (const [key, label] of Object.entries(labels.laboratory))
    if (typeof values[key] === 'number' && Number.isFinite(values[key]))
      out.push({ id: `lab:${key}`, label: `نتیجه واردشده ${label}` })
  for (const [key, label] of [
    ['kind', 'نوع نمونه'],
    ['method', 'روش سنجش'],
    ['sample_date', 'تاریخ نمونه'],
    ['depth', 'عمق نمونه'],
  ])
    if (present(sample[key]) && sample[key] !== 'unknown')
      out.push({ id: `sample:${key}`, label: `${label} گزارش‌شده` })
  const farmer = obj(root.reported_by_farmer)
  for (const [key, label] of Object.entries(labels.farmer))
    if (
      key === 'symptoms'
        ? Array.isArray(farmer[key]) && farmer[key].some((v) => typeof v === 'string' && v.trim())
        : present(farmer[key])
    )
      out.push({ id: `farmer:${key}`, label })
  if (present(root.notes ?? sample.notes))
    out.push({ id: 'farmer:notes', label: 'یادداشت یا پرسش ثبت‌شده؛ تأیید مستقل نشده' })
  const iran = obj(root.iran_orchard_context)
  const orchard = obj(iran.reported_orchard ?? obj(root.orchard).reported_orchard ?? root.orchard)
  for (const [key, label] of Object.entries(labels.orchard))
    if (present(orchard[key])) out.push({ id: `orchard:${key}`, label })
  return out
}

/** Resolve display labels locally; never trust labels imported in a saved report. */
export function caseReferenceLabel(id: string): string | null {
  const [kind, key, ...rest] = id.split(':')
  if (rest.length) return null
  if (kind === 'image' && /^[1-4]$/.test(key ?? ''))
    return `تصویر ارسالی ${key}؛ محتوای آن نیازمند بررسی است`
  if (kind === 'lab' && Object.hasOwn(labels.laboratory, key))
    return `نتیجه واردشده ${labels.laboratory[key as keyof typeof labels.laboratory]}`
  if (kind === 'farmer' && key === 'notes') return 'یادداشت یا پرسش ثبت‌شده؛ تأیید مستقل نشده'
  if (kind === 'farmer' && Object.hasOwn(labels.farmer, key))
    return labels.farmer[key as keyof typeof labels.farmer]
  if (kind === 'orchard' && Object.hasOwn(labels.orchard, key))
    return labels.orchard[key as keyof typeof labels.orchard]
  const sampling: Record<string, string> = {
    kind: 'نوع نمونه',
    method: 'روش سنجش',
    sample_date: 'تاریخ نمونه',
    depth: 'عمق نمونه',
  }
  if (kind === 'sample' && Object.hasOwn(sampling, key)) return `${sampling[key]} گزارش‌شده`
  return null
}
