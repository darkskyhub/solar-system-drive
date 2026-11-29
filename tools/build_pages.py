import re, os, html, json, sys, copy
sys.path.insert(0,'/workspace/ssd-boards/site-src')
from data import CREDITS, LOC, AREA, VNAME, OBJECTS, PHOTO, PHOTO_CREDIT

SITE='/workspace/ssd-boards/site'
B='/solar-system-drive/'
src=open(SITE+'/journey/saturn/index.html').read()   # patched copy, only used for chrome snippets
BASE_URL='https://darkskyhub.github.io/solar-system-drive/'
esc=html.escape

header=src[src.find('<header'):src.find('</header>')+9]
# static page: drop the spotted counter pill (it needs the app's JS state)
header=re.sub(r'<a class="hidden items-center gap-2 rounded-full border border-border.*?</a>','',header,flags=re.S)
footer=src[src.find('<footer'):src.find('</footer>')+9]
footer=footer.replace('Telescope \u2014 the heart','Telescope, the heart')
assert '\u2014' not in footer
BTN_BASE="inline-flex items-center justify-center gap-2 whitespace-nowrap rounded-md text-sm font-medium transition-[color,background-color,transform,opacity] duration-150 ease-[var(--ease-out)] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring/70 disabled:pointer-events-none disabled:opacity-50 [&amp;_svg]:pointer-events-none [&amp;_svg]:size-4 [&amp;_svg]:shrink-0 active:scale-[0.98]"
BTN_PRI=BTN_BASE+" bg-primary text-primary-foreground hover:bg-primary/90 h-11 min-h-11 px-4"
BTN_OUT=BTN_BASE+" border border-border bg-transparent text-foreground hover:bg-secondary h-11 min-h-11 px-4"
EXT_SVG='<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-external-link size-4 text-muted-foreground" aria-hidden="true"><path d="M15 3h6v6"></path><path d="M10 14 21 3"></path><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path></svg>'
ARROW_L='<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-arrow-left" aria-hidden="true"><path d="m12 19-7-7 7-7"></path><path d="M19 12H5"></path></svg>'
ARROW_R='<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-arrow-right" aria-hidden="true"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg>'
H2='text-3xl'
LI_LINK='flex min-h-14 items-center justify-between gap-3 px-4 py-3 text-sm hover:bg-secondary'
UL='divide-y divide-border rounded-xl bg-card shadow-[var(--shadow-border)]'

def maps_url(q): 
    from urllib.parse import quote
    return 'https://www.google.com/maps/search/?api=1&amp;query='+quote(q,safe='')

# resolve clones
OB={}
for o in OBJECTS:
    if 'clone' in o:
        base=copy.deepcopy(OB[o['clone']]); base.update({k:v for k,v in o.items() if k!='clone'}); o=base
    OB[o['slug']]=o
ORDER=[o['slug'] for o in OBJECTS]
SIBS={}
for _s in ORDER: SIBS.setdefault(OB[_s]['obj'],[]).append(_s)
SIBS={k:v for k,v in SIBS.items() if len(v)>1}
NUMW={2:'two',3:'three',4:'four',5:'five'}
def label(x): return x['title']+', '+VNAME[x['slug']] if x['obj'] in SIBS else x['short']

def p(t,cls='mt-3 text-muted-foreground'): return f'<p class="{cls}">{esc(t)}</p>'

def credit_line(key):
    t,a,u=CREDITS[key]
    return f'{esc(t)}. Image: {esc(a)}, public domain. <a class="text-primary underline-offset-4 hover:underline" href="{u}" target="_blank" rel="noreferrer">Source</a>'

