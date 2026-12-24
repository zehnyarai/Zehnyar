import { useState } from 'react'
import { ArrowLeft, CalendarDays, Camera, FileText, Sprout } from 'lucide-react'
import type { AppContext } from '../types'
import { today, fa, persianDate } from '../api'
import { analysisReadiness, dailyDesk, reportProgress } from '../trust'

export default function GrowerDesk({ ctx }: { ctx: AppContext }) {
  const [selection, setSelection] = useState('all')
  const day = today()
  const desk = dailyDesk(ctx.data, day, selection)
  const readiness = analysisReadiness(ctx.data.services)
  const visibleTasks = [...desk.due, ...desk.upcoming].slice(0, 3)
  return (
    <section className="grower-desk" aria-labelledby="grower-desk-heading">
      <header className="desk-heading">
        <div>
          <span className="desk-eyebrow">
            <Sprout size={17} /> از مشاهده تا پیگیری
          </span>
          <h2 id="grower-desk-heading">میز کار باغ شما</h2>
          <p>{persianDate(day)} · فقط بر پایه سوابق ثبت‌شده شما</p>
        </div>
        {!!desk.orchards.length && (
          <label>
            انتخاب باغ برای میز کار
            <select value={desk.chosen?.id ?? 'all'} onChange={(e) => setSelection(e.target.value)}>
              <option value="all">همه باغ‌های من</option>
              {desk.orchards.map((o) => (
                <option key={o.id} value={o.id}>
                  {o.name}
                </option>
              ))}
            </select>
          </label>
        )}
      </header>
      <div className="desk-readiness" role="note">
        <span className={`desk-state ${readiness.id}`} />
        <div>
          <strong>{readiness.label}</strong>
          <span>{readiness.detail}</span>
        </div>
      </div>
      {!desk.orchards.length && (
        <div className="desk-onboarding">
          <div>
            <strong>اولین بازدید را ساده ثبت کنید</strong>
            <p>مشخصات باغ، یک عکس روشن و سپس پیگیری؛ ساخت باغ برای ثبت عکس اجباری نیست.</p>
          </div>
          <button className="button secondary" onClick={() => ctx.openOrchard()}>
            ثبت اولین باغ <ArrowLeft size={17} />
          </button>
        </div>
      )}
      <div className="desk-grid">
        <article className="desk-panel">
          <div className="desk-panel-title">
            <CalendarDays size={21} />
            <h3>کارهای ثبت‌شده</h3>
            <span>{fa(desk.due.length)} موعدرسیده</span>
          </div>
          {visibleTasks.length ? (
            <ul className="desk-task-list">
              {visibleTasks.map((t) => (
                <li key={t.id}>
                  <button onClick={() => ctx.navigate('calendar')}>
                    <span>
                      <strong>{t.title}</strong>
                      <small>{t.orchard_name || 'بدون باغ مشخص'}</small>
                    </span>
                    <span className={t.due_date < day ? 'desk-overdue' : ''}>
                      {t.due_date === day
                        ? 'امروز'
                        : t.due_date < day
                          ? `گذشته از موعد · ${persianDate(t.due_date)}`
                          : persianDate(t.due_date)}
                    </span>
                  </button>
                </li>
              ))}
            </ul>
          ) : (
            <p className="desk-empty">
              یادآور انجام‌نشده‌ای ثبت نکرده‌اید. خالی بودن این فهرست به معنی سالم‌بودن باغ نیست.
            </p>
          )}
          <button className="text-button" onClick={() => ctx.openTask()}>
            ثبت یادآور بازدید <ArrowLeft size={16} />
          </button>
        </article>
        <article className="desk-panel">
          <div className="desk-panel-title">
            <FileText size={21} />
            <h3>ادامه آخرین مشاهده</h3>
            <span>{fa(desk.reports.length)} پرونده</span>
          </div>
          {desk.latest ? (
            <button className="desk-last-report" onClick={() => ctx.openReport(desk.latest!)}>
              <strong>{desk.latest.data.title}</strong>
              <span>
                {desk.latest.orchard_name || 'بدون باغ مشخص'} ·{' '}
                {persianDate(desk.latest.created_at)}
              </span>
              <small>{reportProgress(desk.latest)}</small>
              <span className="desk-open">
                باز کردن همین پرونده <ArrowLeft size={16} />
              </span>
            </button>
          ) : (
            <div className="desk-empty">
              <Camera size={29} />
              <p>
                هنوز مشاهده‌ای برای این انتخاب ثبت نشده است؛ با عکس نزدیک و نمای کل درخت شروع کنید.
              </p>
            </div>
          )}
          <button
            className="text-button"
            onClick={() => ctx.startAnalysis(undefined, desk.chosen?.id)}
          >
            ثبت مشاهده تازه <ArrowLeft size={16} />
          </button>
        </article>
      </div>
      <footer>
        <span>منبع، محدودیت و اطلاعات شما باید روشن بمانند.</span>
        <button className="text-button" onClick={() => ctx.navigate('trust')}>
          پیش از اعتماد به نتیجه بخوانید <ArrowLeft size={16} />
        </button>
      </footer>
    </section>
  )
}
