# Generates the simple on-road home: React component code (for routes chunk) and matching prerendered HTML.
import json, html, re
BASE='/solar-system-drive/'
esc=lambda t: html.escape(t,quote=False)
class B:   # base-path asset url
    def __init__(s,p): s.p=p
class L:   # internal router link
    def __init__(s,to): s.to=to
class RAW:
    def __init__(s,js): s.js=js
def el(tag,cls=None,*ch,**at):
    return dict(tag=tag,cls=cls,ch=list(ch),at=at)
ARROW_SVG='<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-chevron-right size-5 shrink-0 text-muted-foreground home-chev" aria-hidden="true"><path d="m9 18 6-6-6-6"></path></svg>'
CHEV=dict(tag='__chev')
PIN_SVG='<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-locate-fixed size-5" aria-hidden="true"><line x1="2" x2="5" y1="12" y2="12"></line><line x1="19" x2="22" y1="12" y2="12"></line><line x1="12" x2="12" y1="2" y2="5"></line><line x1="12" x2="12" y1="19" y2="22"></line><circle cx="12" cy="12" r="7"></circle><circle cx="12" cy="12" r="3"></circle></svg>'
PIN=dict(tag='__pin')

# ---- data
from data import PLANETS, POS
BOARDS=[]
for k,name,img,dist,bs in PLANETS:
    for lab,slug in bs: BOARDS.append([name if k!='earth' else 'Earth',lab,POS[slug][0],POS[slug][1],slug])

CSS=("@media (prefers-reduced-motion:no-preference){.home-chev{transition:transform .15s}}.home-sum{list-style:none}.home-sum::-webkit-details-marker{display:none}"
 "details[open]>.home-sum .home-chev{transform:rotate(90deg)}.home-row{min-height:5rem}.home-thumb{width:3.75rem;height:3.75rem}.home-btn{min-height:3.5rem}"
 ".home-near{min-height:4rem}.home-hero{padding-bottom:1.5rem}.home-out:empty{display:none}")

CARD='rounded-xl bg-card shadow-[var(--shadow-border)]'
def planet_row(k,name,img,dist,bs):
    thumb=el('img','home-thumb shrink-0 rounded-lg object-cover img-frame',src=B(img if img.startswith('objects/') else 'images/'+img),alt='',width='60',height='60',loading='lazy')
    title=el('span','min-w-0 flex-1',el('span','block font-display text-3xl tracking-[0.08em]',name),
             el('span','block text-sm text-muted-foreground',dist+(' · %d boards'%len(bs) if len(bs)>1 else '')))
    if len(bs)==1:
        return el('li',None,el('a',f'home-row flex items-center gap-4 px-4 py-3 hover:bg-secondary {CARD}',thumb,title,CHEV,href=B('objects/'+bs[0][1]+'/')))
    lis=[el('li',None,el('a','home-btn flex items-center justify-between gap-3 px-4 py-3 text-base hover:bg-secondary',el('span',None,lab),el('span','inline-flex shrink-0 items-center gap-1 text-xs text-primary','View card'),href=B('objects/'+s+'/'))) for lab,s in bs]
    return el('li',None,el('details',CARD+' overflow-hidden',
        el('summary','home-sum home-row flex cursor-pointer items-center gap-4 px-4 py-3 hover:bg-secondary',thumb,title,CHEV),
        el('ul','divide-y divide-border border-t border-border',*lis)))

def linkbtn(to,label,outline=True):
    return el(L(to) if isinstance(to,str) and to.startswith('/') else 'a','home-btn inline-flex items-center justify-center rounded-md border border-border px-4 text-sm font-medium hover:bg-secondary',label,to=to) 

