// @vitest-environment jsdom
import { cleanup, render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { afterEach, expect, it, vi } from 'vitest'
import StudyDetails from './StudyDetails'
import ResearchHub from './ResearchHub'
import type { AppContext } from '../types'

afterEach(cleanup)
it('keeps laboratory method, population and transfer limits visible without claiming local certification', async () => {
  const { container } = render(<StudyDetails sourceId="soil-ec-method-texture-2022" />)
  await userEvent.click(screen.getByText('شناسنامهٔ آزمایش و حدود کاربرد'))
  expect(container.querySelector('details')!.open).toBe(true)
  expect(container.textContent).toContain('Pedosphere')
  expect(container.textContent).toContain('۱۷۳')
  expect(container.textContent).toContain('درخت یا باغ پسته نیستند')
  expect(container.textContent).toContain('ضریب تبدیل ثابت برای همه خاک‌ها')
  expect(container.textContent).toContain('نه متن کامل')
  expect(container.textContent).toContain('به معنی بازتحلیل گزارش ذخیره‌شده')
})
it('does not manufacture study metadata for an unknown or legacy record', () => {
  const { container, rerender } = render(<StudyDetails sourceId="forged" />)
  expect(container.textContent).toBe('')
  rerender(<StudyDetails sourceId="iran-drip-audit" />)
  expect(container.textContent).toBe('')
})
it('lets an owner find actual journal evidence by DOI and inspect the method offline', async () => {
  const user = userEvent.setup()
  const { container } = render(<ResearchHub ctx={{ notify: vi.fn() } as unknown as AppContext} />)
  await user.click(screen.getByRole('checkbox', { name: 'فقط مقاله‌های دارای شناسنامهٔ مطالعه' }))
  expect(container.querySelectorAll('.research-card')).toHaveLength(16)
  await user.type(
    screen.getByRole('textbox', { name: 'جستجوی پژوهش پسته' }),
    '10.1016/j.pedsph.2022.06.023'
  )
  expect(container.querySelectorAll('.research-card')).toHaveLength(1)
  await user.click(screen.getByText('شناسنامهٔ آزمایش و حدود کاربرد'))
  expect(container.querySelector('.study-details')!.hasAttribute('open')).toBe(true)
  expect(container.textContent).toContain('خاک‌های مصنوعی')
})
