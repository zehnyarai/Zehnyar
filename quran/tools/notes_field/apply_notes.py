"""usage: python3 quran/tools/notes_field/apply_notes.py b001_fatiha  (needs TAFSIR_API_DIR)"""
import sys,json,importlib
import os
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE); sys.path.insert(0,os.path.join(HERE,'batches'))
from notes_lib import *
sys.path.insert(0,os.path.join(HERE,'..'))
import annotations_store
mod=importlib.import_module(sys.argv[1]); D=mod.D
P=os.path.join(HERE,'..','..','static','verse-study-annotations.json')
a=annotations_store.load(P); V=a['verses']
bad=[]
for vid,items in D.items():
    assert 1<=len(items)<=4,(vid,len(items))
    for n in items:
        if not resolve(n): bad.append((vid,n['src'],n['quote'][:40]))
        assert vid==f"{n['s']}:{n['a']}",vid
print('BAD',bad)
if bad: sys.exit(1)
for vid,items in D.items(): V[vid]['notes']=[entry(n) for n in items]
print('changed files:',annotations_store.save(a,P))
print('applied',len(D))