def tree():
    near_btn=el('button','home-near inline-flex w-full items-center justify-center gap-3 rounded-md bg-primary px-6 text-lg font-medium text-primary-foreground hover:bg-primary/90',PIN,'Nearest board to me',type='button',id='near-btn',onClick=RAW('NEAR'))
    secondary=[('/journey','The ten worlds'),('/scenic','Routes'),('/country','Country'),('/park','The Park'),('/tips','Tips')]
    sec=[el(L(t),'home-btn flex items-center justify-center rounded-md border border-border px-4 text-sm font-medium hover:bg-secondary',lbl,to=t) for t,lbl in secondary]
    sec.append(el('a','home-btn flex items-center justify-center rounded-md border border-border px-4 text-sm font-medium hover:bg-secondary','Download the guide',href=B('solar-system-drive-guide.pdf'),download=True))
    sec.append(el('a','home-btn flex items-center justify-center rounded-md border border-border px-4 text-sm font-medium hover:bg-secondary','All board pages',href=B('objects/')))
    return [
     el('style',None,CSS),
     el('section','mx-auto max-w-6xl px-4 pt-10 sm:px-6 home-hero',
        el('p','text-xs tracking-[0.28em] text-primary uppercase','Dark Sky Hub · Coonabarabran NSW'),
        el('h1','mt-3 text-5xl leading-[0.95] sm:text-7xl','Solar System Drive'),
        el('p','mt-3 max-w-xl text-base text-muted-foreground','Tap a world to read its card and find its board. The Sun is at Siding Spring Observatory, and every kilometre you drive is 38 million kilometres of space.'),
        el('div','mt-6 max-w-xl',near_btn,
           el('p','mt-2 text-xs text-muted-foreground','Uses your device’s location, on this device only. Your location is not sent anywhere.'),
           el('div','home-out mt-4 rounded-xl bg-card px-4 py-4 text-sm shadow-[var(--shadow-border)]',**{'id':'near-out','aria-live':'polite'}))),
     el('section','mx-auto max-w-6xl px-4 pt-8 pb-10 sm:px-6',
        el('h2','text-3xl','The planets'),
        el('ul','mt-4 grid max-w-3xl gap-3',*[planet_row(*p) for p in PLANETS])),
     el('section','border-t border-border bg-card',el('div','mx-auto max-w-6xl px-4 py-10 sm:px-6',
        el('h2','text-3xl','More about the Drive'),
        el('div','mt-4 grid max-w-3xl grid-cols-2 gap-3',*sec))),
    ]

# ---- emit HTML
VOID={'img','br','input'}
def attr_html(k,v):
    if isinstance(v,B): v=BASE+v.p
    if isinstance(v,L): v=BASE+v.to.lstrip('/')
    if k=='to': return None
    if k=='onClick': return None
    if v is True: return k
    return f'{k}="{html.escape(str(v),quote=True)}"'
def to_html(n):
    if isinstance(n,str): return esc(n)
    if n is CHEV: return ARROW_SVG
    if isinstance(n,dict) and n['tag']=='style': return '<style>'+n['ch'][0]+'</style>'
    if n is PIN: return PIN_SVG
    tag=n['tag']; at=dict(n['at'])
    if isinstance(tag,L):
        at['href']=BASE+tag.to.lstrip('/'); tag='a'
    parts=[]
    if n['cls']: parts.append(f'class="{n["cls"]}"')
    for k,v in at.items():
        a=attr_html(k,v)
        if a: parts.append(a)
    s=f'<{tag}'+(' '+' '.join(parts) if parts else '')+'>'
    if tag in VOID: return s
    return s+''.join(to_html(c) for c in n['ch'])+f'</{tag}>'
# ---- emit JS
def js_str(s): return json.dumps(s,ensure_ascii=False)
ICON_CHEV='(0,f.jsx)(CHEVICON,{className:`size-5 shrink-0 text-muted-foreground home-chev`,"aria-hidden":`true`})'
def to_js(n,icons):
    if isinstance(n,str): return js_str(n)
    if n is CHEV: return f'(0,f.jsx)({icons["chev"]},{{className:"size-5 shrink-0 text-muted-foreground home-chev","aria-hidden":"true"}})'
    if n is PIN: return f'(0,f.jsx)({icons["pin"]},{{className:"size-5","aria-hidden":"true"}})'
    tag=n['tag']; props=[]
    isL=isinstance(tag,L)
    if n['cls']: props.append('className:'+js_str(n['cls']))
    for k,v in n['at'].items():
        key={'aria-live':'"aria-live"','download':'download'}.get(k,k)
        if k=='to': continue
        if isinstance(v,B): val=f'a({js_str(v.p)})'
        elif isinstance(v,RAW): val=v.js
        elif v is True: val='!0'
        else: val=js_str(str(v))
        props.append(f'{key}:{val}')
    if isL: props.insert(0,'to:'+js_str(tag.to))
    ch=n['ch']
    ctag='s' if isL else js_str(tag)
    if ch:
        if len(ch)==1: props.append('children:'+to_js(ch[0],icons))
        else: props.append('children:['+','.join(to_js(c,icons) for c in ch)+']')
        fn='jsxs' if len(ch)>1 else 'jsx'
    else: fn='jsx'
    return f'(0,f.{fn})({ctag},{{'+','.join(props)+'})'

