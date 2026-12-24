"""Only references to supplied data; never image recognition or agronomic validation."""
import json
import math
from pathlib import Path

LABELS = json.loads((Path(__file__).resolve().parent.parent / 'src/data/case-reference-labels.json').read_text())


def obj(value):
    return value if isinstance(value, dict) else {}


def present(value):
    return bool(value.strip()) if isinstance(value, str) else isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def case_references(context, image_count=0):
    root = obj(context)
    refs = [{'id': f'image:{i+1}', 'label': f'تصویر ارسالی {i+1}؛ محتوای آن نیازمند بررسی است'} for i in range(min(4, max(0, image_count)))]
    sample = obj(root.get('user_entered_laboratory', root.get('sample')))
    values = obj(sample.get('values'))
    for key, label in LABELS['laboratory'].items():
        value = values.get(key)
        if isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value):
            refs.append({'id': f'lab:{key}', 'label': f'نتیجه واردشده {label}'})
    for key, label in [('kind', 'نوع نمونه'), ('method', 'روش سنجش'), ('sample_date', 'تاریخ نمونه'), ('depth', 'عمق نمونه')]:
        if present(sample.get(key)) and sample[key] != 'unknown':
            refs.append({'id': f'sample:{key}', 'label': f'{label} گزارش‌شده'})
    farmer = obj(root.get('reported_by_farmer'))
    for key, label in LABELS['farmer'].items():
        value = farmer.get(key)
        has_value = isinstance(value, list) and any(isinstance(v, str) and v.strip() for v in value) if key == 'symptoms' else present(value)
        if has_value:
            refs.append({'id': f'farmer:{key}', 'label': label})
    if present(root.get('notes', sample.get('notes'))):
        refs.append({'id': 'farmer:notes', 'label': 'یادداشت یا پرسش ثبت‌شده؛ تأیید مستقل نشده'})
    iran = obj(root.get('iran_orchard_context'))
    orchard = obj(iran.get('reported_orchard') or obj(root.get('orchard')).get('reported_orchard') or root.get('orchard'))
    for key, label in LABELS['orchard'].items():
        if present(orchard.get(key)):
            refs.append({'id': f'orchard:{key}', 'label': label})
    return refs
