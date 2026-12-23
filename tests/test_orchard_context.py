import json
from pathlib import Path
import pytest
from pydantic import ValidationError
from server.orchard_context import MANAGEMENT, OrchardProfile, orchard_context
from server.fieldwork import ExperienceInput
from server.research import evidence_pack


def test_no_stage_inferred_from_province_date_or_undated_profile():
    orchard = {'id':'one','province':'کرمان','phenology':'رشد مغز'}
    assert orchard_context(orchard)['stage_guide'] is None
    assert orchard_context()['reported_orchard'] is None
    assert 'soil_texture' in orchard_context()['missing_profile']
    dated = orchard_context({**orchard,'phenology_date':'2026-06-20'})
    assert dated['stage_source'] == 'dated_orchard_profile_not_verified_current'
    assert dated['stage_guide']['stage'] == 'رشد مغز'
    assert orchard_context(orchard,stage='گل‌دهی')['stage_guide']['stage'] == 'گل‌دهی'


def test_unconsented_or_other_orchard_observations_cannot_become_evidence():
    def observation(oid, consent):
        return {'created_at':'2026-10-01','author':'not sent','data':dict(orchard_id=oid,use_in_analysis=consent,title='تجربه آزمون',season='۱۴۰۵',body='مشاهده بدون اثبات رابطه علت و معلولی')}
    pack = orchard_context({'id':'one'}, {'experiences':[observation('other',True),observation('one',False),observation('one',True)]})
    assert len(pack['unverified_farmer_observations']) == 1
    assert 'author' not in pack['unverified_farmer_observations'][0]
    assert 'not_causal' in pack['unverified_farmer_observations'][0]['status']
    assert len(orchard_context({'id':'one'},{'experiences':[observation('one',True)]*5})['unverified_farmer_observations']) == 3


def test_educational_guidance_is_not_retrieval_input():
    assert evidence_pack({'iran_orchard_context':orchard_context(stage='رشد مغز')}) == []
    assert MANAGEMENT == json.loads(Path('src/data/iran-management.json').read_text())
    assert len(MANAGEMENT['stages']) == 8


def test_backwards_compatibility_and_strict_opt_in():
    assert OrchardProfile().rootstock == ''
    for values in [{'phenology_date':'2026-02-30'},{'phenology':'unknown'},{'management_notes':'x'*1001}]:
        with pytest.raises(ValidationError): OrchardProfile(**values)
    old = dict(title='تجربه آزمایشی',body='مشاهده باغدار بدون اثبات رابطه علت و معلولی',province='کرمان',cultivar='اکبری',season='۱۴۰۵',category='آبیاری')
    assert ExperienceInput(**old).use_in_analysis is False
    with pytest.raises(ValidationError): ExperienceInput(**old,use_in_analysis=True)
    with pytest.raises(ValidationError): ExperienceInput(**old,orchard_id='one',use_in_analysis='true')


def test_sqlite_profile_migration_keeps_old_rows_and_is_repeatable(tmp_path, monkeypatch):
    import sqlite3
    from server.database import initialize, connect
    path = tmp_path / 'legacy.sqlite3'
    monkeypatch.setenv('DATABASE_PATH', str(path))
    with sqlite3.connect(path) as db:
        db.execute('CREATE TABLE orchards (id TEXT PRIMARY KEY, user_id TEXT NOT NULL, name TEXT NOT NULL, province TEXT NOT NULL, city TEXT NOT NULL, cultivar TEXT NOT NULL, area REAL NOT NULL, trees INTEGER NOT NULL, irrigation TEXT NOT NULL, age INTEGER NOT NULL, is_sample INTEGER NOT NULL DEFAULT 0, created_at TEXT NOT NULL)')
        db.execute('INSERT INTO orchards VALUES (?,?,?,?,?,?,?,?,?,?,?,?)', ('old','owner','باغ قدیمی','کرمان','رفسنجان','اکبری',2,100,'قطره‌ای',20,0,'2025-01-01'))
    initialize()
    initialize()
    with connect() as db:
        row = db.execute('SELECT * FROM orchards WHERE id=?',('old',)).fetchone()
        assert row['name'] == 'باغ قدیمی' and row['age'] == 20
        assert row['soil_texture'] == '' and row['phenology_date'] == ''
        assert db.execute('SELECT COUNT(*) FROM orchards').fetchone()[0] == 1


def test_regional_weather_keeps_its_old_date_and_cannot_become_live_or_orchard_level():
    climate = {'created_at':'2026-10-01','data':{'province':'کرمان','observed_date':'2025-05-01','minimum':4,'maximum':30,'humidity':None,'wind':None,'stage':'گل‌دهی','source':'دفتر ایستگاه'}}
    pack = orchard_context({'id':'one','province':'کرمان'},{'climate':[climate,{**climate,'data':{**climate['data'],'province':'یزد'}}]})
    assert len(pack['unverified_regional_climate']) == 1
    assert pack['unverified_regional_climate'][0]['observed_date'] == '2025-05-01'
    assert 'not_orchard_measurement_or_forecast' in pack['unverified_regional_climate'][0]['scope']
    assert orchard_context(fields={'climate':[climate]})['unverified_regional_climate'] == []
