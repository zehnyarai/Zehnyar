import sys,re
from source_text import T, shia_block
a1,a2=int(sys.argv[1]),int(sys.argv[2]); n=int(sys.argv[3]) if len(sys.argv)>3 else 300
def clean(t): return re.sub(r'\[\[.*?\]\]','',t).replace('\n',' ')
for a in range(a1,a2+1):
    print('=====',a)
    for src in ('saadi','kathir','qurtubi','tabari'):
        try:
            t=clean(T(src,2,a))
            if src=='tabari':
                i=t.find('قال أبو جعفر'); t=t[i+13:] if i>=0 else t
            print(f'[{src}]',t[:n])
        except Exception as e: pass
    t,lo,hi=shia_block('safi',2,a); k=''.join(chr(0x660+int(d)) for d in str(a)); i=t.find('(%s)'%k); print(f'[safi {lo}-{hi}]',clean(t[i:i+n+150]))
    t,lo,hi=shia_block('namuneh',2,a); m=re.search(r'(?<!\d)%d- '%a,t); print(f'[NM {lo}-{hi}]',clean(t[m.start():m.start()+n-60]) if m else None)
