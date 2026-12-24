import data from './data/iran-assessment.json'
import type { LabKind } from './scientific'

export const IRAN_ASSESSMENT = data
export type IranTopic = (typeof data.topics)[number]
export interface AssessmentContext {
  labKind?: LabKind
  stage?: string
  part?: string
  symptoms?: string[]
}
export const IRAN_STUDY_IDS = new Set(data.topics.flatMap((t) => t.source_ids))

/** Orders educational reading by explicit user input; never detects a disease or infers a season. */
export function assessmentTopics(context: AssessmentContext = {}): IranTopic[] {
  const ids = context.labKind
    ? context.labKind === 'water'
      ? ['water']
      : ['water', 'nutrition']
    : [
        ...(context.symptoms?.includes('sticky') ? ['psylla'] : []),
        ...(context.symptoms?.includes('yellowing') ? ['nutrition'] : []),
        ...(['رسیدگی و برداشت', 'پس از برداشت'].includes(context.stage ?? '') ||
        context.part === 'میوه'
          ? ['harvest']
          : []),
        'water',
        'nutrition',
        'psylla',
        'harvest',
      ]
  return [...new Set(ids)].flatMap((id) => data.topics.filter((t) => t.id === id))
}
