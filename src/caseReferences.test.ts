import { expect, it } from 'vitest'
import cases from '../tests/fixtures/case-references.json'
import fixture from '../tests/fixtures/decision-reasoning.json'
import { caseReferences, caseReferenceLabel } from './caseReferences'
import {
  buildScientificBasis,
  evidencePrompt,
  linkedResearchClaims,
  REASONING_SCHEMA,
  scientificBasisText,
  selectEvidence,
} from './evidence'

for (const item of cases)
  it(`shares actual-input references with server: ${item.name}`, () => {
    const refs = caseReferences(item.context, item.images)
    expect(refs.map((r) => r.id)).toEqual(item.ids)
    expect(refs.every((r) => caseReferenceLabel(r.id) === r.label)).toBe(true)
    expect(new Set(refs.map((r) => r.id)).size).toBe(refs.length)
  })
const payload = { user_entered_laboratory: { kind: 'soil', method: '1:5', values: { ec: 0 } } }
const pack = selectEvidence(payload)
const source = pack.find((r) => r.id === 'soil-ec-method-texture-2022')!
const reasoning = {
  ...fixture,
  research_ids: [source.id],
  research_claims: [
    {
      statement: 'روش استخراج در تفسیر شوری اهمیت دارد.',
      source_ids: [source.id],
      application_limit: 'ضریب تبدیل همگانی برای خاک این باغ تأیید نشده است.',
      case_refs: ['lab:ec', 'sample:method'],
      decision_impact:
        'EC روش رقیق را ECe فرض نمی‌کنم؛ پیش از نتیجه‌گیری درباره شوری، روش آزمایشگاه باید روشن باشد.',
    },
  ],
}
it('makes the scientific claim change a case-specific conclusion, with original input unchanged', () => {
  const before = structuredClone(payload)
  const refs = caseReferences(payload)
  const basis = buildScientificBasis(reasoning, pack, refs)
  expect(basis.case_linkage).toBe('structural-only')
  expect(linkedResearchClaims(basis)[0].references.map((r) => r.id)).toEqual([
    'lab:ec',
    'sample:method',
  ])
  expect(scientificBasisText(basis)).toContain(reasoning.research_claims[0].decision_impact)
  expect(scientificBasisText(basis)).toContain('نتیجه واردشده EC')
  expect(evidencePrompt(pack, refs).case_references).toEqual(refs)
  expect(payload).toEqual(before)
  expect(REASONING_SCHEMA.properties.research_claims.items.required).toContain('case_refs')
  expect(REASONING_SCHEMA.properties.research_claims.items.required).toContain('decision_impact')
})
it.each([
  { case_refs: ['image:1'] },
  { case_refs: ['lab:nitrogen'] },
  { case_refs: [] },
  { decision_impact: '' },
  { decision_impact: ' '.repeat(5) },
  { source_ids: ['not-supplied'] },
])('rejects an ungrounded new literature claim: %j', (change) => {
  expect(() =>
    buildScientificBasis(
      { ...reasoning, research_claims: [{ ...reasoning.research_claims[0], ...change }] },
      pack,
      caseReferences(payload)
    )
  ).toThrow()
})
it('rejects citation lists detached from claims, without forcing a citation for an evidence gap', () => {
  expect(() =>
    buildScientificBasis({ ...reasoning, research_ids: [] }, pack, caseReferences(payload))
  ).toThrow()
  expect(
    linkedResearchClaims(buildScientificBasis(fixture, pack, caseReferences(payload)))
  ).toEqual([])
})
it('keeps legacy reports readable but never labels their claims as newly case-linked', () => {
  const basis = buildScientificBasis(reasoning, pack)
  expect(basis.case_linkage).toBeUndefined()
  expect(linkedResearchClaims(basis)).toEqual([])
})
it('uses canonical display labels and registry metadata, not forged backup labels or links', () => {
  const basis = structuredClone(buildScientificBasis(reasoning, pack, caseReferences(payload)))
  basis.case_references![0].label = 'تأیید علمی جعلی'
  basis.sources[0].source_title = 'عنوان جعلی'
  expect(linkedResearchClaims(basis)[0].references[0].label).toBe('نتیجه واردشده EC')
  expect(linkedResearchClaims(basis)[0].sources[0].source_title).toBe(source.source_title)
  basis.sources[0].url = 'javascript:alert(1)'
  expect(linkedResearchClaims(basis)).toEqual([])
})
