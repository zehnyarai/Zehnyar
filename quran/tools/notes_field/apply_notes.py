"""Apply one verified notes batch without changing any other verse fields.

Legacy monolithic annotation files are preserved in their existing layout. Newer
manifest/shard files are saved through annotations_store.
"""
import sys, json, importlib, os
from pathlib import Path

HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE); sys.path.insert(0,os.path.join(HERE,'batches'))
from notes_lib import *
sys.path.insert(0,os.path.join(HERE,'..'))
import annotations_store

mod=importlib.import_module(sys.argv[1]); D=mod.D
P=Path(os.path.join(HERE,'..','..','static','verse-study-annotations.json'))
raw=json.loads(P.read_text(encoding='utf-8'))
legacy=isinstance(raw,dict) and isinstance(raw.get('verses'),dict)
a=raw if legacy else annotations_store.load(P)
V=a['verses']
bad=[]
for vid,items in D.items():
    assert 1<=len(items)<=4,(vid,len(items))
    for n in items:
        if not resolve(n): bad.append((vid,n['src'],n['quote'][:40]))
        assert vid==f"{n['s']}:{n['a']}",vid
print('BAD',bad)
if bad: sys.exit(1)
for vid,items in D.items():
    V.setdefault(vid,{})['notes']=[entry(n) for n in items]
if legacy:
    P.write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    changed=[P.name]
else:
    changed=annotations_store.save(a,P)
print('changed files:',changed)
print('applied',len(D))
