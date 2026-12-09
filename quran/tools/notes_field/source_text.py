"""Loads tafsir text from a local clone of github.com/spa5k/tafsir_api (sparse: tafsir/<slug>/<surah>/<ayah>.json).
Set TAFSIR_API_DIR to the tafsir/ directory."""
import json,re
import os
B=os.environ.get('TAFSIR_API_DIR','/tmp/tapi/tafsir')
S={'tabari':'ar-tafsir-al-tabari','kathir':'ar-tafsir-ibn-kathir','qurtubi':'ar-tafseer-al-qurtubi','saadi':'ar-tafsir-as-saadi','tahrir':'ar-tafseer-tahrir-al-tanwir'}
def T(src,s,a):
    if src in EXTRA: return extra_text(src,s,a)
    return json.load(open(f'{B}/{S[src]}/{s}/{a}.json'))['text']
def find(src,s,a,kw,w=250,maxn=3):
    t=T(src,s,a); n=0
    for m in re.finditer(kw,t):
        print(f'[{src} {s}:{a} @{m.start()}]',t[max(0,m.start()-w):m.end()+w].replace('\n',' ')); print('---'); n+=1
        if n>=maxn: break


# ---- Shia sources: app-furqan/quran-app-data @496a689 (data/*.tar.xz extracted under SHIA_DIR) ----
import sqlite3
SHIA_DIR=os.environ.get('SHIA_DIR','/tmp/shia')
SHIA={'mizan':('database/tafsir_almizan_fa.db','content'),'mizan_ar':('tafsir_almizan_ar.db','content'),
      'safi':('tafsir_safi_ar.db','content'),'namuneh':('tafsir_namouneh.db','content')}
_cx={}
def _db(k):
    if k not in _cx: _cx[k]=sqlite3.connect(os.path.join(SHIA_DIR,SHIA[k][0]))
    return _cx[k]
def shia_block(src,s,a):
    """returns (text, first_ayah, last_ayah) of the content block mapped to s:a (ayahs of the same surah)"""
    if src=='majma': lo,hi=oiti_range('majma',s,a); return T('majma',s,a),lo,hi
    c=_db(src)
    r=c.execute('select content_id from ayah_mapping where surah_number=? and ayah_number=?',(s,a)).fetchone()
    if not r: return '',a,a
    cid=r[0]
    t=c.execute(f'select {SHIA[src][1]} from content where content_id=?',(cid,)).fetchone()[0] or ''
    rng=c.execute('select min(ayah_number),max(ayah_number) from ayah_mapping where content_id=? and surah_number=?',(cid,s)).fetchone()
    return t,rng[0],rng[1]
def text_of(src,s,a):
    if src=='majma': return T(src,s,a)
    return shia_block(src,s,a)[0] if src in SHIA else T(src,s,a)


# ---- Extra sources (added for Maida onward) ----
# zamakhshari: Sayedfares/tasmee3_books al-kashshaf-al-zamakhshari.json ({"s:a": {"text": html}}; env ZAMAKHSHARI_JSON)
# razi / majma: OpenITI *.Tafsir0xxxx-ara1 files (altafsir.com text with "### || [s.a]" ayah markers;
#   CC BY-NC-SA 4.0; env OPENITI_RAZI / OPENITI_MAJMA)
# majma (Tabarsi) is a Shia source; razi and zamakhshari are counted as sunni; tahrir comes from spa5k/tafsir_api.
EXTRA={'zamakhshari','razi','majma'}
ZAM_JSON=os.environ.get('ZAMAKHSHARI_JSON','/tmp/t3m/al-kashshaf-al-zamakhshari.json')
OITI={'razi':os.environ.get('OPENITI_RAZI','/tmp/oiti_r/data/0606FakhrDinRazi/0606FakhrDinRazi.MafatihGhayb/0606FakhrDinRazi.MafatihGhayb.Tafsir01004-ara1'),
      'majma':os.environ.get('OPENITI_MAJMA','/tmp/oiti_m/data/0548IbnHasanTabarsi/0548IbnHasanTabarsi.TafsirMajmacBayan/0548IbnHasanTabarsi.TafsirMajmacBayan.Tafsir04003-ara1')}
_extra={}
def _load_openiti(path):
    d={}; key=None; buf=[]
    mk=re.compile(r'^### \|\| \[(\d+)\.(\d+)(?:-(\d+))?\]')
    def flush():
        if key is not None:
            txt=re.sub(r'\s+',' ',re.sub(r'\bms\d+\b',' ',' '.join(buf))).strip()
            for aa in range(key[1],key[2]+1): d[(key[0],aa)]=(txt,key[1],key[2])
    for line in open(path,encoding='utf8'):
        line=line.rstrip('\n'); m=mk.match(line)
        if m: flush(); key=(int(m.group(1)),int(m.group(2)),int(m.group(3) or m.group(2))); buf=[]; continue
        if line.startswith('### |') or line.startswith('#META#'): 
            if line.startswith('### |'): flush(); key=None; buf=[]
            continue
        if key is None: continue
        if line.startswith('# '): buf.append(line[2:])
        elif line.startswith('~~'): buf.append(line[2:])
        elif line.strip(): buf.append(line)
    flush(); return d
def extra_text(src,s,a):
    if src not in _extra:
        if src=='zamakhshari':
            raw=json.load(open(ZAM_JSON,encoding='utf8'))
            def _own(k):
                v=raw.get(k); n=0
                while isinstance(v,str) and n<50: k=v; v=raw.get(k); n+=1
                return (v or {}).get('text','') if isinstance(v,dict) else ''
            _extra[src]={tuple(map(int,k.split(':'))):re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'\[\[.*?\]\]',' ',_own(k),flags=re.S))).strip() for k in raw}
        else: _extra[src]=_load_openiti(OITI[src])
    v=_extra[src].get((s,a),'')
    return v[0] if isinstance(v,tuple) else v
def oiti_range(src,s,a):
    extra_text(src,s,a); v=_extra[src].get((s,a))
    return (v[1],v[2]) if isinstance(v,tuple) else (a,a)
