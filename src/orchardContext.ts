import management from './data/iran-management.json'
import type { Orchard } from './types'
import type { FieldPayloads, FieldRecord } from './fieldwork'

export const IRAN_MANAGEMENT = management
export const ORCHARD_PROFILE_LABELS = management.profile_labels
export type ProfileKey = keyof typeof ORCHARD_PROFILE_LABELS
export const PROFILE_KEYS = Object.keys(ORCHARD_PROFILE_LABELS) as ProfileKey[]
export const ORCHARD_STAGES = management.stages.map((s) => s.stage)
export function validateOrchardProfile(body: Record<string, unknown>) {
  const profile: Record<string, string> = {}
  for (const key of PROFILE_KEYS) {
    const value = body[key] ?? ''
    const max = key.endsWith('_notes') ? 1000 : 160
    if (typeof value !== 'string' || value.length > max)
      throw new Error(`${ORCHARD_PROFILE_LABELS[key]} معتبر نیست.`)
    profile[key] = value.trim()
  }
  if (profile.phenology && !ORCHARD_STAGES.includes(profile.phenology))
    throw new Error('مرحله رشد معتبر نیست.')
  if (
    profile.phenology_date &&
    (!/^\d{4}-\d{2}-\d{2}$/.test(profile.phenology_date) ||
      Number.isNaN(Date.parse(profile.phenology_date)) ||
      new Date(profile.phenology_date).toISOString().slice(0, 10) !== profile.phenology_date)
  )
    throw new Error('تاریخ مشاهده مرحله معتبر نیست.')
  return profile
}

type Fields = Partial<Record<keyof FieldPayloads, FieldRecord<keyof FieldPayloads>[]>>
/** Only records on the selected orchard; never mix published/neighbour experiences as evidence. */
export function orchardContext(orchard?: Orchard | null, fields: Fields = {}, stage = '') {
  const selected = stage || (orchard?.phenology_date ? orchard.phenology : '')
  const stageGuide = management.stages.find((s) => s.stage === selected) ?? null
  const profile = orchard
    ? Object.fromEntries(
        ['province', 'city', 'cultivar', 'age', 'irrigation', ...PROFILE_KEYS].map((k) => [
          k,
          orchard[k as keyof Orchard] ?? '',
        ])
      )
    : null
  return {
    version: management.version,
    policy: management.policy,
    scope: management.scope,
    reported_orchard: profile,
    stage_guide: stageGuide,
    stage_source: stage
      ? 'reported_for_this_analysis'
      : stageGuide
        ? 'dated_orchard_profile_not_verified_current'
        : 'unknown',
    missing_profile: management.required_profile.filter((k) => !profile?.[k]),
    unverified_lab_reports: orchard
      ? (fields.labs ?? [])
          .filter(
            (r): r is FieldRecord<'labs'> => 'values' in r.data && r.data.orchard_id === orchard.id
          )
          .slice(0, 3)
          .map((r) => ({
            recorded_at: r.created_at,
            ...r.data,
            orchard_id: undefined,
            units_basis:
              'EC dS/m; pH and SAR dimensionless; organic matter percent; water ions mg/L; soil nutrients mg/kg; extraction method required',
          }))
      : [],
    unverified_farmer_observations: orchard
      ? (fields.experiences ?? [])
          .filter(
            (r): r is FieldRecord<'experiences'> =>
              'use_in_analysis' in r.data &&
              r.data.orchard_id === orchard.id &&
              r.data.use_in_analysis === true
          )
          .slice(0, 3)
          .map((r) => ({
            recorded_at: r.created_at,
            title: r.data.title,
            season: r.data.season,
            body: r.data.body,
            status: 'unverified_observation_not_causal_evidence',
          }))
      : [],
    unverified_regional_climate: orchard?.province
      ? (fields.climate ?? [])
          .filter(
            (r): r is FieldRecord<'climate'> =>
              'minimum' in r.data && r.data.province === orchard.province
          )
          .slice(0, 3)
          .map((r) => ({
            ...r.data,
            recorded_at: r.created_at,
            scope: 'same_province_not_orchard_measurement_or_forecast',
            units: 'temperature Celsius; humidity percent; wind km/h',
          }))
      : [],
    weather_status: 'no_live_weather; climate_notes_are_user_reports_not_forecasts',
  }
}

