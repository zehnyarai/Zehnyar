import sys,re
from source_text import *
# usage: pk.py src a "regex" [w] [n]   (works for shia & sunni)
src,a,pat=sys.argv[1],int(sys.argv[2]),sys.argv[3]; w=int(sys.argv[4]) if len(sys.argv)>4 else 350; n=int(sys.argv[5]) if len(sys.argv)>5 else 1
t=shia_block(src,2,a)[0] if src in('namuneh','mizan','safi') else T(src,2,a)
for m in list(re.finditer(pat,t))[:n]: print(f'## {src}{a}:',t[max(0,m.start()-30):m.start()+w].replace('\n',' '));print()
