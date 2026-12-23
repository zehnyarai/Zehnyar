"""Fetch every route's official source once and build an audit worklist.

This does not change visa data. It records today's HTTP result, final URL,
page title and a text hash so a human/official-source review can mark each
route changed, confirmed or unresolved before any date is advanced.
"""
from __future__ import annotations
import concurrent.futures, datetime, hashlib, json, re, sys
from pathlib import Path
import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / 'shared' / 'dataset.json'
OUT_JSON = ROOT / 'tools' / 'full_official_audit_registry.json'
OUT_MD = ROOT / 'tools' / 'full_official_audit_checklist.md'
TODAY = datetime.date.today().isoformat()
HEADERS = {'User-Agent': 'Mozilla/5.0 (compatible; VisayarOfficialAudit/1.0)'}

def clean_text(html: bytes) -> tuple[str, str]:
    soup = BeautifulSoup(html, 'lxml')
    title = soup.title.get_text(' ', strip=True) if soup.title else ''
    for tag in soup(['script','style','noscript','svg']): tag.decompose()
    text = re.sub(r'\s+', ' ', soup.get_text(' ', strip=True))
    return title, text

def fetch(url: str):
    try:
        r = requests.get(url, headers=HEADERS, timeout=(8, 25), allow_redirects=True)
        title = text = ''
        if r.content and ('html' in r.headers.get('content-type','') or r.content[:200].lower().find(b'<html') >= 0):
            try: title, text = clean_text(r.content)
            except Exception: pass
        return {
            'status': r.status_code,
            'finalUrl': r.url,
            'contentType': r.headers.get('content-type',''),
            'title': title[:300],
            'textChars': len(text),
            'textSha256': hashlib.sha256(text.encode('utf-8')).hexdigest() if text else None,
            'error': None,
        }
    except Exception as exc:
        return {'status': None, 'finalUrl': url, 'contentType': '', 'title': '', 'textChars': 0, 'textSha256': None, 'error': f'{type(exc).__name__}: {exc}'[:300]}

def main():
    data = json.loads(DATASET.read_text(encoding='utf-8'))
    routes=[]
    urls={}
    for c in data['countries']:
        for v in c['visas']:
            route={'country': c['code'], 'countryNameEn': c['nameEn'], 'visaId': v['id'], 'nameEn': v['nameEn'], 'officialUrl': v['officialUrl'],
                   'fieldsChecked': [], 'outcome': 'pending', 'changedFields': [], 'unresolved': [], 'reviewDate': None}
            routes.append(route); urls.setdefault(v['officialUrl'], []).append(v['id'])
    print(f'routes={len(routes)} unique_urls={len(urls)} date={TODAY}', flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        results=dict(zip(urls.keys(), ex.map(fetch, urls.keys())))
    for route in routes: route['sourceProbe'] = results[route['officialUrl']]
    registry={'auditDate': TODAY, 'datasetVersionBefore': data['meta']['version'], 'routes': routes, 'uniqueSources': results}
    OUT_JSON.write_text(json.dumps(registry, ensure_ascii=False, indent=2), encoding='utf-8')
    lines=[f'# Full official-source visa audit — {TODAY}', '', f"Routes: {len(routes)} · Unique route URLs: {len(urls)} · Dataset before: {data['meta']['version']}", '',
           'Field groups per route: identity/description, official URL, criteria/gates/pass-mark, fees/fee-confidence, processing, requirements, notes, settlement, quota, best-for.', '']
    for c in data['countries']:
        lines.append(f"## {c['code']} — {c['nameEn']}")
        for v in c['visas']:
            p=results[v['officialUrl']]; lines.append(f"- [ ] `{v['id']}` {v['nameEn']} — HTTP {p['status']} — {v['officialUrl']}")
        lines.append('')
    OUT_MD.write_text('\n'.join(lines), encoding='utf-8')
    bad=[(u,p) for u,p in results.items() if p['status'] not in (200,)]
    print(f'non200_unique={len(bad)}')
    for u,p in bad: print(p['status'], u, p['error'] or p['finalUrl'])
    print(f'wrote {OUT_JSON} and {OUT_MD}')
if __name__ == '__main__': main()
