import { expect, test } from '@playwright/test'
const entry = 'پژوهش ایران؛ برای ارزیابی چه چیزی ثبت کنم؟'

test('Iran evidence stays collapsed, is relevant to lab type and works offline without new mandatory fields', async ({
  page,
}) => {
  await page.setViewportSize({ width: 390, height: 844 })
  await page.goto('./#/laboratory')
  const panel = page.locator('.iran-assessment')
  await expect(panel).toHaveCount(1)
  await expect(panel).not.toHaveAttribute('open', '')
  await expect(page.locator('.lab-grid input')).toHaveCount(12)
  await panel.getByText(entry, { exact: true }).click()
  await panel.getByRole('combobox', { name: 'موضوع برای مرور' }).selectOption('nutrition')
  await expect(
    panel.getByRole('heading', { name: 'تغذیه و آزمایش برگ', exact: true })
  ).toBeVisible()
  await page.getByRole('tab', { name: 'آزمایش آب', exact: true }).click()
  await expect(panel).not.toHaveAttribute('open', '')
  await panel.getByText(entry, { exact: true }).click()
  await expect(
    panel.getByRole('heading', { name: 'آب، خاک و افت عملکرد', exact: true })
  ).toBeVisible()
  await expect(panel.getByRole('combobox')).toHaveCount(0)
  await panel.getByText('منبع و شرایط مطالعه', { exact: true }).click()
  await expect(panel).toContainText('10.1080/00103624.2012.644006')
  await expect(panel).toContainText('10.1016/j.agwat.2018.12.005')
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true)
  await page.context().setOffline(true)
  await page.reload()
  await page.locator('.iran-assessment').getByText(entry, { exact: true }).click()
  await expect(page.locator('.iran-assessment')).toContainText('نه ارزیابی انجام‌شده باغ شما')
})

test('photo flow orders educational reading from chosen symptoms and fruit, never fakes analysis', async ({
  page,
}) => {
  await page.goto('./#/analysis')
  const care = page.locator('.orchard-care')
  await expect(care).not.toHaveAttribute('open', '')
  await page.getByLabel('چسبندگی، عسلک یا حشره روی برگ', { exact: true }).check()
  await care
    .getByText('راهنمای مراقبت باغ در شرایط ایران — بر اساس مرحله رشد', { exact: true })
    .click()
  const panel = care.locator('.iran-assessment')
  await panel.getByText(entry, { exact: true }).click()
  await expect(panel.getByRole('combobox', { name: 'موضوع برای مرور' })).toHaveValue('psylla')
  await panel.getByText('منبع و شرایط مطالعه', { exact: true }).click()
  await expect(panel).toContainText('10.22092/jaep.2015.100700')
  await expect(panel).toContainText('هیچ درصد محلول')
  await page.getByLabel('چسبندگی، عسلک یا حشره روی برگ', { exact: true }).uncheck()
  await page.getByRole('combobox', { name: 'بخش درخت', exact: true }).selectOption('میوه')
  await panel.getByText(entry, { exact: true }).click()
  await expect(panel.getByRole('combobox', { name: 'موضوع برای مرور' })).toHaveValue('harvest')
  await expect(panel).toContainText('عکس، نبود آفلاتوکسین را تأیید نمی‌کند')
  await expect(page.locator('.hypothesis')).toHaveCount(0)
})

test('selected Iranian studies remain discoverable by DOI without adding home cards', async ({
  page,
}) => {
  await page.goto('./')
  await expect(page.locator('.reference-features > button')).toHaveCount(4)
  await expect(page.locator('.iran-assessment')).toHaveCount(0)
  await page.goto('./#/knowledge')
  await page.getByRole('button', { name: 'پژوهش و نوآوری', exact: true }).click()
  await page.getByRole('checkbox', { name: 'فقط مطالعات منتخب باغ‌های ایران' }).check()
  await expect(page.locator('.research-card')).toHaveCount(6)
  await page.getByLabel('جستجوی پژوهش پسته').fill('10.1155/2022/7831016')
  await expect(page.locator('.research-card')).toHaveCount(1)
  await page
    .locator('.research-card')
    .getByText('شناسنامهٔ آزمایش و حدود کاربرد', { exact: true })
    .click()
  await expect(page.locator('.study-details')).toContainText('HPLC')
})
