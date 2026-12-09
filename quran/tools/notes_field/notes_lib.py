import json,sys,os
sys.path.insert(0,os.path.dirname(__file__))
from source_text import T
NAMES={'tabari':'تفسیر طبری','kathir':'تفسیر ابن‌کثیر','qurtubi':'تفسیر قرطبی','saadi':'تفسیر سعدی'}
def N(src,s,a,quote,text,via=None):
    """one note; quote must be verbatim substring of source text for s:a"""
    return dict(src=src,s=s,a=a,quote=quote,text=text,via=via)
def check(notes):
    bad=[]
    for n in notes:
        if n['quote'] not in T(n['src'],n['s'],n['a']): bad.append((n['s'],n['a'],n['src'],n['quote'][:50]))
    return bad
def entry(n):
    name=NAMES[n['src']]+(f" (به نقل از {n['via']})" if n.get('via') else '')
    ev=f"{name}، ذیل {n['s']}:{n['a']}: «{n['quote']}»"
    return dict(text=n['text'],evidence=ev,cite=ev,kind='source-grounded-note',language='fa',
                sourceId=n['src'],quote=n['quote'],
                limit='نکته بر پایهٔ همین عبارتِ منبع آمده؛ دیدگاهِ همان مفسر است، نه اجماع.')

import re,unicodedata
_DIA=re.compile('[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u0640]')
def _norm_map(t):
    out=[];idx=[]
    for i,ch in enumerate(t):
        if _DIA.match(ch): continue
        c={'أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ى':'ي','ة':'ه','ک':'ك','ی':'ي'}.get(ch,ch)
        if c.isspace(): c=' '
        if out and c==' ' and out[-1]==' ': continue
        out.append(c); idx.append(i)
    return ''.join(out),idx
def resolve(n):
    """replace n['quote'] by exact source slice matching its undiacritized form; return True if found"""
    t=T(n['src'],n['s'],n['a'])
    if n['quote'] in t: return True
    nt,idx=_norm_map(t); nq,_=_norm_map(n['quote'])
    nq=nq.strip()
    p=nt.find(nq)
    if p<0: return False
    s=idx[p]; e=idx[p+len(nq)-1]+1
    while e<len(t) and _DIA.match(t[e]): e+=1
    n['quote']=t[s:e]; return True
