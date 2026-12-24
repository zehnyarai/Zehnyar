import { expect, test } from '@playwright/test'

test('empty grower desk and transparency explain real capability without invented social proof', async ({
  page,
}) => {
  const errors: string[] = []
  page.on('pageerror', (e) => errors.push(e.message))
  await page.goto('./')
  const desk = page.getByRole('region', { name: 'میز کار باغ شما' })
  await expect(desk.getByText('تحلیل آنلاین راه‌اندازی نشده', { exact: true })).toBeVisible()
  await expect(desk.getByText(/خالی بودن این فهرست به معنی سالم‌بودن باغ نیست/)).toBeVisible()
  await expect(desk.getByRole('button', { name: 'ثبت اولین باغ' })).toBeVisible()
  await page.getByRole('button', { name: 'قبل از اولین بررسی', exact: true }).click()
  await expect(page).toHaveURL(/#\/trust$/)
  await expect(page.getByRole('heading', { name: 'شفافیت و حدود پستینو' })).toBeVisible()
  await page.getByText('دقیقاً چه چیزی برای تحلیل فرستاده می‌شود؟', { exact: true }).click()
  await expect(page.locator('details')).toContainText('پس از رضایت شما')
  await expect(page.locator('.trust-page')).toContainText('بدون تأیید علمی محلی')
  await expect(page.locator('.trust-page')).toContainText('تأیید دستی مدیر لازم است')
  await page.reload()
  await expect(page.getByRole('heading', { name: 'شفافیت و حدود پستینو' })).toBeVisible()
  await page.getByRole('button', { name: 'حریم خصوصی', exact: true }).click()
  await expect(page.getByRole('dialog')).toContainText('پس از رضایت شما')
  await expect(page.getByRole('dialog')).not.toContainText('هیچ عکس یا مشخصات باغی از این نسخه')
  expect(errors).toEqual([])
})

test('grower desk resumes a saved photo and keeps a real task and selected orchard', async ({
  page,
}) => {
  await page.goto('./')
  await page.getByRole('button', { name: 'ثبت اولین باغ' }).click()
  const dialog = page.getByRole('dialog')
  await dialog.getByLabel('نام باغ', { exact: true }).fill('باغ آزمون میز کار')
  await dialog.getByLabel('شهر', { exact: true }).fill('رفسنجان')
  await dialog.getByLabel('مساحت (هکتار)').fill('2')
  await dialog.getByLabel('تعداد درخت').fill('200')
  await dialog.getByRole('button', { name: 'ثبت باغ', exact: true }).click()
  const desk = page.getByRole('region', { name: 'میز کار باغ شما' })
  await expect(desk.getByLabel('انتخاب باغ برای میز کار')).toBeVisible()
  await desk.getByLabel('انتخاب باغ برای میز کار').selectOption({ label: 'باغ آزمون میز کار' })
  const selectedOrchard = await desk.getByLabel('انتخاب باغ برای میز کار').inputValue()
  await desk.getByRole('button', { name: 'ثبت یادآور بازدید' }).click()
  await dialog.getByLabel('عنوان یادآور').fill('بازدید آزمون پشت برگ')
  await dialog
    .getByRole('combobox', { name: 'باغ', exact: true })
    .selectOption({ label: 'باغ آزمون میز کار' })
  await dialog.getByRole('button', { name: 'ثبت یادآور', exact: true }).click()
  await expect(desk.getByText('بازدید آزمون پشت برگ', { exact: true })).toBeVisible()
  await desk.getByRole('button', { name: 'ثبت مشاهده تازه' }).click()
  await expect(page.getByRole('combobox', { name: 'باغ', exact: true })).toHaveValue(
    selectedOrchard
  )
  await page.getByLabel('انتخاب تصاویر درخت').setInputFiles('public/images/pistachio-leaves.jpg')
  await page.getByRole('button', { name: 'ذخیره پرونده بدون تحلیل', exact: true }).click()
  await expect(dialog).toContainText('هیچ تحلیل هوشمندی انجام نشده')
  // Reload into the home route to close the modal and verify persistent actual data.
  await page.goto('./#/')
  await page.reload()
  await expect(desk.getByText('عکس ثبت‌شده؛ بدون تحلیل', { exact: true })).toBeVisible()
  await desk.getByRole('button', { name: /باز کردن همین پرونده/ }).click()
  await expect(dialog).toContainText('هیچ تحلیل هوشمندی انجام نشده')
})

test('home and trust reflow at small widths and new controls have touch height', async ({
  page,
}) => {
  for (const width of [320, 390, 820, 1440]) {
    await page.setViewportSize({ width, height: 900 })
    for (const route of ['', 'trust']) {
      await page.goto(`./#/${route}`)
      await expect(
        page.getByRole('heading', {
          name: route ? 'شفافیت و حدود پستینو' : 'میز کار باغ شما',
          exact: true,
        })
      ).toBeVisible()
      expect(
        await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),
        `${route} at ${width}`
      ).toBe(true)
      const heights = await page
        .locator(route ? '.trust-page button' : '.grower-desk button')
        .evaluateAll((nodes) => nodes.map((n) => n.getBoundingClientRect().height))
      expect(heights.every((h) => h >= 44)).toBe(true)
    }
  }
})
