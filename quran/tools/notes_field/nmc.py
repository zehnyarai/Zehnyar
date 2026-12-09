import sys,re,json
from source_text import shia_block
# usage: nmc.py s a1 a2 ... [-w N]  -> commentary excerpt of Namuneh blocks (ZWNJ shown as ·)
args=sys.argv[1:]; w=1500
if '-w' in args: i=args.index('-w'); w=int(args[i+1]); args=args[:i]+args[i+2:]
s=int(args[0]); seen=set()
for a in map(int,args[1:]):
    t,lo,hi=shia_block('namuneh',s,a)
    if (lo,hi) in seen: continue
    seen.add((lo,hi))
    i=t.find('## تفسير'); 
    if i<0: i=t.find('## تفسیر')
    c=t[i+8:] if i>=0 else t
    c=re.sub(r'\s+',' ',c).replace('\u200c','·').replace('\u200f','¦')
    print(f'##### {s}:{lo}-{hi}  (verses needing: {[x for x in map(int,args[1:]) if lo<=x<=hi]})\n{c[:w]}\n')
