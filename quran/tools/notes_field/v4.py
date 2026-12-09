import sys,re
from source_text import T, shia_block
S=int(sys.argv[1]); a1,a2=int(sys.argv[2]),int(sys.argv[3]); n=int(sys.argv[4]) if len(sys.argv)>4 else 400
def clean(t): return re.sub(r'\s+',' ',re.sub(r'\[\[.*?\]\]','',t)).replace('\u200c','·').replace('\u200f','')
seen={}
def show(tag,t,key,start=0):
    if key in seen: print(f'  [{tag}] = same block as {seen[key]}'); return
    seen[key]=a; print(f'  [{tag}]',t[start:start+n])
for a in range(a1,a2+1):
    print('=====',S,a)
    for src in ('tabari','kathir','qurtubi'):
        t=clean(T(src,S,a))
        if src=='tabari':
            i=t.find('قال أبو جعفر'); 
            if 0<=i<200: t=t[i+13:]
        show(src,t,(src,t[:60]))
    t=clean(T('saadi',S,a)); m=re.search(r'\{%d(?: ـ \d+)?\}'%a,t); show('saadi',t,('saadi',t[:60],m.start() if m else 0),m.start() if m else 0)
    t,lo,hi=shia_block('safi',S,a); t=clean(t); k=''.join(chr(0x660+int(d)) for d in str(a)); i=t.find('(%s)'%k); show(f'safi {lo}-{hi}',t,('safi',lo,a),max(i,0))
    t,lo,hi=shia_block('namuneh',S,a); t=clean(t); i=t.find('## تفسير'); i=i if i>=0 else t.find('## تفسیر'); show(f'NM {lo}-{hi}',t,('nm',lo),max(i+8,0))
