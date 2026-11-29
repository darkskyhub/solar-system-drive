"""Points the planet-level pictures (journey hero, journey list, app data) at the board photo named in
boards.json home.<planet>.hero_board. Safe to run again: it only replaces the original comic-sketch file names."""
import glob, os
from data import HERO, HERO_OLD
S='/workspace/ssd-boards/site/'
files=glob.glob(S+'journey/**/index.html',recursive=True)+[S+'404.html',S+'assets/index-uwWco93A.js',S+'sw.js']
n=0
for f in files:
    b=open(f,'rb').read(); o=b
    for k,slug in HERO.items():
        old=HERO_OLD[k].encode(); new=('objects/photos/%s.svg'%slug).encode()
        b=b.replace(old,new)
    if b!=o: open(f,'wb').write(b); n+=1; print('updated',os.path.relpath(f,S))
print('planet photos applied to',n,'files')
