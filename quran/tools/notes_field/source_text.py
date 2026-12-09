"""Loads tafsir text from a local clone of github.com/spa5k/tafsir_api (sparse: tafsir/<slug>/<surah>/<ayah>.json).
Set TAFSIR_API_DIR to the tafsir/ directory."""
import json,re
import os
B=os.environ.get('TAFSIR_API_DIR','/tmp/tapi/tafsir')
S={'tabari':'ar-tafsir-al-tabari','kathir':'ar-tafsir-ibn-kathir','qurtubi':'ar-tafseer-al-qurtubi','saadi':'ar-tafsir-as-saadi'}
def T(src,s,a): return json.load(open(f'{B}/{S[src]}/{s}/{a}.json'))['text']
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
    c=_db(src)
    r=c.execute('select content_id from ayah_mapping where surah_number=? and ayah_number=?',(s,a)).fetchone()
    if not r: return '',a,a
    cid=r[0]
    t=c.execute(f'select {SHIA[src][1]} from content where content_id=?',(cid,)).fetchone()[0] or ''
    rng=c.execute('select min(ayah_number),max(ayah_number) from ayah_mapping where content_id=? and surah_number=?',(cid,s)).fetchone()
    return t,rng[0],rng[1]
def text_of(src,s,a):
    return shia_block(src,s,a)[0] if src in SHIA else T(src,s,a)
