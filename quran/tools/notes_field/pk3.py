import sys,re
from source_text import T,shia_block
# pk3.py src s a "regex" [w] [n]
src,s,a,pat=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; w=int(sys.argv[5]) if len(sys.argv)>5 else 350; n=int(sys.argv[6]) if len(sys.argv)>6 else 1
t=shia_block(src,s,a)[0] if src in('namuneh','mizan','safi') else T(src,s,a)
t=re.sub(r'\[\[.*?\]\]','',t); t=re.sub(r'\s+',' ',t).replace('\u200c','·').replace('\u200f','')
for m in list(re.finditer(pat,t))[:n]: print(f'## {src}{s}:{a}@{m.start()}:',t[max(0,m.start()-20):m.start()+w]);print()
