"""Strip meta/filler sentences (translation-bracket remarks, counts of fiqh 'masa'il') from batch note texts.
usage: clean_notes.py [--apply]"""
import re,sys,glob,ast
META=re.compile(r'پرانتز|کروشه|از نمونه است|ترجمهٔ نمونه|افزودهٔ نمونه|توضیح نمونه|توضیح در پرانتز|شمارهٔ دستورها|توضیح تاریخی از نمونه')
MAS=re.compile(r'[؛،]?\s*(?:و )?(?:ذیل آیه|برای این آیه|در آن|و در آن)[^.؛]{0,40}مسئله[^.؛]*')
def clean(t):
    ss=re.split(r'(?<=[.؟!])\s+',t.strip()); out=[]
    for s in ss:
        if len(s)<=85 and META.search(s): continue
        out.append(s)
    r=' '.join(out) if out else t
    r2=MAS.sub('',r)
    if r2==r and len(out)==len(ss): return t
    r=r2
    r=re.sub(r'\s+([.،؛])',r'\1',r)
    r=re.sub(r'([،؛])\s*\.',r'.',r)
    if not r.endswith(('.','؟','!',')')): r+='.'
    return r
if __name__=='__main__':
    apply='--apply' in sys.argv; ch=0; tot=0
    for p in sorted(glob.glob('batches/b0*.py')):
        lines=open(p,encoding='utf-8').read().split('\n'); new=[]
        for ln in lines:
            if ln.startswith(" N('"):
                core=ln.strip()
                assert core.endswith('),')
                args,kw=eval(core[:-1].replace('N(','(',1)+'',{}) if False else (None,None)
                call=eval('('+core[2:-2]+',)') if False else None
                tup=eval('_N'+core[1:-1],{'_N':lambda *a,**k:(a,k)}); a,k=tup
                tot+=1
                nt=clean(a[4])
                if nt!=a[4]:
                    ch+=1
                    if not apply and ch<=14: print(a[1],a[2],'\n  -',a[4][-170:],'\n  +',nt[-170:])
                    via=(',via=%r'%k['via']) if k.get('via') else ''
                    ln=" N(%r,%d,%d,%r,%r%s),"%(a[0],a[1],a[2],a[3],nt,via)
            new.append(ln)
        if apply: open(p,'w',encoding='utf-8').write('\n'.join(new))
    print('notes',tot,'changed',ch)
