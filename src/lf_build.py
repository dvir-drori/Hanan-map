import json,re,os
H=os.path.dirname(os.path.abspath(__file__))
P=lambda *a:os.path.join(H,*a)
d=json.load(open(P('data.json')))
t=open(P('site_images.txt')).read()
g=json.loads(re.search(r'galleryImgs (\[.*?\])',t).group(1));o=json.loads(re.search(r'obsImgs (\[.*?\])',t).group(1))
B='https://assets.zyrosite.com/cdn-cgi/image/format=auto,w=1200,fit=crop/A0xjRW57P0CD6lxx/'
url=lambda n:B+g[int(n)]
for p in d['places']:
    for c in p['photos']:
        if c['src'].startswith('img/'): continue  # local photo, kept next to index.html
        m=re.search(r'o(\d+)$',c['src'])
        c['src']=B+o[int(m.group(1))] if m else url(re.search(r'g(\d+)',c['src']).group(1))
    p.pop('lab',None)
gal=[B+x for x in g]
J=lambda o:json.dumps(o,ensure_ascii=False).replace('</','<\\/')
s=open(P('lf_tpl.html')).read()
s=s.replace('__MCCSS__',open(P('vendor','MarkerCluster.css')).read()).replace('__MCJS__',open(P('vendor','leaflet.markercluster.js')).read())
s=s.replace('__LEAFLETCSS__',open(P('vendor','leaflet.css')).read()).replace('__LEAFLETJS__',open(P('vendor','leaflet.js')).read())
s=s.replace('__PLACES__',J(d['places'])).replace('__MEM__',J(d['mem'])).replace('__GAL__',J(gal))
open(P('..','index.html'),'w').write(s);print(len(s))
