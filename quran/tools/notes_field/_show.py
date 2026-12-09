import re,sys
from source_text import T, shia_block
def cl(x): return re.sub(r'\s+',' ',re.sub(r'\[\[.*?\]\]','',x)).replace('\u200c','·')
a1,a2,w=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); skip=int(sys.argv[4]) if len(sys.argv)>4 else 0
srcs=sys.argv[5].split(',') if len(sys.argv)>5 else ['tabari','kathir','qurtubi','saadi','safi','namuneh']
for a in range(a1,a2+1):
    print('=====',a)
    seen=set()
    for s in srcs:
        try:
            if s in('safi','namuneh','mizan'): t,lo,hi=shia_block(s,3,a)
            else: t=T(s,3,a)
        except Exception as e: continue
        t=cl(t)
        k=(s,t[:50])
        if k in seen: continue
        seen.add(k)
        if s=='safi' or s=='namuneh': 
            i=0 if s=='safi' else t.find('## تفسير')
            print(f'[{s}]',t[max(i,0)+skip:max(i,0)+skip+w]);continue
        print(f'[{s}]',t[skip:skip+w])
