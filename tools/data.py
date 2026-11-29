# Loads boards.json (the single data file) and exposes the structures the page template and the home generator use.
import json, os
DATA=os.environ.get('SSD_DATA','/workspace/ssd-boards/ssd-data/boards.json')
D=json.load(open(DATA,encoding='utf-8'))
CREDITS={k:tuple(v) for k,v in D['credits'].items()}
LOC={b['slug']:dict(label=b['label'],note=b['note'],maps=b['maps']) for b in D['boards']}
AREA={b['slug']:b['area'] for b in D['boards']}
VNAME={b['slug']:b['name'] for b in D['boards'] if b.get('name')}
PHOTO={b['slug']:b.get('photo') for b in D['boards']}
PHOTO_CREDIT={b['slug']:b.get('photo_credit') for b in D['boards']}
POS={b['slug']:(b['lat'],b['lon']) for b in D['boards']}
OBJECTS=[]
for b in D['boards']:
    o=dict(D['objects'][b['object']]); im=o.pop('images')
    o.update(slug=b['slug'],obj=b['object'],loc=b['slug'],hero_k=im['hero'],craft_k=im['craft'],rocket_k=im['rocket'])
    if b.get('name'): o['vname']=b['name']
    OBJECTS.append(o)
PLANETS=[]
for k in D['home_order']:
    h=D['home'][k]; bs=[(b['home_label'],b['slug']) for b in D['boards'] if b['object']==k]
    hb=h.get('hero_board')
    img=('objects/photos/thumbs/%s.svg'%hb) if hb and PHOTO.get(hb) else h['image'].split('/')[-1]
    PLANETS.append((k,h['name'],img,h['distance'],bs))
HERO={k:D['home'][k]['hero_board'] for k in D['home_order'] if D['home'][k].get('hero_board') and PHOTO.get(D['home'][k]['hero_board'])}
HERO_OLD={k:D['home'][k]['image'] for k in HERO}
