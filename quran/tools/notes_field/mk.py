"""mk.py NAME : builds batches/NAME.py from /tmp/NAME_body.py (D[...] lines) with header+footer."""
import sys
n=sys.argv[1]
body=open(f'/tmp/{n}_body.py',encoding='utf-8').read()
hdr=open('/tmp/hdr.txt',encoding='utf-8').read().rstrip('\n')
ftr=open('/tmp/ftr.txt',encoding='utf-8').read()
if not hdr.rstrip().endswith('D={}'): hdr+='\nD={}'
open(f'batches/{n}.py','w',encoding='utf-8').write(hdr+'\n'+body.rstrip('\n')+'\n'+ftr)
