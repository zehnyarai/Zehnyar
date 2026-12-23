// @vitest-environment jsdom
import { cleanup, render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { afterEach, expect, it, vi } from 'vitest'
import ResearchConnectionInfo from './ResearchConnectionInfo'
import { RESEARCH, isDecisionEvidence } from '../research'
import { fa } from '../api'
afterEach(cleanup)
it('uses actual catalog counts without faking a live research connection or scientific approval', async () => {
  const navigate = vi.fn()
  const { container } = render(<ResearchConnectionInfo ctx={{ navigate }} />)
  await userEvent.click(screen.getByText('هوش مصنوعی و منابع علمی چگونه به تحلیل وصل‌اند؟'))
  expect(container.textContent).toContain(`${fa(RESEARCH.records.length)} رکورد پژوهشی`)
  expect(container.textContent).toContain(
    `${fa(RESEARCH.records.filter(isDecisionEvidence).length)} رکورد`
  )
  expect(container.textContent).toContain('جستجوی زنده یا اشتراک همه پایگاه‌های علمی فعال نیست')
  expect(container.textContent).toContain('اعتبار زراعی محلی هنوز تأیید نشده')
  await userEvent.click(screen.getByRole('button', { name: 'مشاهده راهنماها و شناسنامه منابع' }))
  expect(navigate).toHaveBeenCalledWith('knowledge')
})