/** Bounded, read-only context from the saved analysis. Never rebuild it from today's orchard. */
export function orchardContextText(value: unknown): string {
  if (!value || typeof value !== 'object') return ''
  const pack = value as Record<string, unknown>
  if (pack.version !== IRAN_MANAGEMENT.version) return ''
  const profile =
    pack.reported_orchard && typeof pack.reported_orchard === 'object'
      ? (pack.reported_orchard as Record<string, unknown>)
      : {}
  const labels: Record<string, string> = {
    province: 'استان',
    city: 'شهر',
    cultivar: 'رقم',
    age: 'سن درخت',
    irrigation: 'آبیاری',
    ...ORCHARD_PROFILE_LABELS,
  }
  const rows = Object.entries(labels).map(
    ([key, label]) =>
      `${label}: ${typeof profile[key] === 'string' || typeof profile[key] === 'number' ? String(profile[key]).slice(0, 1000) || 'نامشخص' : 'نامشخص'}`
  )
  const guide =
    pack.stage_guide && typeof pack.stage_guide === 'object'
      ? (pack.stage_guide as Record<string, unknown>)
      : {}
  const labCount = Array.isArray(pack.unverified_lab_reports)
    ? Math.min(3, pack.unverified_lab_reports.length)
    : 0
  const experienceCount = Array.isArray(pack.unverified_farmer_observations)
    ? Math.min(3, pack.unverified_farmer_observations.length)
    : 0
  const recordLines = (key: string, prefix: string, fields: string[]) =>
    (Array.isArray(pack[key]) ? pack[key].slice(0, 3) : [])
      .filter((r: unknown) => r && typeof r === 'object')
      .map(
        (r: Record<string, unknown>) =>
          `${prefix}: ${fields.map((k) => (typeof r[k] === 'string' ? r[k].slice(0, 300) : 'نامشخص')).join(' | ')}`
      )
  return [
    'زمینه باغ در زمان تحلیل؛ گزارش باغدار، نه مشاهده تأییدشده',
    ...rows,
    `مرحله راهنما: ${typeof guide.stage === 'string' ? guide.stage.slice(0, 160) : 'نامشخص'}`,
    pack.stage_source === 'reported_for_this_analysis'
      ? 'مرحله برای همین بررسی گزارش شده است.'
      : 'مرحله از پرونده تاریخ‌دار قبلی است یا نامشخص؛ مرحله امروز تأیید نشده است.',
    `آزمایش‌های قبلی مرتبط: ${labCount}؛ تجربه‌های با اجازه: ${experienceCount} (تأییدنشده، نه اثبات علت یا اثر درمان).`,
    `رکورد اقلیم دستی هم‌استان: ${Array.isArray(pack.unverified_regional_climate) ? Math.min(3, pack.unverified_regional_climate.length) : 0}؛ نه اندازه‌گیری همین باغ یا پیش‌بینی هوا.`,
    ...recordLines('unverified_lab_reports', 'آزمایش قبلی؛ نوع/تاریخ نمونه/روش', [
      'kind',
      'sample_date',
      'method',
    ]),
    ...recordLines('unverified_farmer_observations', 'تجربه با اجازه؛ عنوان/فصل/زمان ثبت', [
      'title',
      'season',
      'recorded_at',
    ]),
    ...recordLines('unverified_regional_climate', 'اقلیم دستی استانی؛ تاریخ مشاهده/منبع', [
      'observed_date',
      'source',
    ]),
    'هواشناسی زنده، نسخه دوز و تقویم سراسری در این زمینه وجود ندارد. تغییر مشخصات باغ، گزارش قبلی را بازتحلیل نمی‌کند.',
  ].join('\n')
}
