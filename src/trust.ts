import type { Bootstrap, Services, Report } from './types'

/** These are product states, not disease scores or an online connectivity test. */
export function analysisReadiness(services: Services) {
  if (!services.vision_configured)
    return {
      id: 'off',
      label: 'تحلیل آنلاین راه‌اندازی نشده',
      detail: 'عکس را می‌توانید بدون تحلیل ذخیره کنید؛ نتیجه هوشمند ساخته نمی‌شود.',
    }
  if (services.vision_connection_state === 'failed')
    return {
      id: 'review',
      label: 'تحلیل آنلاین نیازمند بررسی اتصال',
      detail: 'آزمون قبلی ناموفق بوده است؛ اتصال فعلی یا دقت تحلیل تأیید نشده است.',
    }
  if (services.vision_connection_state === 'responded')
    return {
      id: 'configured',
      label: 'پاسخ قبلی سرویس ثبت شده',
      detail: 'این وضعیت، تضمین اتصال همین لحظه، کیفیت عکس یا دقت تشخیص نیست.',
    }
  return {
    id: 'configured',
    label: 'تحلیل آنلاین تنظیم شده؛ نیازمند آزمون',
    detail: 'وجود تنظیمات به معنی اتصال موفق یا تأیید علمی نیست. ذخیره عکس بدون تحلیل هم ممکن است.',
  }
}

export function dataPolicy(standalone: boolean) {
  return {
    storage: standalone
      ? 'دفتر باغ، عکس‌ها و سوابق در همین دستگاه ذخیره می‌شوند؛ همگام‌سازی خودکار بین گوشی‌ها وجود ندارد.'
      : 'در نسخه سروری، پرونده‌های باغ و عکس‌ها در حساب شما روی سرور ذخیره می‌شوند؛ این حالت با ذخیره فقط روی دستگاه متفاوت است.',
    transmission:
      'برای تحلیل آنلاین، پس از رضایت شما، تصویر بازتولیدشده بدون EXIF/GPS و زمینه باغ، آزمایش‌های مرتبط، اقلیم دستی هم‌استان و تجربه‌های همان باغ که اجازه استفاده داده‌اید به سرویس تحلیل ارسال می‌شوند. ثبت عکس بدون تحلیل، درخواست تحلیل ایجاد نمی‌کند. متن آزاد ممکن است شامل اطلاعاتی باشد که خودتان نوشته‌اید؛ اطلاعات هویتی ننویسید. شرایط نگهداری داده نزد سرویس خارجی باید پیش از عرضه عمومی نهایی و اعلام شود.',
    backup: standalone
      ? 'فایل پشتیبان را خودتان در محل امن نگه دارید؛ رمزگذاری نشده و ممکن است عکس، یادداشت و سوابق مالی داشته باشد. کلید سرویس و رمز مدیر در آن نیستند. بازگردانی عکس‌ها، متن تحلیل قبلی را برنمی‌گرداند؛ گزارش متنی را هم جدا نگه دارید. حذف برنامه یا داده‌ها می‌تواند اطلاعات و کلیدها را از بین ببرد.'
      : 'گزارش متنی قابل دریافت است؛ خروجی گزارش، پشتیبان کامل حساب نیست. سیاست نگهداری پشتیبان سرور و حذف کامل حساب هنوز برای عرضه عمومی نهایی نشده است.',
    billing:
      'مبلغ، تعداد نوبت و سهمیه را پیش از تحلیل در «اعتبار من» بررسی کنید. دفتر باغ و راهنماها با اعتبار تحلیل یکی نیستند. ثبت رسید، تأیید بانکی خودکار یا پرداخت موفق محسوب نمی‌شود؛ تأیید دستی مدیر لازم است.',
  }
}

export function reportProgress(report: Report) {
  if (report.is_sample) return 'نمونه نمایشی؛ نه بررسی باغ شما'
  if (!report.data.provider || ['local-storage', 'photo-storage'].includes(report.data.provider))
    return 'عکس ثبت‌شده؛ بدون تحلیل'
  return report.data.is_pistachio === true
    ? 'بررسی هوشمند؛ نیازمند تأیید کارشناس'
    : 'شناسایی پسته تأیید نشده'
}

/** Calendar priorities are from saved tasks only, never inferred from weather/month. */
export function dailyDesk(data: Bootstrap, day: string, orchardId = 'all') {
  const orchards = data.orchards.filter((o) => !o.is_sample)
  const chosen = orchards.find((o) => o.id === orchardId)
  const matches = (id: string | null) => !chosen || id === chosen.id
  const reports = data.reports.filter((r) => !r.is_sample && matches(r.orchard_id))
  const openTasks = data.tasks.filter(
    (t) =>
      !t.is_sample &&
      !t.done &&
      matches(t.orchard_id) &&
      /^\d{4}-\d{2}-\d{2}$/.test(t.due_date) &&
      Number.isFinite(Date.parse(t.due_date)) &&
      new Date(t.due_date).toISOString().slice(0, 10) === t.due_date
  )
  const due = openTasks
    .filter((t) => t.due_date <= day)
    .sort((a, b) => a.due_date.localeCompare(b.due_date))
  const upcoming = openTasks
    .filter((t) => t.due_date > day)
    .sort((a, b) => a.due_date.localeCompare(b.due_date))
  const latest =
    reports
      .filter((r) => Number.isFinite(Date.parse(r.created_at)))
      .sort((a, b) => Date.parse(b.created_at) - Date.parse(a.created_at))[0] ?? null
  return {
    orchards,
    chosen,
    reports,
    due,
    upcoming,
    latest,
  }
}
