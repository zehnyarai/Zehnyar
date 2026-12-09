import sys,re
from source_text import T, shia_block
# cand.py src s:a [w] [off]
src=sys.argv[1]; s,a=map(int,sys.argv[2].split(':')); w=int(sys.argv[3]) if len(sys.argv)>3 else 900; off=int(sys.argv[4]) if len(sys.argv)>4 else 0
t=shia_block(src,s,a)[0] if src in('namuneh','mizan','safi') else T(src,s,a)
t=re.sub(r'\[\[.*?\]\]','',t); t=re.sub(r'\s+',' ',t).replace('\u200c','·')
print(f'### {src} {s}:{a} (len {len(t)})\n{t[off:off+w]}\n')
