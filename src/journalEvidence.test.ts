import { describe, expect, it } from 'vitest'
import { RESEARCH, isDecisionEvidence, searchResearch } from './research'
import {
  selectEvidence,
  evidencePrompt,
  buildScientificBasis,
  scientificBasisText,
} from './evidence'
import knowledge from './data/knowledge.json'
import type { Article } from './types'
import reasoning from '../tests/fixtures/decision-reasoning.json'

describe('auditable journal evidence, not a larger unqualified link list', () => {
  it('ships sixteen original journal studies with methods, explicit unknowns and traceable DOI', () => {
    const audited = RESEARCH.records.filter((r) => r.study)
    expect(audited).toHaveLength(16)
    expect(new Set(audited.map((r) => r.doi.toLowerCase())).size).toBe(16)
    expect(new Set(RESEARCH.journal_audit.record_ids)).toEqual(new Set(audited.map((r) => r.id)))
    for (const r of audited) {
      expect(isDecisionEvidence(r)).toBe(true)
      expect(r.expert_reviewed).toBe(false)
      if (r.checked_at) expect(r.checked_at).toBe(RESEARCH.journal_audit.checked_at)
      else expect(r.study!.review_scope).toContain('تاریخ دقیق')
      expect(r.study!.publication_type).toBe('journal-article')
      for (const key of [
        'journal',
        'design',
        'population',
        'duration',
        'comparator',
        'review_scope',
      ] as const)
        expect(r.study![key].length).toBeGreaterThan(10)
      expect(r.study!.outcomes.length).toBeGreaterThan(0)
      expect(r.study!.required_context.length).toBeGreaterThan(1)
      expect(r.study!.not_established.length).toBeGreaterThan(1)
    }
    expect(
      RESEARCH.records.find((r) => r.id === 'nutrient-uptake-bearing-1996')!.study!.population
    ).toContain('مشخص نشده')
  })
  it('keeps news/projects/prototypes/summary-only and unidentifiable articles out of prompts and citations', () => {
    const excluded = RESEARCH.records.filter((r) => !isDecisionEvidence(r))
    expect(excluded.length).toBeGreaterThan(5)
    for (const kind of ['news', 'project', 'prototype']) {
      expect(excluded.some((r) => r.kind === kind)).toBe(true)
    }
    expect(evidencePrompt(excluded).records).toEqual([])
    const source = excluded[0]
    const basis = buildScientificBasis(
      {
        ...reasoning,
        research_claims: [
          {
            statement: 'نباید پذیرفته شود',
            source_ids: [source.id],
            application_limit: 'باغ دیگر',
          },
        ],
      },
      excluded
    )
    expect(basis.sources).toEqual([])
    expect(basis.supplied_source_ids).toEqual([])
    // They remain visible as background in the research library, not silently erased.
    expect(searchResearch('')).toHaveLength(43)
  })
  it('provides study context to actual reasoning packets and text export', () => {
    const pack = selectEvidence({ notes: 'پتاسیم آزمایش برگ' })
    const study = pack.find((r) => r.id === 'potassium-mature-field-2001')!
    expect(evidencePrompt(pack).records.find((r) => r.id === study.id)!.study).toEqual(study.study)
    const basis = buildScientificBasis(
      {
        ...reasoning,
        research_claims: [
          {
            statement: 'پاسخ پتاسیم تابع شرایط آزمایش بود.',
            source_ids: [study.id],
            application_limit: 'این باغ در آن آزمایش نبوده است.',
          },
        ],
      },
      pack
    )
    expect(scientificBasisText(basis)).toContain(study.study!.journal)
    expect(scientificBasisText(basis)).toContain(study.study!.not_established[0])
    expect(basis.locally_validated).toBe(false)
  })
  it('never treats a soil-extraction methods study as evidence about a water sample', () => {
    const water = selectEvidence({
      user_entered_laboratory: { kind: 'water', method: 'water', values: { ec: 3 } },
    })
    expect(water.some((r) => r.id === 'soil-ec-method-texture-2022')).toBe(false)
    expect(
      selectEvidence({
        user_entered_laboratory: { kind: 'soil', method: '1:5', values: { ec: 3 } },
      }).some((r) => r.id === 'soil-ec-method-texture-2022')
    ).toBe(true)
    // The preposition «بر» is not evidence about the nutrient boron.
    expect(
      selectEvidence({ notes: 'بر درخت علامت نامفهوم است' }).some(
        (r) => r.id === 'boron-rootstock-trials-2022'
      )
    ).toBe(false)
  })
  it('links individual new guide sections to actual eligible sources without claiming all guides are reviewed', () => {
    const linked = (knowledge.articles as Article[]).filter(
      (a) => 'research_ids' in a && a.research_ids?.length
    )
    expect(linked).toHaveLength(12)
    expect(knowledge.reviewed).toBe(false)
    for (const a of linked) {
      for (const id of a.research_ids!)
        expect(RESEARCH.records.some((r) => r.id === id && isDecisionEvidence(r))).toBe(true)
      const sections = a.sections.filter((s) => s.research_ids?.length)
      expect(sections.length).toBeGreaterThan(0)
      for (const s of sections) {
        const ids = s.research_ids!
        expect(ids.every((id) => a.research_ids!.includes(id))).toBe(true)
      }
    }
    expect(searchResearch('10.1016/j.pedsph.2022.06.023').map((r) => r.id)).toEqual([
      'soil-ec-method-texture-2022',
    ])
    expect(searchResearch('Pedosphere').map((r) => r.id)).toContain('soil-ec-method-texture-2022')
  })
})
