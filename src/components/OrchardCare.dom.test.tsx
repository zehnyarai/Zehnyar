// @vitest-environment jsdom
import { cleanup, render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { afterEach, it, expect } from 'vitest'
import OrchardCare from './OrchardCare'
import OrchardContextDetails from './OrchardContextDetails'
import { orchardContext, orchardContextText } from '../orchardContext'
import type { Orchard } from '../types'
afterEach(cleanup)
const orchard: Orchard = {
  id: 'o',
  name: 'باغ آزمون',
  province: 'کرمان',
  city: 'رفسنجان',
  cultivar: 'اکبری',
  age: 20,
  area: 2,
  trees: 100,
  irrigation: 'قطره‌ای',
  is_sample: 0,
  soil_texture: 'لوم',
}
it('shows an offline stage guide without inventing a stage and preserves the saved context independently', async () => {
  const user = userEvent.setup()
  const { container } = render(<OrchardCare orchards={[orchard]} />)
  await user.click(screen.getByText('راهنمای مراقبت باغ در شرایط ایران — بر اساس مرحله رشد'))
  expect(container.textContent).toContain('مرحله رشد نامشخص است')
  const selects = screen.getAllByRole('combobox')
  await user.selectOptions(selects[0], 'o')
  await user.selectOptions(selects[1], 'گل‌دهی')
  expect(container.textContent).toContain('اختلال گرده‌افشانی و سرما')
  expect(container.textContent).toContain('هواشناسی زنده')
  const snapshot = orchardContext(orchard, {}, 'گل‌دهی')
  render(<OrchardContextDetails value={snapshot} />)
  expect(orchardContextText(snapshot)).toContain('بافت خاک طبق آزمایش: لوم')
  expect(orchardContextText(snapshot)).toContain('مرحله برای همین بررسی گزارش شده است')
  expect(orchardContextText(null)).toBe('')
  expect(orchardContextText({ version: 'made-up' })).toBe('')
})
