"""Iran management context. No inferred local weather, crop stage or treatment schedule."""
import json
from datetime import date
from pathlib import Path
from pydantic import BaseModel, Field, model_validator

MANAGEMENT = json.loads((Path(__file__).parent.parent / 'src/data/iran-management.json').read_text())
PROFILE_KEYS = list(MANAGEMENT['profile_labels'])

class OrchardProfile(BaseModel):
    rootstock: str = Field(default='', max_length=160)
    soil_texture: str = Field(default='', max_length=160)
    drainage: str = Field(default='', max_length=160)
    phenology: str = Field(default='', max_length=160)
    phenology_date: str = Field(default='', max_length=160)
    climate_notes: str = Field(default='', max_length=1000)
    management_notes: str = Field(default='', max_length=1000)

    @model_validator(mode='after')
    def valid_profile(self):
        for key in PROFILE_KEYS:
            object.__setattr__(self, key, getattr(self, key).strip())
        if self.phenology and self.phenology not in {s['stage'] for s in MANAGEMENT['stages']}:
            raise ValueError('Unknown stage')
        if self.phenology_date and date.fromisoformat(self.phenology_date).isoformat() != self.phenology_date:
            raise ValueError('Invalid observation date')
        return self


def orchard_context(orchard=None, fields=None, stage=''):
    fields = fields or {}
    orchard = dict(orchard) if orchard else None
    selected = stage or (orchard.get('phenology', '') if orchard and orchard.get('phenology_date') else '')
    guide = next((s for s in MANAGEMENT['stages'] if s['stage'] == selected), None)
    profile = {k: orchard.get(k, '') for k in ['province','city','cultivar','age','irrigation',*PROFILE_KEYS]} if orchard else None
    linked = lambda kind: [r for r in fields.get(kind, []) if orchard and r['data'].get('orchard_id') == orchard['id']]
    labs = [{**{k:v for k,v in r['data'].items() if k != 'orchard_id'}, 'recorded_at': r['created_at'], 'units_basis':'EC dS/m; pH and SAR dimensionless; organic matter percent; water ions mg/L; soil nutrients mg/kg; extraction method required'} for r in linked('labs')[:3]]
    observations = [{'recorded_at':r['created_at'], 'title':r['data']['title'], 'season':r['data']['season'], 'body':r['data']['body'], 'status':'unverified_observation_not_causal_evidence'} for r in linked('experiences') if r['data'].get('use_in_analysis') is True][:3]
    climate = [
        {**r['data'], 'recorded_at': r['created_at'],
         'scope': 'same_province_not_orchard_measurement_or_forecast',
         'units': 'temperature Celsius; humidity percent; wind km/h'}
        for r in fields.get('climate', [])
        if orchard and orchard.get('province') and r['data'].get('province') == orchard['province']
    ][:3]
    return dict(version=MANAGEMENT['version'],policy=MANAGEMENT['policy'],scope=MANAGEMENT['scope'],reported_orchard=profile,stage_guide=guide,stage_source='reported_for_this_analysis' if stage else 'dated_orchard_profile_not_verified_current' if guide else 'unknown',missing_profile=[k for k in MANAGEMENT['required_profile'] if not profile or not profile.get(k)],unverified_lab_reports=labs,unverified_farmer_observations=observations,unverified_regional_climate=climate,weather_status='no_live_weather; climate_notes_are_user_reports_not_forecasts')


def context_from_db(db, user_id, orchard, stage=''):
    fields = {'labs': [], 'experiences': [], 'climate': []}
    if orchard:
        for r in db.execute("SELECT kind,data,created_at FROM field_records WHERE user_id=? AND kind IN ('labs','experiences','climate') ORDER BY created_at DESC", (user_id,)):
            fields[r['kind']].append({'data':json.loads(r['data']), 'created_at':r['created_at']})
    return orchard_context(orchard, fields, stage)
