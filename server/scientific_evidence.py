"""Shared explanation contract. Structural completeness is NOT scientific validation."""
import json
from pydantic import BaseModel, ConfigDict, Field, field_validator
from .research import DATA, ROOT, is_decision_evidence

CONTRACT = json.loads((ROOT / 'decision-contract.json').read_text())
NOTICE = 'این گزارش بر منابع گزینشیِ تاریخ‌دار تکیه دارد؛ جست‌وجوی زنده و جامعِ تازه‌ترین مقالات یا تأیید کارشناس محلی نیست.'


class ResearchClaim(BaseModel):
    model_config = ConfigDict(extra='forbid')
    statement: str = Field(min_length=1, max_length=1000)
    source_ids: list[str] = Field(min_length=1, max_length=4)
    application_limit: str = Field(min_length=1, max_length=1000)
    case_refs: list[str] = Field(default_factory=list, max_length=4)
    decision_impact: str = Field(default='', max_length=600)


class DecisionReasoning(BaseModel):
    model_config = ConfigDict(extra='forbid')
    supporting_evidence: list[str] = Field(min_length=1, max_length=8)
    alternatives: list[str] = Field(min_length=1, max_length=8)
    discriminating_checks: list[str] = Field(min_length=1, max_length=8)
    missing_information: list[str] = Field(min_length=1, max_length=8)
    reassessment: list[str] = Field(min_length=1, max_length=8)
    referral_triggers: list[str] = Field(min_length=1, max_length=8)
    research_ids: list[str] = Field(max_length=8)
    research_claims: list[ResearchClaim] = Field(max_length=6)

    @field_validator('supporting_evidence', 'alternatives', 'discriminating_checks', 'missing_information', 'reassessment', 'referral_triggers', 'research_ids')
    @classmethod
    def bounded(cls, values):
        if any(not v.strip() or len(v) > 1000 for v in values):
            raise ValueError('Empty or overlong scientific reasoning')
        return values


def evidence_prompt(pack, case_refs=None):
    return {'case_references': case_refs or [], 'catalog_version': DATA['version'], 'catalog_updated_at': DATA['as_of'], 'live_search': False,
            'locally_validated': False, 'notice': NOTICE, 'records': [r for r in pack if is_decision_evidence(r)]}


def scientific_basis(reasoning, pack, case_refs=None):
    if reasoning is None:
        raise ValueError('Scientific reasoning missing; do not consume an analysis')
    raw = reasoning.model_dump() if isinstance(reasoning, DecisionReasoning) else DecisionReasoning.model_validate(reasoning).model_dump()
    pack = [r for r in pack if is_decision_evidence(r)]
    allowed = {r['id'] for r in pack}
    if case_refs is not None:
        assert_research_linkage(raw, pack, case_refs)
    claims = []
    for claim in raw['research_claims']:
        ids = list(dict.fromkeys(i for i in claim['source_ids'] if i in allowed))
        if ids and claim['statement'].strip() and claim['application_limit'].strip():
            claims.append({**claim, 'source_ids': ids})
    raw['research_claims'] = claims
    raw['research_ids'] = list(dict.fromkeys(i for claim in claims for i in claim['source_ids']))
    return {'version': 1, **({'case_references': case_refs, 'case_linkage': 'structural-only'} if case_refs is not None else {}), 'catalog_version': DATA['version'], 'catalog_updated_at': DATA['as_of'],
            'live_search': False, 'locally_validated': False, 'notice': NOTICE, 'reasoning': raw,
            'sources': [r for r in pack if r['id'] in raw['research_ids']],
            'supplied_source_ids': [r['id'] for r in pack]}


def assert_research_linkage(raw, pack, case_refs):
    """Reject nonexistent references; no claim of semantic entailment or diagnostic accuracy."""
    allowed_sources = {r['id'] for r in pack if is_decision_evidence(r)}
    allowed_refs = {r['id'] for r in case_refs}
    used = set()
    claims = raw.get('research_claims')
    if not isinstance(claims, list) or len(claims) > 6:
        raise ValueError('Invalid research linkage')
    for claim in claims:
        if not isinstance(claim, dict) or not isinstance(claim.get('decision_impact'), str) or not claim['decision_impact'].strip() or len(claim['decision_impact']) > 600:
            raise ValueError('Research impact missing')
        for field, allowed in [('source_ids', allowed_sources), ('case_refs', allowed_refs)]:
            values = claim.get(field)
            if not isinstance(values, list) or not 1 <= len(values) <= 4 or any(not isinstance(v, str) or v not in allowed for v in values):
                raise ValueError('Reference was not supplied')
        if any(not isinstance(claim.get(k), str) or not claim[k].strip() or len(claim[k]) > 1000 for k in ['statement', 'application_limit']):
            raise ValueError('Research explanation missing')
        used.update(claim['source_ids'])
    declared = raw.get('research_ids')
    if not isinstance(declared, list) or len(declared) > 8 or any(not isinstance(i, str) for i in declared) or set(declared) != used:
        raise ValueError('Research IDs do not match claims')


def require_reasoning_schema(schema):
    """Old saved reports remain readable; NEW generated answers must include the contract."""
    schema['required'] = list(dict.fromkeys([*schema.get('required', []), 'decision_reasoning']))
    schema['properties']['decision_reasoning'] = {'$ref': '#/$defs/DecisionReasoning'}
    definition = schema['$defs']['DecisionReasoning']
    definition['required'] = list(dict.fromkeys([*definition.get('required', []), 'research_claims']))
    claim = schema['$defs']['ResearchClaim']
    claim['required'] = CONTRACT['reasoning_schema']['properties']['research_claims']['items']['required']
    return schema
