import copy
import json
from pathlib import Path

import pytest
from server.case_references import case_references
from server.research import evidence_pack
from server.scientific_evidence import scientific_basis, evidence_prompt

CASES = json.loads(Path('tests/fixtures/case-references.json').read_text())


@pytest.mark.parametrize('case', CASES, ids=lambda case: case['name'])
def test_supplied_input_references_match_device_without_manufacturing_data(case):
    refs = case_references(case['context'], case['images'])
    assert [r['id'] for r in refs] == case['ids']
    assert len({r['id'] for r in refs}) == len(refs)


def scenario():
    payload = {'user_entered_laboratory': {'kind': 'soil', 'method': '1:5', 'values': {'ec': 0}}}
    pack = evidence_pack(payload)
    reasoning = json.loads(Path('tests/fixtures/decision-reasoning.json').read_text())
    id_ = 'soil-ec-method-texture-2022'
    reasoning.update(research_ids=[id_], research_claims=[{'statement': 'روش استخراج برای تفسیر شوری مهم است.', 'source_ids': [id_], 'application_limit': 'ضریب همگانی برای این باغ نداریم.', 'case_refs': ['lab:ec', 'sample:method'], 'decision_impact': 'EC رقیق را ECe فرض نمی‌کنم؛ روش آزمایشگاه باید کنترل شود.'}])
    return payload, pack, reasoning


def test_case_bound_claim_survives_export_and_original_numbers_stay_unchanged():
    payload, pack, reasoning = scenario()
    before = copy.deepcopy(payload)
    refs = case_references(payload)
    basis = scientific_basis(reasoning, pack, refs)
    assert basis['case_linkage'] == 'structural-only'
    assert basis['reasoning']['research_claims'][0]['decision_impact'] == reasoning['research_claims'][0]['decision_impact']
    assert evidence_prompt(pack, refs)['case_references'] == refs
    assert payload == before


@pytest.mark.parametrize('change', [{'case_refs': ['image:1']}, {'case_refs': ['lab:nitrogen']}, {'case_refs': []}, {'decision_impact': ''}, {'source_ids': ['made-up']}])
def test_missing_or_invented_case_binding_is_rejected_for_new_answers(change):
    payload, pack, reasoning = scenario()
    reasoning['research_claims'][0].update(change)
    with pytest.raises(ValueError):
        scientific_basis(reasoning, pack, case_references(payload))


def test_existing_reports_and_empty_evidence_gaps_are_not_silently_upgraded():
    payload, pack, reasoning = scenario()
    assert 'case_linkage' not in scientific_basis(reasoning, pack)
    reasoning.update(research_ids=[], research_claims=[])
    assert scientific_basis(reasoning, pack, case_references(payload))['sources'] == []
