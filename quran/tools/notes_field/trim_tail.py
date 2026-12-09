"""trim_tail.py [--apply]: drop short unattributed commentary closing sentences of notes in batches/."""
import glob,re,sys,json
APPLY='--apply' in sys.argv
KEEP=re.compile(r'امامی|شیعی|اهل سنت|سنی|انتساب|اختصاصی|عامه|روایت|طبری|قرطبی|ابن|سعدی|الصافی|المیزان|نمونه|مجمع|قمی|عیاش|امام|کافی|احتجاج|قتاده|مجاهد|سدی|حسن|عطاء|زجاج|قیل|گفته')
SPLIT=re.compile(r'(?<=[.؟!])\s+(?=[^\s(])')
Z=chr(0x200c)
def trim(t):
    for _ in range(2):
        ss=SPLIT.split(t.strip())
        if len(ss)<2: break
        l=ss[-1]
        if len(l)<=80 and not KEEP.search(l) and '«' not in l[:1]:
            t=' '.join(ss[:-1])
        else: break
    return t
dropped=[];n=0
for p in sorted(glob.glob('batches/b0*.py')):
    lines=open(p,encoding='utf-8').read().split('\n');ch=False
    for i,ln in enumerate(lines):
        if ln.startswith(" N('"):
            a,k=eval('_N'+ln.strip()[1:-1],{'_N':lambda *a,**k:(a,k)})
            t=trim(a[4])
            if t!=a[4]:
                n+=1;dropped.append((a[1],a[2],a[0],a[4][len(t):].strip()))
                via=k.get('via')
                lines[i]=(" N(%r,%d,%d,%r,%r%s),"%(a[0],a[1],a[2],a[3],t,(',via=%r'%via) if via else '')).replace(chr(92)+'u200c',Z)
                ch=True
    if ch and APPLY: open(p,'w',encoding='utf-8').write('\n'.join(lines))
print(n); json.dump(dropped,open('/tmp/dropped.json','w'),ensure_ascii=False)
