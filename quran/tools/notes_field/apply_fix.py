"""apply_fix.py FIXFILE : FIX = {(s,a,src): (quote,text[,via])}; rewrites the matching N(...) line in batches/."""
import sys,glob,runpy
FIX=runpy.run_path(sys.argv[1])['FIX']; done=set()
for p in sorted(glob.glob('batches/b0*.py')):
    lines=open(p,encoding='utf-8').read().split('\n'); ch=False
    for i,ln in enumerate(lines):
        if ln.startswith(" N('"):
            a,k=eval('_N'+ln.strip()[1:-1],{'_N':lambda *a,**k:(a,k)})
            key=(a[1],a[2],a[0])
            if key in FIX:
                f=FIX[key]; via=f[2] if len(f)>2 else k.get('via')
                lines[i]=(" N(%r,%d,%d,%r,%r%s),"%(a[0],a[1],a[2],f[0],f[1],(',via=%r'%via) if via else '')).replace(chr(92)+'u200c',chr(0x200c)); ch=True; done.add(key)
    if ch: open(p,'w',encoding='utf-8').write('\n'.join(lines))
print('applied',len(done),'missing',[k for k in FIX if k not in done])
