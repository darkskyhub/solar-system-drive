import sys; sys.path.insert(0,'/workspace/ssd-boards/site-src')
import home_gen as G
S='/workspace/ssd-boards/site/'
rd=lambda p: open(S+p,'rb').read().decode('utf-8'); 
def wr(p,t): open(S+p,'wb').write(t.encode('utf-8'))
tree=G.tree(); icons={'chev':'_ch','pin':'_pn'}
body=','.join(G.to_js(n,icons) for n in tree).replace('onClick:NEAR','onClick:_near')
r=rd('assets/routes-r3u75Irr.js'); i=r.find('var _ch=n(`chevron-right`'); j=r.find('var _B=')
# keep icon decl, replace near_js and component
k=r.find('function h(){')
icon_decl=r[i:r.find('var _bu=')]
r=r[:i]+icon_decl+G.near_js('a')+'function h(){return(0,f.jsxs)(f.Fragment,{children:['+body+']})}export{h as component};'
wr('assets/routes-r3u75Irr.js',r)
h=rd('index.html'); a=h.find('<main id="main" class="flex-1">')+len('<main id="main" class="flex-1">'); b=h.find('</main>')
h=h[:a]+''.join(G.to_html(n) for n in tree)+h[b:]
sa=h.find('<script>var _bu='); sb=h.find('(function(){var b=document.getElementById("near-btn")')
h=h[:sa]+'<script>'+G.near_js('function(x){return"/solar-system-drive/"+x}')+h[sb:]
import re
h=re.sub(r'<link rel="preload" as="image" href="/solar-system-drive/images/(landscape|cover)\.jpg"/>','',h)
h=h.replace('world\u2019s largest virtual solar system \u2014 five','world\u2019s largest virtual solar system, five')
wr('index.html',h); print('regen ok')
