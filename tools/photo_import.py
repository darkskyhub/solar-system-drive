"""Photo import: python3 photo_import.py [photos-in dir]
Reads photo-map.json (file name -> board slug, credit, optional crop), then for each photo:
  - removes EXIF (including any GPS) and fixes rotation,
  - resizes for phones (long side 1000 px, JPEG quality 72),
  - writes /objects/photos/<slug>.svg (full size) and /objects/photos/thumbs/<slug>.svg (240 px square),
  - records photo and photo_credit on the board in the master data file (boards.json).
Images are wrapped as SVG (base64 JPEG) because the GitHub connector can only push text files.
To swap a photo: put the new file in the photos-in folder under the same file name (or edit photo-map.json), set credit to
null for Mark's own photos, and run this script and build_site.py. If a real .jpg is dropped at objects/photos/<slug>.jpg
on the site itself, the object page shows that instead (it is tried first)."""
import json,io,base64,os,sys
from PIL import Image,ImageOps
HERE=os.path.dirname(os.path.abspath(__file__))
SITE='/workspace/ssd-boards/site/'
MASTER='/workspace/ssd-boards/ssd-data/boards.json'
IN=sys.argv[1] if len(sys.argv)>1 else '/workspace/ssd-boards/photos-in'
pm=json.load(open(HERE+'/photo-map.json'))
data=json.load(open(MASTER))
bysl={b['slug']:b for b in data['boards']}
def wrap(im,q):
    buf=io.BytesIO(); im.save(buf,'JPEG',quality=q,optimize=True,progressive=True)
    b=base64.b64encode(buf.getvalue()).decode()
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{im.width}" height="{im.height}" viewBox="0 0 {im.width} {im.height}"><image width="{im.width}" height="{im.height}" xlink:href="data:image/jpeg;base64,{b}"/></svg>',len(buf.getvalue())
os.makedirs(SITE+'objects/photos/thumbs',exist_ok=True)
for fn,m in pm.items():
    p=os.path.join(IN,fn)
    if not os.path.exists(p): print('missing',fn); continue
    slug=m['slug']
    im=ImageOps.exif_transpose(Image.open(p)).convert('RGB')   # re-saved below without EXIF
    if m.get('crop'):
        l,t,r,b=m['crop']; W,H=im.size; im=im.crop((int(l*W),int(t*H),int(r*W),int(b*H)))
    full=im.copy(); full.thumbnail((1000,1000),Image.LANCZOS)
    s,n=wrap(full,72); open(SITE+f'objects/photos/{slug}.svg','w').write(s)
    side=min(im.size); l=(im.width-side)//2; t=(im.height-side)//2
    th=im.crop((l,t,l+side,t+side)).resize((240,240),Image.LANCZOS)
    s2,n2=wrap(th,70); open(SITE+f'objects/photos/thumbs/{slug}.svg','w').write(s2)
    if slug in bysl:
        bysl[slug]['photo']=f'objects/photos/{slug}.svg'; bysl[slug]['photo_credit']=m.get('credit')
    print(fn,'->',slug,full.size,f'{n//1024} KB',f'thumb {n2//1024} KB',m.get('credit'))
json.dump(data,open(MASTER,'w'),indent=1,ensure_ascii=False)
