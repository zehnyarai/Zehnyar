import json,sys,os
sys.path.insert(0,os.path.dirname(__file__))
from source_text import T, text_of, shia_block, source_provenance, SHIA, OPENITI_RANGE_SOURCES
NAMES={
    'mizan':'تفسیر المیزان',
    'mizan_ar':'تفسیر المیزان (عربی)',
    'namuneh':'تفسیر نمونه',
    'safi':'تفسیر الصافی',
    'tabari':'تفسیر طبری',
    'kathir':'تفسیر ابن‌کثیر',
    'kathir_openiti':'تفسیر ابن‌کثیر (نسخهٔ OpenITI)',
    'qurtubi':'تفسیر قرطبی',
    'saadi':'تفسیر سعدی',
    'tahrir':'التحریر و التنویر (ابن‌عاشور)',
    'zamakhshari':'الکشاف (زمخشری)',
    'razi':'مفاتیح الغیب (فخر رازی)',
    'majma':'مجمع‌البیان (طبرسی)',
    'ar_tusi_tibyan':'التبيان (شیخ طوسی)',
    'ar_fayd_safi':'الصافي (فیض کاشانی)',
}
def N(src,s,a,quote,text,via=None,scope=None,text_src=None):
    """one note; text_src optionally names the exact digital corpus checked for this author"""
    n=dict(src=src,s=s,a=a,quote=quote,text=text,via=via)
    if scope is not None: n['scope']=tuple(scope)
    if text_src is not None: n['text_src']=text_src
    return n

def text_source(n):
    """Return the selected text corpus, which can differ from the author/sourceId."""
    return n.get('text_src', n['src'])

def check(notes):
    bad=[]
    for n in notes:
        if n['quote'] not in text_of(text_source(n),n['s'],n['a']): bad.append((n['s'],n['a'],n['src'],n['quote'][:50]))
    return bad

# Range-loading and interpretive tradition are separate: Kathir's OpenITI text is Sunni.
SHIA_SRC = set(SHIA) | {"majma", "ar_tusi_tibyan", "ar_fayd_safi"}
def entry(n):
    name=NAMES[n['src']]+(f" (به نقل از {n['via']})" if n.get('via') else '')
    loc=f"{n['s']}:{n['a']}"
    text_src=text_source(n)
    if n.get('scope') and text_src in OPENITI_RANGE_SOURCES:
        _,lo,hi=shia_block(text_src,n['s'],n['a'])
        declared=tuple(n['scope'])
        if declared!=(lo,hi):
            raise ValueError(f"OpenITI scope mismatch for {text_src} {loc}: declared {declared}, source marker {(lo,hi)}")
        if lo!=hi: loc=f"{n['s']}:{n['a']} (قطعهٔ مشترک {n['s']}:{lo}–{hi})"
    elif n.get('scope'):
        lo,hi=n['scope']
        if lo!=hi: loc=f"{n['s']}:{n['a']} (مدخل گروهی {n['s']}:{lo}–{hi})"
    elif text_src in SHIA_SRC or text_src in OPENITI_RANGE_SOURCES:
        _,lo,hi=shia_block(text_src,n['s'],n['a'])
        if lo!=hi: loc=f"{n['s']}:{n['a']} (قطعهٔ مشترک {n['s']}:{lo}–{hi})"
    ev=f"{name}، ذیل {loc}: «{n['quote']}»"
    provenance=source_provenance(text_src,n['s'],n['a'])
    if provenance: ev+=' — '+provenance
    return dict(text=n['text'],evidence=ev,cite=ev,kind='source-grounded-note',language='fa',
                sourceId=n['src'],tradition=('shia' if n['src'] in SHIA_SRC else 'sunni'),quote=n['quote'],
                limit='نکته بر پایهٔ همین عبارتِ منبع آمده؛ دیدگاهِ همان مفسر است، نه اجماع.')

import re,unicodedata
_DIA=re.compile('[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u0640]')
def _norm_map(t):
    out=[];idx=[]
    for i,ch in enumerate(t):
        if _DIA.match(ch) or ch in '\u200f\u200e': continue
        c={'\u200c':' ','\u200f':'','\u200e':'','أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ى':'ي','ة':'ه','ک':'ك','ی':'ي'}.get(ch,ch)
        if c.isspace(): c=' '
        if out and c==' ' and out[-1]==' ': continue
        out.append(c); idx.append(i)
    return ''.join(out),idx
def resolve(n):
    """replace n['quote'] by exact source slice matching its undiacritized form; return True if found"""
    t=text_of(text_source(n),n['s'],n['a'])
    if n['quote'] in t: return True
    nt,idx=_norm_map(t); nq,_=_norm_map(n['quote'])
    nq=nq.strip()
    p=nt.find(nq)
    if p<0: return False
    s=idx[p]; e=idx[p+len(nq)-1]+1
    while e<len(t) and _DIA.match(t[e]): e+=1
    n['quote']=t[s:e]; return True
