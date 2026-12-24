import json
from pathlib import Path
from server.research import DATA, evidence_pack


def test_registry_has_traceable_dates_and_no_local_certification():
    assert len(DATA['records']) == 43
    assert DATA['reviewed_by_local_expert'] is False
    assert len({r['id'] for r in DATA['records']}) == 43
    for r in DATA['records']:
        assert r['url'].startswith('https://')
        assert r['expert_reviewed'] is False
        assert r['checked_at'] <= DATA['as_of']
        assert len(r['limitations']) > 45
        assert r['year'] is None or r['year'] <= 2026


def test_model_pack_is_small_and_keeps_limitations_not_treatment_rates():
    pack = evidence_pack({'tree_part':'ریشه و طوقه','reported_by_farmer':{'irrigation':'شوری آب'}})
    assert 1 <= len(pack) <= 6
    assert all(r['limitations'] and r['source'] and r['access'] for r in pack)
    assert any('پایه' in r['finding'] or 'آب' in r['finding'] for r in pack)


def test_shared_source_has_no_duplicate_parallel_copy():
    assert DATA == json.loads(Path('src/data/research.json').read_text())


def test_container_runtime_includes_the_shared_research_registry():
    docker = Path('Dockerfile').read_text()
    runtime = docker.split('FROM python:',1)[1]
    assert 'COPY src/data ./src/data' in runtime


def test_selection_matches_shared_hand_reviewed_cases_in_both_runtimes():
    for case in json.loads(Path('tests/fixtures/evidence-cases.json').read_text()):
        assert [r['id'] for r in evidence_pack(case['context'])] == case['ids'], case['name']
    assert evidence_pack({'notes': 'پسیل'}, 0) == []


def test_scientific_basis_cannot_adopt_generated_source_metadata():
    from server.scientific_evidence import DecisionReasoning, scientific_basis
    reasoning = json.loads(Path('tests/fixtures/decision-reasoning.json').read_text())
    pack = evidence_pack({'notes': 'خشکیدگی تنه'})
    reasoning['research_ids'] = [pack[0]['id'], pack[0]['id'], 'pgpr-salinity-2026', 'made-up']
    reasoning['research_claims'] = [{'statement': 'تشخیص به آزمایش نیاز دارد.', 'source_ids': [pack[0]['id'], 'made-up'], 'application_limit': 'نمونه از این باغ گرفته نشده است.'}]
    basis = scientific_basis(DecisionReasoning(**reasoning), pack)
    assert basis['reasoning']['research_ids'] == [pack[0]['id']]
    assert basis['sources'] == [pack[0]]
    assert not basis['live_search'] and not basis['locally_validated']
    assert basis['catalog_version'] == DATA['version']


def test_missing_differential_checks_or_reasoning_is_not_a_new_scientific_report():
    import pytest
    from pydantic import ValidationError
    from server.scientific_evidence import DecisionReasoning, scientific_basis
    reasoning = json.loads(Path('tests/fixtures/decision-reasoning.json').read_text())
    with pytest.raises(ValidationError):
        DecisionReasoning(**{**reasoning, 'discriminating_checks': []})
    with pytest.raises(ValueError):
        scientific_basis(None, [])


def test_selective_refresh_is_not_a_fake_full_recheck():
    assert next(r for r in DATA['records'] if r['id'] == 'rootstock-review')['checked_at'] == '2026-10-12'
    assert next(r for r in DATA['records'] if r['id'] == 'iran-trunk-pathogens-2026')['access'] == 'publisher-abstract'
    assert DATA['as_of'] == '2026-10-18'


