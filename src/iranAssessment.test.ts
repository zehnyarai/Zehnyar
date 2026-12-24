import { describe, expect, it } from 'vitest'
import { assessmentTopics, IRAN_ASSESSMENT, IRAN_STUDY_IDS } from './iranAssessment'
import { RESEARCH, isDecisionEvidence } from './research'
import { evidencePrompt, selectEvidence } from './evidence'

const newIds = [
  'iran-rafsanjan-mature-orchards-2019',
  'iran-rafsanjan-groundwater-2012',
  'iran-kaolin-psylla-field-2015',
  'iran-ohadi-hulling-2022',
]
describe('selective Iranian orchard assessment, not nationwide prescriptions', () => {
  it('resolves every checklist to real study metadata without fabricated approval or treatment rates', () => {
    expect(IRAN_ASSESSMENT.topics).toHaveLength(4)
    expect(IRAN_STUDY_IDS.size).toBe(6)
    for (const topic of IRAN_ASSESSMENT.topics) {
      expect(topic.checks).toHaveLength(3)
      expect(topic.limit.length).toBeGreaterThan(60)
      expect(
        topic.source_ids.every((id) =>
          RESEARCH.records.some((r) => r.id === id && r.study && isDecisionEvidence(r))
        )
      ).toBe(true)
      expect(JSON.stringify(topic)).not.toMatch(/\d+\s*(?:%|درصد|لیتر|کیلوگرم|روز)/)
    }
    for (const id of newIds) {
      const source = RESEARCH.records.find((r) => r.id === id)!
      expect(source.checked_at).toBe('')
      expect(source.study!.review_scope).toContain('تاریخ دقیق')
      expect(source.expert_reviewed).toBe(false)
      expect(source.study!.review_scope).toMatch(/نه|نشد|نشده|ناقص|فقط/)
      expect(evidencePrompt([source]).records[0].id).toBe(id)
    }
    expect(RESEARCH.records.find((r) => r.id === newIds[0])!.kind).toBe('observational')
    expect(RESEARCH.records.find((r) => r.id === newIds[1])!.kind).toBe('observational')
  })
  it('orders reading from explicit selections, never province, clock, image or missing measurements', () => {
    expect(assessmentTopics({ labKind: 'water' }).map((t) => t.id)).toEqual(['water'])
    expect(assessmentTopics({ labKind: 'soil' }).map((t) => t.id)).toEqual(['water', 'nutrition'])
    expect(assessmentTopics({ symptoms: ['sticky'] })[0].id).toBe('psylla')
    expect(assessmentTopics({ symptoms: ['yellowing'] })[0].id).toBe('nutrition')
    expect(assessmentTopics({ part: 'میوه' })[0].id).toBe('harvest')
    expect(assessmentTopics({ stage: 'پس از برداشت' })[0].id).toBe('harvest')
    expect(assessmentTopics({})).toHaveLength(4)
    expect(assessmentTopics({ symptoms: ['made-up'], stage: 'unknown' })[0].id).toBe('water')
  })
  it.each([
    ['کائولین', 'iran-kaolin-psylla-field-2015'],
    ['چاه آب زیرزمینی', 'iran-rafsanjan-groundwater-2012'],
    ['افت عملکرد باغ بارده رفسنجان', 'iran-rafsanjan-mature-orchards-2019'],
    ['برداشت اوحدی پوست‌گیری', 'iran-ohadi-hulling-2022'],
  ])('makes %s available to the existing bounded scientific reasoning path', (notes, id) => {
    const pack = selectEvidence({ notes })
    expect(pack.some((r) => r.id === id)).toBe(true)
    expect(pack.length).toBeLessThanOrEqual(6)
    const supplied = evidencePrompt(pack).records.find((r) => r.id === id)!
    expect(supplied.limitations).toBeTruthy()
    expect(supplied.study).toBeTruthy()
  })
})
