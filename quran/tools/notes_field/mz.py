import sys,re
from source_text import shia_block
S=int(sys.argv[1]); a=int(sys.argv[2]); w=int(sys.argv[3]) if len(sys.argv)>3 else 160
t,lo,hi=shia_block('mizan',S,a); t=re.sub(r'\s+',' ',t).replace('\u200c','·').replace('\u200f','')
print('BLOCK',lo,hi,len(t))
for m in re.finditer(r'#{3,4} ',t): print(m.start(),t[m.start():m.start()+w])
