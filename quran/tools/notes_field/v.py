"""v.py S A1 A2 [n]  compact multi-verse viewer (authoring aid): saadi/kathir/qurtubi/tabari/safi per verse; namuneh once per block."""
import sys,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from source_text import T, shia_block
from brief import clean, saadi_part
def run(s,a1,a2,n=500):
    seen=set()
    for a in range(a1,a2+1):
        print(f'======== {s}:{a}')
        print('[saadi]',saadi_part(s,a)[:n])
        for src,k in (('kathir',n-100),('qurtubi',n-200),('tabari',n-200)):
            print(f'[{src}]',clean(T(src,s,a))[:k])
        t,lo,hi=shia_block('safi',s,a); print(f'[safi {lo}-{hi}]',clean(t)[:n])
        t,lo,hi=shia_block('namuneh',s,a)
        if (lo,hi) not in seen:
            seen.add((lo,hi)); t=clean(t); i=max(t.find('تفسير'),0); print(f'[namuneh {lo}-{hi}]',t[i:i+int(n*2.2)])
if __name__=='__main__':
    a=sys.argv; run(int(a[1]),int(a[2]),int(a[3]),int(a[4]) if len(a)>4 else 500)
