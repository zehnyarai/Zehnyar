import sys,re
from source_text import *
a1,a2=int(sys.argv[1]),int(sys.argv[2]); w=int(sys.argv[3]) if len(sys.argv)>3 else 230
for a in range(a1,a2+1):
    t,lo,hi=shia_block('namuneh',2,a); m=re.search(r'(?<!\d)%d- '%a,t)
    print('NM',a,f'[{lo}-{hi}]',t[m.start():m.start()+w].replace('\n',' ') if m else None)
