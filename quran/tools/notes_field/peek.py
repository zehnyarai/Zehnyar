"""peek.py SRC S A KEYWORD_REGEX [width] [max]  — show windows of a source block for authoring notes."""
import sys,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from source_text import text_of, shia_block, SHIA
def peek(src,s,a,kw,w=300,mx=2):
    t=text_of(src,s,a)
    rng=shia_block(src,s,a)[1:] if src in SHIA else (a,a)
    n=0
    for m in re.finditer(kw,t):
        print(f'[{src} {s}:{a} block {rng[0]}-{rng[1]} @{m.start()}]',t[max(0,m.start()-w//3):m.end()+w].replace('\n',' ')); print('--'); n+=1
        if n>=mx: break
    if n==0: print(f'[{src} {s}:{a}] no match {kw}')
if __name__=='__main__':
    a=sys.argv; peek(a[1],int(a[2]),int(a[3]),a[4],int(a[5]) if len(a)>5 else 300,int(a[6]) if len(a)>6 else 2)