def page(o):
    slug=o['slug']; ob=o['obj']; L=LOC[o['loc']]
    url=BASE_URL+'objects/'+slug+'/'
    sibs=SIBS.get(ob,[]); is_saturn=len(sibs)>1
    title=o['title']
    desc=o['lead'] if len(o['lead'])<200 else o['lead'][:197]+'...'
    ttl=f"{title} | Solar System Drive"
    hero='/solar-system-drive/objects/img/'+o.get('hero_k',ob+'-hero')+'.svg'
    i=ORDER.index(slug); prev=OB[ORDER[i-1]] if i>0 else None; nxt=OB[ORDER[i+1]] if i<len(ORDER)-1 else None
    head=f'''<!DOCTYPE html><html lang="en-AU" class="dark"><head><meta charSet="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"/><link rel="preload" as="image" href="/solar-system-drive/images/dsh-coin.jpg"/><link rel="preload" as="image" href="{hero}"/><link rel="stylesheet" href="/solar-system-drive/assets/styles-Bf04C3vN.css" data-precedence="default"/><title>{esc(ttl)}</title><meta name="description" content="{esc(desc)}"/><meta property="og:title" content="{esc(ttl)}"/><meta property="og:description" content="{esc(desc)}"/><meta property="og:type" content="article"/><meta property="og:url" content="{url}"/><meta property="og:image" content="{BASE_URL}og.jpg"/><link rel="canonical" href="{url}"/><style>.obj-aspect{{aspect-ratio:4/3}}.obj-wrap{{white-space:normal;height:auto;padding-top:.5rem;padding-bottom:.5rem;line-height:1.25}}@media(min-width:48rem){{.obj-md-center{{align-items:center}}}}</style><meta name="theme-color" content="#07090f"/><meta name="color-scheme" content="dark"/><meta name="application-name" content="Solar System Drive"/><meta name="apple-mobile-web-app-title" content="Drive"/><meta name="apple-mobile-web-app-capable" content="yes"/><meta name="apple-mobile-web-app-status-bar-style" content="black"/><link rel="icon" type="image/svg+xml" href="/solar-system-drive/favicon.svg"/><link rel="icon" type="image/png" sizes="32x32" href="/solar-system-drive/favicon-32.png"/><link rel="apple-touch-icon" href="/solar-system-drive/apple-touch-icon.png"/><link rel="manifest" href="/solar-system-drive/manifest.webmanifest"/><script data-goatcounter="https://darkskyhub.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script></head>'''
    # --- hero
    heroblk=f'''<div class="mx-auto grid max-w-6xl gap-10 px-4 py-10 sm:px-6 lg:grid-cols-[1.1fr_0.9fr] lg:items-start"><div><div class="overflow-hidden rounded-xl"><img src="{hero}" alt="{esc(title)}, image from NASA" class="img-frame w-full object-cover"/></div><p class="mt-3 text-xs text-muted-foreground">{credit_line(ob+'-hero')}</p></div><div><p class="text-xs tracking-[0.22em] text-primary uppercase">{esc(o['kicker'])}</p><h1 class="mt-3 text-6xl sm:text-7xl">{esc(title)}</h1>{p(o['lead'],'mt-5 text-muted-foreground')}<div class="mt-8 flex flex-wrap gap-3"><a class="{BTN_PRI}" href="/solar-system-drive/">Open the full app</a><a class="{BTN_OUT}" href="/solar-system-drive/objects/">All worlds</a></div></div></div>'''
    facts=[('Type',o['kind']),('Distance',o['au']),('Diameter',o['diameter']),('Orbit',o['orbit']),('Moons',o['moons']),('Model size',o['model']),('On the Drive',o['drive']),('Found',o['found'])]
    dl=''.join(f'<div class="px-4 py-6 sm:px-6"><dt class="text-xs tracking-[0.16em] text-muted-foreground uppercase">{esc(k)}</dt><dd class="mt-2 text-sm">{esc(v)}</dd></div>' for k,v in facts)
    factsblk=f'<section class="border-y border-border bg-card"><dl class="mx-auto grid max-w-6xl grid-cols-2 gap-px sm:grid-cols-4">{dl}</dl></section>'
    # --- left column
    left=f'<h2 class="{H2}">What it is</h2>'+''.join(p(t) for t in o['what'])
    mis=''.join(f'<li class="px-4 py-3 text-sm"><span class="block text-foreground">{esc(n)}</span><span class="mt-1 block text-muted-foreground">{esc(d)}</span></li>' for n,d in o['missions'])
    left+=f'<h2 class="mt-10 {H2}">Spacecraft that studied it</h2><ul class="mt-3 {UL}">{mis}</ul>'
    hist=''.join(f'<li class="px-4 py-3 text-sm"><span class="block text-foreground">{esc(y)}</span><span class="mt-1 block text-muted-foreground">{esc(d)}</span></li>' for y,d in o['history'])
    left+=f'<h2 class="mt-10 {H2}">Discovery and exploration</h2><ul class="mt-3 {UL}">{hist}</ul>'
    # --- right column
    right=f'<h2 class="{H2}">Why it matters</h2>'+''.join(p(t) for t in o['matters'])
    right+=f'<h2 class="mt-10 {H2}">Scale and real distance</h2><dl class="mt-3 grid gap-px rounded-xl bg-card shadow-[var(--shadow-border)]"><div class="px-4 py-4"><dt class="text-xs tracking-[0.16em] text-muted-foreground uppercase">On the Drive</dt><dd class="mt-2 text-sm">{esc(o["scale"])}</dd></div><div class="px-4 py-4"><dt class="text-xs tracking-[0.16em] text-muted-foreground uppercase">In space</dt><dd class="mt-2 text-sm">{esc(o["real"])}</dd></div><div class="px-4 py-4"><dt class="text-xs tracking-[0.16em] text-muted-foreground uppercase">Scale</dt><dd class="mt-2 text-sm">1 to 38 million. 1 AU, the distance from Earth to the Sun, is 3.94 km on the Drive.</dd></div></dl>'
    q=L['maps']
    mq=q if re.match(r'^-?\d',q) else q
    right+=f'<h2 class="mt-10 {H2}">Where to look</h2><p class="mt-3 text-sm text-muted-foreground">{(f"This is one of {NUMW[len(sibs)]} {title} boards" + (", each near Coonabarabran. " if ob=='saturn' else ". ")) if is_saturn else ""}The board is a large dark blue billboard beside the road. Look for the planet name and the scale distance.</p><ul class="mt-6 {UL}"><li><a href="{maps_url(mq)}" target="_blank" rel="noreferrer" class="{LI_LINK}"><span><span class="block text-foreground">{esc(L["label"])}</span><span class="text-xs text-muted-foreground">{esc(L["note"])}</span></span><span class="inline-flex shrink-0 items-center gap-1 text-xs text-primary">Open in Maps{EXT_SVG}</span></a></li></ul>'
    jpg='/solar-system-drive/objects/photos/'+slug+'.jpg'
    alt_src=('/solar-system-drive/'+PHOTO[slug]) if PHOTO.get(slug) else None
    # a real .jpg dropped at objects/photos/<slug>.jpg is tried first, then the packaged photo, then the figure is removed
    onerr=(f"this.onerror=function(){{this.parentNode.remove()}};this.src='{alt_src}'") if alt_src else "this.parentNode.remove()"
    cred=PHOTO_CREDIT.get(slug)
    cap=f'The board at {esc(L["label"])}.'+(f' Image: {esc(cred)}.' if cred else '')
    right+=f'<figure class="mt-6 overflow-hidden rounded-xl bg-card shadow-[var(--shadow-border)]"><img src="{jpg}" alt="The {esc(title)} board at {esc(L["label"])}" loading="lazy" class="img-frame w-full object-cover" onerror="{onerr}"/><figcaption class="px-4 py-3 text-xs text-muted-foreground">{cap}</figcaption></figure>'
    if is_saturn:
        others=''.join(f'<li><a href="/solar-system-drive/objects/{s}/" class="{LI_LINK}"><span class="block text-foreground">{esc(title+", "+n)}</span><span class="inline-flex shrink-0 items-center gap-1 text-xs text-primary">View page{ARROW_R.replace("lucide lucide-arrow-right","lucide lucide-arrow-right size-4 text-muted-foreground")}</span></a></li>' for s,n in [(z,VNAME[z]) for z in sibs] if s!=slug)
        right+=f'<p class="mt-6 text-sm text-muted-foreground">The other {NUMW[len(sibs)-1]} {title} board{'s' if len(sibs)>2 else ''}:</p><ul class="mt-3 {UL}">{others}</ul>'
    right+=p('Coverage can be patchy in this area. Open the full Solar System Drive app once on a good connection and it keeps working offline.','mt-3 text-sm text-muted-foreground')
    right+=f'<h2 class="mt-10 {H2}">About the area</h2>'+''.join(p(t) for t in AREA[o['loc']])
    main_cols=f'<section class="mx-auto grid max-w-6xl gap-10 px-4 py-14 sm:px-6 lg:grid-cols-2"><div>{left}</div><div>{right}</div></section>'
    # --- mission images
    fig=lambda k,cap:f'<figure class="overflow-hidden rounded-xl bg-card shadow-[var(--shadow-border)]"><img src="/solar-system-drive/objects/img/{k}.svg" alt="{esc(CREDITS[k][0])}" loading="lazy" class="img-frame obj-aspect w-full object-cover"/><figcaption class="px-4 py-3 text-xs text-muted-foreground"><span class="block text-sm text-foreground">{esc(cap)}</span>{credit_line(k)}</figcaption></figure>'
    imgs=f'<section class="mx-auto max-w-6xl px-4 pb-14 sm:px-6"><h2 class="{H2}">The spacecraft and its rocket</h2><div class="mt-6 grid gap-6 sm:grid-cols-2">{fig(o.get("craft_k",ob+"-craft"),"Spacecraft: "+o["feat"])}{fig(o.get("rocket_k",ob+"-rocket"),"Launch rocket: "+o["feat_rocket"])}</div></section>'
    cta=f'<section class="border-y border-border bg-card"><div class="mx-auto flex max-w-6xl flex-col gap-4 px-4 py-10 sm:px-6 md:flex-row obj-md-center md:justify-between"><div><h2 class="{H2}">The full Solar System Drive</h2><p class="mt-2 max-w-xl text-sm text-muted-foreground">Routes, every board, tips and the rest of the solar system. Add it to your Home Screen and it works without a signal.</p></div><a class="{BTN_PRI}" href="/solar-system-drive/">Open the full app</a></div></section>'
    def navbtn(x,dirn):
        s=f"/solar-system-drive/objects/{x['slug']}/"; lab=label(x)
        return f'<a href="{s}" class="{BTN_OUT} obj-wrap">{ARROW_L+esc(lab) if dirn=="prev" else esc(lab)+ARROW_R}</a>'
    nav=f'<nav class="mx-auto flex max-w-6xl items-center justify-between gap-4 px-4 py-14 sm:px-6" aria-label="Adjacent worlds">{navbtn(prev,"prev") if prev else "<span></span>"}{navbtn(nxt,"next") if nxt else "<span></span>"}</nav>'
    mobile_js=MENU_JS
    body=f'''<body><div class="flex min-h-dvh flex-col star-wash"><a href="#main" class="sr-only focus:not-sr-only focus:absolute focus:top-4 focus:left-4 focus:z-50 focus:rounded-md focus:bg-primary focus:px-3 focus:py-2 focus:text-primary-foreground">Skip to content</a>{header}<main id="main" class="flex-1"><article>{heroblk}{factsblk}{main_cols}{imgs}{cta}{nav}</article></main>{footer}</div>{mobile_js}</body></html>'''
    return head+body

