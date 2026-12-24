// @vitest-environment jsdom
import { cleanup, render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { afterEach, expect, it } from 'vitest'
import IranAssessment from './IranAssessment'
import ResearchHub from './ResearchHub'
import type { AppContext } from '../types'

afterEach(cleanup)
it('starts as one collapsed entry and shows only one topic, with methods behind source details', async () => {
  const user = userEvent.setup()
  const { container } = render(<IranAssessment context={{ symptoms: ['sticky'] }} />)
  const panel = container.querySelector('details')!
  expect(panel.open).toBe(false)
  await user.click(screen.getByText('پژوهش ایران؛ برای ارزیابی چه چیزی ثبت کنم؟'))
  expect(panel.open).toBe(true)
  expect(screen.getAllByRole('heading', { level: 3 }).map((h) => h.textContent)).toEqual([
    'پسیل و ارزیابی اقدام',
  ])
  expect(container.querySelector('.iran-assessment-sources')!.hasAttribute('open')).toBe(false)
  await user.click(screen.getByText('منبع و شرایط مطالعه'))
  expect(container.textContent).toContain('10.22092/jaep.2015.100700')
  expect(container.textContent).toContain('تضمین کاهش خسارت اقتصادی')
  await user.selectOptions(screen.getByRole('combobox', { name: 'موضوع برای مرور' }), 'harvest')
  expect(container.textContent).toContain('نبود آفلاتوکسین را تأیید نمی‌کند')
  expect(screen.getAllByRole('heading', { level: 3 }).map((h) => h.textContent)).toEqual([
    'برداشت، فرآوری و ایمنی',
  ])
})
it('changes soil to water without retaining a nutrition reading or requiring another form', async () => {
  const user = userEvent.setup()
  const { container, rerender } = render(<IranAssessment context={{ labKind: 'soil' }} />)
  await user.click(screen.getByText('پژوهش ایران؛ برای ارزیابی چه چیزی ثبت کنم؟'))
  await user.selectOptions(screen.getByRole('combobox', { name: 'موضوع برای مرور' }), 'nutrition')
  expect(container.textContent).toContain('مطالعات قزوین و قم')
  rerender(<IranAssessment context={{ labKind: 'water' }} />)
  expect(container.querySelector('details')!.open).toBe(false)
  await user.click(screen.getByText('پژوهش ایران؛ برای ارزیابی چه چیزی ثبت کنم؟'))
  expect(screen.queryByRole('combobox')).toBeNull()
  expect(screen.getByRole('heading', { level: 3 }).textContent).toBe('آب، خاک و افت عملکرد')
  expect(container.querySelectorAll('input')).toHaveLength(0)
})
it('finds the six selected Iranian studies only on request in the existing research library', async () => {
  const user = userEvent.setup()
  const { container } = render(<ResearchHub ctx={{ notify: () => {} } as unknown as AppContext} />)
  expect(container.querySelectorAll('.research-card')).toHaveLength(43)
  await user.click(screen.getByRole('checkbox', { name: 'فقط مطالعات منتخب باغ‌های ایران' }))
  expect(container.querySelectorAll('.research-card')).toHaveLength(6)
  expect(container.textContent).toContain('رفسنجان؛ آب، خاک و مدیریت در ۱۹۹ باغ بارده')
})
