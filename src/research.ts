import data from './data/research.json'
import rules from './data/evidence-rules.json'

export type EvidenceKind =
  | 'review'
  | 'primary'
  | 'field'
  | 'observational'
  | 'controlled'
  | 'prototype'
  | 'project'
  | 'extension'
  | 'news'
export interface StudyDetails {
  journal: string
  publication_type: 'journal-article'
  design: string
  population: string
  duration: string
  comparator: string
  outcomes: string[]
  review_scope: string
  required_context: string[]
  not_established: string[]
}
export interface ResearchRecord {
  study?: StudyDetails
  sample_kinds?: ('soil' | 'water')[]
  id: string
  tags?: string[]
  title: string
  topic: string
  year: number | null
  published_label: string
  kind: EvidenceKind
  region: string
  access: string
  source_title: string
  url: string
  search_id: number | null
  doi: string
  authors: string
  finding: string
  application: string
  limitations: string
  /** Empty when the exact review date cannot be substantiated. */
  checked_at: string
  expert_reviewed: boolean
}
export const RESEARCH = data as {
  journal_audit: { version: string; checked_at: string; record_ids: string[]; scope: string }
  version: string
  as_of: string
  scope: string
  reviewed_by_local_expert: boolean
  records: ResearchRecord[]
}
export const EVIDENCE_LABELS: Record<EvidenceKind, string> = {
  review: 'مرور پژوهش‌ها',
  primary: 'مقاله پژوهشی',
  field: 'آزمون/ارزیابی باغی',
  observational: 'مطالعه مشاهده‌ای',
  controlled: 'آزمایش کنترل‌شده',
  prototype: 'نمونه فناوری / امکان‌سنجی',
  project: 'گزارش پروژه پژوهشی',
  extension: 'راهنمای ترویجی',
  news: 'خبر آزمون سازگاری',
}
export const ACCESS_LABELS: Record<string, string> = {
  'publisher-abstract-and-method-snippets': 'چکیده و قطعات روش/نتیجه ناشر؛ نه متن کامل',
  'open-abstract-and-method-sections': 'چکیده و بخش‌های روش متن آزاد؛ نه مرور کامل جداول',
  'publisher-abstract-methods-and-results': 'چکیده، روش و نتایج اولیه متن ناشر',
  'full-section': 'بخش‌های صفحه/متن در دسترس مرور شد',
  'publisher-abstract': 'چکیده ناشر مرور شد',
  'indexed-abstract': 'چکیده نمایه‌شده؛ نه متن کامل',
  'indexed-summary': 'خلاصه نمایه‌شده؛ دسترسی کامل تأیید نشد',
}
export function searchResearch(query: string, topic = 'all', recent = false) {
  const normal = (s: string) =>
    s.replace(/ي/g, 'ی').replace(/ك/g, 'ک').replace(/‌/g, ' ').toLowerCase().trim()
  const tokens = normal(query).split(/\s+/).filter(Boolean)
  return RESEARCH.records.filter(
    (r) =>
      (topic === 'all' || r.topic === topic) &&
      (!recent || (r.year !== null && r.year >= 2024)) &&
      tokens.every((t) =>
        normal(
          [
            r.title,
            r.topic,
            r.region,
            r.finding,
            r.application,
            r.source_title,
            r.doi,
            r.authors,
            r.study?.journal ?? '',
          ].join(' ')
        ).includes(t)
      )
  )
}

/** Minimum provenance gate, not a peer-review/quality certificate or a diagnosis. */
export function isDecisionEvidence(record: ResearchRecord): boolean {
  const policy = rules.eligibility
  return (
    !policy.excluded_kinds.includes(record.kind) &&
    policy.allowed_access.includes(record.access) &&
    (policy.require_doi_except.includes(record.kind) || /^10\.\d{4,9}\/\S+$/i.test(record.doi))
  )
}
export function studyDetailsText(study?: StudyDetails): string {
  if (!study) return 'شناسنامهٔ ساختاریافتهٔ مطالعه در این مرحله استخراج نشده است.'
  return [
    `نشریه: ${study.journal}`,
    `طرح: ${study.design}`,
    `جمعیت و محل آزمون: ${study.population}`,
    `مدت: ${study.duration}`,
    `مقایسه: ${study.comparator}`,
    `پیامدهای بررسی‌شده: ${study.outcomes.join('؛ ')}`,
    `دامنهٔ مرور: ${study.review_scope}`,
    `اطلاعات لازم برای تطبیق: ${study.required_context.join('؛ ')}`,
    `آنچه اثبات نشده: ${study.not_established.join('؛ ')}`,
  ].join('\n')
}