MENU_JS='''<script>(function(){var b=document.querySelector('button[aria-controls="mobile-nav"]');if(!b)return;var items=[["Journey","journey"],["Routes","scenic"],["Country","country"],["The Park","park"],["Tips","tips"]];var menu='<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-menu" aria-hidden="true"><path d="M4 12h16"></path><path d="M4 18h16"></path><path d="M4 6h16"></path></svg>';var x='<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-x" aria-hidden="true"><path d="M18 6 6 18"></path><path d="m6 6 12 12"></path></svg>';b.addEventListener('click',function(){var n=document.getElementById('mobile-nav');if(n){n.remove();b.setAttribute('aria-expanded','false');b.setAttribute('aria-label','Open menu');b.innerHTML=menu;return}n=document.createElement('nav');n.id='mobile-nav';n.className='border-t border-border px-4 py-3 lg:hidden';n.setAttribute('aria-label','Mobile');var d=document.createElement('div');d.className='mx-auto flex max-w-6xl flex-col';items.forEach(function(i){var a=document.createElement('a');a.href='/solar-system-drive/'+i[1];a.className='flex min-h-11 items-center text-sm';a.textContent=i[0];d.appendChild(a)});n.appendChild(d);document.querySelector('header').appendChild(n);b.setAttribute('aria-expanded','true');b.setAttribute('aria-label','Close menu');b.innerHTML=x});if('serviceWorker' in navigator){navigator.serviceWorker.register('/solar-system-drive/sw.js',{scope:'/solar-system-drive/'}).catch(function(){})}})();</script>'''

