import { describe, expect, it } from 'vitest'
import { analysisReadiness, dailyDesk, dataPolicy, reportProgress } from './trust'
import type { Bootstrap, Orchard, Report, Task } from './types'
const orchard = (id: string, is_sample = 0) => ({ id, name: id, is_sample }) as Orchard
const report = (id: string, created_at: string, extra: Partial<Report> = {}) =>
  ({
    id,
    orchard_id: 'a',
    created_at,
    is_sample: 0,
    data: { provider: 'local-storage', is_pistachio: null, title: id },
    ...extra,
  }) as Report
const task = (id: string, due_date: string, extra: Partial<Task> = {}): Task => ({
  id,
  title: id,
  kind: 'visit',
  orchard_id: 'a',
  orchard_name: 'a',
  is_sample: 0,
  done: 0,
  due_date,
  ...extra,
})
function data(): Bootstrap {
  return {
    orchards: [orchard('a'), orchard('b'), orchard('sample', 1)],
    reports: [
      report('old', '2026-10-01T12:00:00Z'),
      report('new', '2026-10-08T12:00:00Z'),
      report('other', '2026-10-09T12:00:00Z', { orchard_id: 'b' }),
      report('sample', '2026-10-10T12:00:00Z', { is_sample: 1 }),
      report('broken', 'invalid'),
    ],
    tasks: [
      task('next', '2026-10-11'),
      task('today', '2026-10-09'),
      task('late', '2026-10-07'),
      task('done', '2026-10-01', { done: 1 }),
      task('sample', '2026-10-01', { is_sample: 1 }),
      task('other', '2026-10-06', { orchard_id: 'b' }),
      task('broken', 'invalid'),
      task('impossible', '2026-02-31'),
    ],
    services: { vision_configured: false },
  } as Bootstrap
}
describe('task-first desk without invented observations', () => {
  it('sorts real unfinished tasks; excludes sample and invalid entries without mutating input', () => {
    const b = data(),
      before = structuredClone(b)
    const desk = dailyDesk(b, '2026-10-09', 'a')
    expect(desk.due.map((t) => t.id)).toEqual(['late', 'today'])
    expect(desk.upcoming.map((t) => t.id)).toEqual(['next'])
    expect(desk.latest?.id).toBe('new')
    expect(desk.orchards.map((o) => o.id)).toEqual(['a', 'b'])
    expect(b).toEqual(before)
  })
  it('uses all orchards after a selected orchard is removed; permits unassigned real reports', () => {
    const b = data()
    b.reports.push(report('unassigned', '2026-10-09T13:00:00Z', { orchard_id: null }))
    expect(dailyDesk(b, '2026-10-09', 'deleted').chosen).toBeUndefined()
    expect(dailyDesk(b, '2026-10-09', 'deleted').latest?.id).toBe('unassigned')
    expect(dailyDesk(b, '2026-10-09', 'b').latest?.id).toBe('other')
  })
  it('does not manufacture a task, health verdict or report for an empty account', () => {
    const b = data()
    b.tasks = []
    b.reports = []
    b.orchards = []
    const d = dailyDesk(b, '2026-10-09')
    expect(d.due).toEqual([])
    expect(d.upcoming).toEqual([])
    expect(d.latest).toBeNull()
  })
})
describe('honest trust copy', () => {
  it.each(['unconfigured', 'untested', 'expired', 'failed', 'responded'] as const)(
    'never presents %s as validated diagnosis',
    (state) => {
      const b = data()
      const result = analysisReadiness({
        ...b.services,
        vision_configured: true,
        vision_connection_state: state,
      })
      expect(result.label).not.toContain('تأیید علمی')
      expect(result.detail).toMatch(/نیست|نشده/)
    }
  )
  it('configuration off wins over stale successful probe', () => {
    expect(analysisReadiness({ ...data().services, vision_connection_state: 'responded' }).id).toBe(
      'off'
    )
  })
  it('distinguishes photograph, model assessment, unknown plant and sample', () => {
    const r = report('r', '2026-10-09')
    expect(reportProgress(r)).toContain('بدون تحلیل')
    r.data.provider = 'service'
    expect(reportProgress(r)).toContain('تأیید نشده')
    r.data.is_pistachio = true
    expect(reportProgress(r)).toContain('نیازمند تأیید')
    r.is_sample = 1
    expect(reportProgress(r)).toContain('نمونه')
  })
  it('keeps local storage separate from consented transmission and server storage', () => {
    expect(dataPolicy(true).storage).toContain('همین دستگاه')
    expect(dataPolicy(false).storage).toContain('سرور')
    expect(dataPolicy(true).transmission).toContain('پس از رضایت')
    expect(dataPolicy(true).backup).toContain('متن تحلیل قبلی را برنمی‌گرداند')
    expect(dataPolicy(false).backup).toContain('پشتیبان کامل حساب نیست')
    expect(dataPolicy(true).billing).toContain('تأیید دستی')
  })
})
