import { describe, expect, it } from 'vitest'
import { orchardContext, validateOrchardProfile, IRAN_MANAGEMENT } from './orchardContext'
import { selectEvidence } from './evidence'
import { validateField } from './fieldwork'
import type { Orchard } from './types'
import type { FieldRecord } from './fieldwork'
const orchard: Orchard = {
  id: 'one',
  name: 'باغ آزمون',
  province: 'کرمان',
  city: 'رفسنجان',
  cultivar: 'اکبری',
  age: 20,
  trees: 100,
  area: 2,
  irrigation: 'قطره‌ای',
  is_sample: 0,
  phenology: 'رشد مغز',
}
const experience = (id: string, consent: boolean): FieldRecord<'experiences'> => ({
  id,
  created_at: '2026-10-01',
  author: 'not sent',
  visibility: 'private',
  data: {
    title: 'تجربه آزمایشی',
    body: 'مشاهده باغدار بدون اثبات رابطه علت و معلولی',
    province: 'کرمان',
    cultivar: 'اکبری',
    season: '۱۴۰۵',
    category: 'آبیاری',
    orchard_id: id,
    use_in_analysis: consent,
  },
})
describe('Iran orchard context is operational context, not invented local evidence', () => {
  it('never guesses a growth stage from province/month or an undated profile', () => {
    expect(orchardContext(orchard).stage_guide).toBeNull()
    expect(orchardContext().reported_orchard).toBeNull()
    expect(orchardContext().unverified_farmer_observations).toEqual([])
    expect(orchardContext().missing_profile).toContain('soil_texture')
    const dated = orchardContext({ ...orchard, phenology_date: '2026-06-20' })
    expect(dated.stage_source).toBe('dated_orchard_profile_not_verified_current')
    expect(dated.stage_guide?.stage).toBe('رشد مغز')
    expect(orchardContext(orchard, {}, 'گل‌دهی').stage_guide?.stage).toBe('گل‌دهی')
  })
  it('only forwards own selected orchard experiences with affirmative consent, without author', () => {
    const pack = orchardContext(orchard, {
      experiences: [experience('other', true), experience('one', false), experience('one', true)],
    })
    expect(pack.unverified_farmer_observations).toHaveLength(1)
    expect(JSON.stringify(pack.unverified_farmer_observations)).not.toContain('not sent')
    expect(pack.unverified_farmer_observations[0].status).toContain('not_causal')
    expect(
      orchardContext(orchard, { experiences: Array(5).fill(experience('one', true)) })
        .unverified_farmer_observations
    ).toHaveLength(3)
  })
  it('keeps measured lab methods and dates on the right orchard, never supplies a missing value', () => {
    const lab: FieldRecord<'labs'> = {
      id: 'sample',
      created_at: '2026-10-01',
      author: 'private',
      visibility: 'private',
      data: {
        kind: 'soil',
        values: { ec: 0 },
        method: '1:5',
        sample_date: '2026-09-20',
        depth: '۰ تا ۳۰',
        orchard_id: 'one',
        notes: '',
      },
    }
    const pack = orchardContext(orchard, {
      labs: [lab, { ...lab, data: { ...lab.data, orchard_id: 'other' } }],
    })
    expect(pack.unverified_lab_reports).toHaveLength(1)
    expect(pack.unverified_lab_reports[0].values).toEqual({ ec: 0 })
    expect(pack.unverified_lab_reports[0].method).toBe('1:5')
    expect(pack.weather_status).toContain('no_live_weather')
  })
  it('does not retrieve disease/nutrition studies merely because a generic stage guide mentions them', () => {
    expect(
      selectEvidence({ iran_orchard_context: orchardContext(undefined, {}, 'رشد مغز') })
    ).toEqual([])
  })
  it('uses backward compatible optional profile and validates dates, bounds and stages', () => {
    expect(validateOrchardProfile({}).rootstock).toBe('')
    expect(() => validateOrchardProfile({ phenology_date: '2026-02-30' })).toThrow()
    expect(() => validateOrchardProfile({ phenology: 'unknown' })).toThrow()
    expect(() => validateOrchardProfile({ management_notes: 'x'.repeat(1001) })).toThrow()
    expect(IRAN_MANAGEMENT.stages).toHaveLength(8)
    const old = experience('one', true).data
    expect(
      validateField('experiences', { ...old, orchard_id: undefined, use_in_analysis: undefined })
    ).toMatchObject({ orchard_id: null, use_in_analysis: false })
    expect(() => validateField('experiences', { ...old, orchard_id: null })).toThrow()
    expect(() => validateField('experiences', { ...old, use_in_analysis: 'true' })).toThrow()
  })
})

it('only forwards same-province dated manual weather and explicitly denies orchard-level or forecast applicability', () => {
  const climate: FieldRecord<'climate'> = {
    id: 'weather',
    created_at: '2026-10-01',
    visibility: 'private',
    author: 'not sent',
    data: {
      province: 'کرمان',
      observed_date: '2025-05-01',
      minimum: 4,
      maximum: 30,
      humidity: null,
      wind: null,
      stage: 'گل‌دهی',
      source: 'دفتر مشاهده ایستگاه',
    },
  }
  const pack = orchardContext(orchard, {
    climate: [climate, { ...climate, data: { ...climate.data, province: 'یزد' } }],
  })
  expect(pack.unverified_regional_climate).toHaveLength(1)
  expect(pack.unverified_regional_climate[0].observed_date).toBe('2025-05-01')
  expect(pack.unverified_regional_climate[0].scope).toContain('not_orchard_measurement_or_forecast')
  expect(orchardContext(undefined, { climate: [climate] }).unverified_regional_climate).toEqual([])
})