def index_page():
    ttl='All worlds | Solar System Drive'
    desc='Knowledge pages for the planets and boards on the Solar System Drive, with the spacecraft, rockets and history behind each one.'
    items=''
    for s in ORDER:
        o=OB[s]; L=LOC[o['loc']]
        name=label(o)
        items+=f'<li><a href="/solar-system-drive/objects/{s}/" class="{LI_LINK}"><span><span class="block text-foreground">{esc(name)}</span><span class="text-xs text-muted-foreground">{esc(L["label"])} · {esc(o["drive"])}</span></span><span class="inline-flex shrink-0 items-center gap-1 text-xs text-primary">View page{ARROW_R.replace("lucide lucide-arrow-right","lucide lucide-arrow-right size-4 text-muted-foreground")}</span></a></li>'
    head=f'''<!DOCTYPE html><html lang="en-AU" class="dark"><head><meta charSet="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"/><link rel="preload" as="image" href="/solar-system-drive/images/dsh-coin.jpg"/><link rel="stylesheet" href="/solar-system-drive/assets/styles-Bf04C3vN.css" data-precedence="default"/><title>{ttl}</title><meta name="description" content="{desc}"/><meta name="theme-color" content="#07090f"/><meta name="color-scheme" content="dark"/><meta name="application-name" content="Solar System Drive"/><meta name="apple-mobile-web-app-title" content="Drive"/><meta name="apple-mobile-web-app-capable" content="yes"/><meta name="apple-mobile-web-app-status-bar-style" content="black"/><link rel="icon" type="image/svg+xml" href="/solar-system-drive/favicon.svg"/><link rel="icon" type="image/png" sizes="32x32" href="/solar-system-drive/favicon-32.png"/><link rel="apple-touch-icon" href="/solar-system-drive/apple-touch-icon.png"/><link rel="manifest" href="/solar-system-drive/manifest.webmanifest"/><script data-goatcounter="https://darkskyhub.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script></head>'''
    main=f'<article><div class="mx-auto max-w-6xl px-4 py-10 sm:px-6"><p class="text-xs tracking-[0.22em] text-primary uppercase">Knowledge pages</p><h1 class="mt-3 text-6xl sm:text-7xl">All worlds</h1><p class="mt-5 max-w-2xl text-muted-foreground">One page for each board you can scan on the Drive. Each covers what the world is, the spacecraft and rockets that studied it, its history, and where to find the board.</p><ul class="mt-8 {UL}">{items}</ul><div class="mt-8"><a class="{BTN_OUT}" href="/solar-system-drive/journey">The ten worlds in the app</a></div></div></article>'
    return head+f'<body><div class="flex min-h-dvh flex-col star-wash"><a href="#main" class="sr-only focus:not-sr-only focus:absolute focus:top-4 focus:left-4 focus:z-50 focus:rounded-md focus:bg-primary focus:px-3 focus:py-2 focus:text-primary-foreground">Skip to content</a>{header}<main id="main" class="flex-1">{main}</main>{footer}</div>{MENU_JS}</body></html>'

if __name__=='__main__':
    os.makedirs(SITE+'/objects',exist_ok=True)
    for s in ORDER:
        d=f'{SITE}/objects/{s}'; os.makedirs(d,exist_ok=True)
        t=page(OB[s]); open(d+'/index.html','w').write(t)
    open(SITE+'/objects/index.html','w').write(index_page())
    print('built',len(ORDER),'pages + index')
