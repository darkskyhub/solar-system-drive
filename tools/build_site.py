"""One command rebuild: python3 build_site.py
Reads boards.json (single data file), writes /objects/<slug>/ pages, /objects/ index, the home list, the
nearest-board data and the service worker shell list. Add a board = add an entry to boards.json."""
import subprocess, sys, re
S='/workspace/ssd-boards/site/'
subprocess.check_call([sys.executable,'build_pages.py'])
subprocess.check_call([sys.executable,'regen_home.py'])
import data
sw=open(S+'sw.js',encoding='utf-8').read()
missing=[b['slug'] for b in data.D['boards'] if f'"objects/{b["slug"]}"' not in sw]
if missing:
    sw=sw.replace('  "park",\n',''.join(f'  "objects/{m}",\n' for m in missing)+'  "park",\n',1)
    open(S+'sw.js','w',encoding='utf-8').write(sw); print('added to service worker shell:',missing)
print('site built')