# ---- nearest board logic (runs on the device only; nothing is sent anywhere)
def near_js(bu):
    boards=json.dumps(BOARDS,ensure_ascii=False,separators=(',',':'))
    return ("var _bu="+bu+",_B="+boards+";"
 "function _hv(a,b,c,d){var r=Math.PI/180,x=(c-a)*r,y=(d-b)*r,h=Math.sin(x/2)*Math.sin(x/2)+Math.cos(a*r)*Math.cos(c*r)*Math.sin(y/2)*Math.sin(y/2);return 12742*Math.asin(Math.sqrt(h))}"
 "function _dir(a,b,c,d){var r=Math.PI/180,y=Math.sin((d-b)*r)*Math.cos(c*r),x=Math.cos(a*r)*Math.sin(c*r)-Math.sin(a*r)*Math.cos(c*r)*Math.cos((d-b)*r),t=(Math.atan2(y,x)/r+360)%360;return[\"north\",\"north-east\",\"east\",\"south-east\",\"south\",\"south-west\",\"west\",\"north-west\"][Math.round(t/45)%8]}"
 "function _km(d){return d<10?d.toFixed(1):String(Math.round(d))}"
 "function _near(){var o=document.getElementById(\"near-out\");if(!o)return;"
 "if(!navigator.geolocation){o.textContent=\"This device cannot share its location. Choose a planet below.\";return}"
 "o.textContent=\"Finding your position...\";"
 "navigator.geolocation.getCurrentPosition(function(p){var la=p.coords.latitude,lo=p.coords.longitude,l=_B.map(function(x){return{x:x,d:_hv(la,lo,x[2],x[3]),w:_dir(la,lo,x[2],x[3])}}).sort(function(m,n){return m.d-n.d}).slice(0,3);"
 "o.textContent=\"\";var h=document.createElement(\"p\");h.className=\"text-xs tracking-[0.2em] text-muted-foreground uppercase\";h.textContent=\"Nearest board\";o.appendChild(h);"
 "var n=l[0],t=document.createElement(\"p\");t.className=\"mt-1 font-display text-3xl tracking-[0.08em]\";t.textContent=n.x[0];o.appendChild(t);"
 "var s=document.createElement(\"p\");s.className=\"text-muted-foreground\";s.textContent=n.x[1]+\", about \"+_km(n.d)+\" km to the \"+n.w+\" in a straight line\";o.appendChild(s);"
 "var k=document.createElement(\"a\");k.href=_bu(\"objects/\"+n.x[4]+\"/\");k.className=\"home-btn mt-3 flex items-center justify-center rounded-md border border-primary px-4 text-sm font-medium text-primary hover:bg-secondary\";k.textContent=\"Open the \"+n.x[0]+\" card\";o.appendChild(k);"
 "var u=document.createElement(\"ul\");u.className=\"mt-4 divide-y divide-border border-t border-border\";l.slice(1).forEach(function(m){var i=document.createElement(\"li\"),a=document.createElement(\"a\");a.href=_bu(\"objects/\"+m.x[4]+\"/\");a.className=\"home-btn flex items-center justify-between gap-3 py-2 hover:text-primary\";var q=document.createElement(\"span\");q.textContent=m.x[0]+\", \"+m.x[1];var r=document.createElement(\"span\");r.className=\"shrink-0 text-xs text-muted-foreground\";r.textContent=_km(m.d)+\" km \"+m.w;a.appendChild(q);a.appendChild(r);i.appendChild(a);u.appendChild(i)});o.appendChild(u);"
 "var e=document.createElement(\"p\");e.className=\"mt-3 text-xs text-muted-foreground\";e.textContent=\"Distances are straight lines to the town or stop, so treat them as a guide. Your position stays on this device.\";o.appendChild(e)},"
 "function(){o.textContent=\"Location is off or blocked for this site. Choose a planet below instead.\"},{enableHighAccuracy:!0,timeout:15e3,maximumAge:6e4})}")
