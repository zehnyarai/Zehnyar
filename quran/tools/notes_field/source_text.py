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
