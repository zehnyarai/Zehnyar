"""brief.py S A [kw]  — compact view of all 7 sources for one verse (authoring aid)."""
import sys,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from source_text import T, text_of, shia_block, SHIA
def clean(t):
    t=re.sub(r'\[\[.*?\]\]','',t,flags=re.S); t=re.sub(r'```[a-z]*','',t); t=re.sub(r'[#*]+','',t)
    return re.sub(r'\s+',' ',t).strip()
def saadi_part(s,a):
    t=T('saadi',s,a); m=re.search(r'\{%d\}'%a,t)
    if not m: return clean(t)
    n=re.search(r'\{%d\}'%(a+1),t[m.end():])
    return clean(t[m.start():m.end()+(n.start() if n else 3000)])
def show(s,a,kw=None,n=650):
    print(f'======== {s}:{a}')
    for src in ('tabari','kathir','qurtubi'):
        print(f'[{src}]',clean(T(src,s,a))[:n])
    print('[saadi]',saadi_part(s,a)[:n])
    for src in ('namuneh','safi'):
        t,lo,hi=shia_block(src,s,a); t=clean(t)
        i=t.find('تفسير') if src=='namuneh' else 0
        print(f'[{src} {lo}-{hi}]',t[max(i,0):max(i,0)+n])
    t,lo,hi=shia_block('mizan',s,a); t=clean(t)
    if kw:
        m=re.search(kw,t); i=m.start() if m else 0
        print(f'[mizan {lo}-{hi} @{i}]',t[max(0,i-100):i+n])
    else: print(f'[mizan {lo}-{hi}]',t[:n])
if __name__=='__main__':
    a=sys.argv; show(int(a[1]),int(a[2]),a[3] if len(a)>3 else None, int(a[4]) if len(a)>4 else 650)