def test_journal_studies_have_methods_outcomes_limits_and_real_identifiers():
    from server.research import is_decision_evidence
    audited = [r for r in DATA['records'] if r.get('study')]
    assert len(audited) == 16
    assert {r['id'] for r in audited} == set(DATA['journal_audit']['record_ids'])
    assert len({r['doi'].lower() for r in audited}) == 16
    for r in audited:
        study = r['study']
        assert is_decision_evidence(r)
        assert study['publication_type'] == 'journal-article'
        if r['checked_at']:
            assert r['checked_at'] == DATA['journal_audit']['checked_at']
        else:
            assert 'تاریخ دقیق' in study['review_scope']
        assert all(len(study[k]) > 10 for k in ['journal', 'design', 'population', 'duration', 'comparator', 'review_scope'])
        assert study['outcomes'] and study['required_context'] and study['not_established']
        assert r['expert_reviewed'] is False


def test_background_sources_cannot_become_prompt_or_report_evidence():
    from server.research import is_decision_evidence
    from server.scientific_evidence import evidence_prompt, scientific_basis
    background = [r for r in DATA['records'] if not is_decision_evidence(r)]
    assert len(background) > 5
    assert {'news', 'project', 'prototype'} <= {r['kind'] for r in background}
    assert evidence_prompt(background)['records'] == []
    reasoning = json.loads(Path('tests/fixtures/decision-reasoning.json').read_text())
    reasoning['research_claims'] = [{'statement': 'unsupported', 'source_ids': [background[0]['id']], 'application_limit': 'different orchard'}]
    basis = scientific_basis(reasoning, background)
    assert basis['sources'] == [] and basis['supplied_source_ids'] == []


def test_soil_method_paper_does_not_interpret_a_water_sample():
    water = evidence_pack({'user_entered_laboratory': {'kind': 'water', 'method': 'water', 'values': {'ec': 3}}})
    soil = evidence_pack({'user_entered_laboratory': {'kind': 'soil', 'method': '1:5', 'values': {'ec': 3}}})
    assert not any(r['id'] == 'soil-ec-method-texture-2022' for r in water)
    assert any(r['id'] == 'soil-ec-method-texture-2022' for r in soil)
    assert not any(r['id'] == 'boron-rootstock-trials-2022' for r in evidence_pack({'notes': 'بر درخت علامت نامفهوم است'}))


def test_online_and_offline_knowledge_are_one_dataset_with_section_level_links():
    from server.knowledge import ARTICLES, CATEGORIES, KNOWLEDGE_VERSION
    data = json.loads(Path('src/data/knowledge.json').read_text())
    assert ARTICLES == data['articles'] and CATEGORIES == data['categories']
    assert KNOWLEDGE_VERSION == data['version']
    assert len(ARTICLES) == 28 and data['reviewed'] is False
    registry = {r['id']: r for r in DATA['records']}
    linked = [a for a in ARTICLES if a.get('research_ids')]
    assert len(linked) == 12
    for article in linked:
        assert all(id_ in registry for id_ in article['research_ids'])
        sections = [s for s in article['sections'] if s.get('research_ids')]
        assert sections
        assert all(set(s['research_ids']) <= set(article['research_ids']) for s in sections)


def test_iran_orchard_assessment_sources_reach_real_server_reasoning_with_limits():
    from server.research import is_decision_evidence
    from server.scientific_evidence import evidence_prompt
    cases = [('کائولین', 'iran-kaolin-psylla-field-2015'),
             ('چاه آب زیرزمینی', 'iran-rafsanjan-groundwater-2012'),
             ('افت عملکرد باغ بارده رفسنجان', 'iran-rafsanjan-mature-orchards-2019'),
             ('برداشت اوحدی پوست‌گیری', 'iran-ohadi-hulling-2022')]
    for notes, id_ in cases:
        selected = evidence_pack({'notes': notes})
        assert len(selected) <= 6
        source = next(r for r in selected if r['id'] == id_)
        assert source['checked_at'] == ''
        assert 'تاریخ دقیق' in source['study']['review_scope']
        assert is_decision_evidence(source) and not source['expert_reviewed']
        prompt = next(r for r in evidence_prompt(selected)['records'] if r['id'] == id_)
        assert prompt['study'] and prompt['limitations']
