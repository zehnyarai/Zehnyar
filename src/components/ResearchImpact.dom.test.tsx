// @vitest-environment jsdom
import { cleanup, render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { afterEach, expect, it } from 'vitest'
import ResearchImpact from './ResearchImpact'
import ScientificBasis from './ScientificBasis'
import { buildScientificBasis, selectEvidence } from '../evidence'
import { caseReferences } from '../caseReferences'
import fixture from '../../tests/fixtures/decision-reasoning.json'

afterEach(cleanup)
it('shows one brief impact near the answer and keeps full methods collapsed', async () => {
  const payload = { user_entered_laboratory: { kind: 'soil', method: '1:5', values: { ec: 2 } } }
  const pack = selectEvidence(payload)
  const id = 'soil-ec-method-texture-2022'
  const claim = {
    statement: 'روش استخراج با تفسیر شوری ارتباط دارد.',
    source_ids: [id],
    case_refs: ['lab:ec', 'sample:method'],
    decision_impact: 'از EC رقیق برای نتیجه‌گیری قطعی درباره شوری استفاده نمی‌کنم.',
    application_limit: 'پسته این باغ در مطالعه بررسی نشده است.',
  }
  const basis = buildScientificBasis(
    { ...fixture, research_ids: [id], research_claims: [claim] },
    pack,
    caseReferences(payload)
  )
  const { container } = render(
    <>
      <ResearchImpact basis={basis} />
      <ScientificBasis basis={basis} />
    </>
  )
  expect(
    screen.getByRole('complementary', { name: 'اثر پژوهش در این پاسخ' }).textContent
  ).toContain(claim.decision_impact)
  expect(container.querySelector('.scientific-basis')!.hasAttribute('open')).toBe(false)
  await userEvent.click(container.querySelector('.scientific-basis summary')!)
  expect(container.querySelector('.claim-case-link')!.textContent).toContain('روش سنجش گزارش‌شده')
  expect(container.textContent).toContain('تطابق معنایی')
  expect(container.querySelectorAll('.research-impact')).toHaveLength(1)
})
it('keeps an evidence gap explicit, without inventing a linked study for old reports', () => {
  const pack = selectEvidence({ notes: 'پسیل' })
  const { container, rerender } = render(
    <ResearchImpact basis={buildScientificBasis(fixture, pack, [])} />
  )
  expect(container.textContent).toContain('ادعای پژوهشیِ متصل')
  rerender(<ResearchImpact basis={buildScientificBasis(fixture, pack)} />)
  expect(container.textContent).toBe('')
})
