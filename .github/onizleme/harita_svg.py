import json,re,math,unicodedata
idx=open('/home/claude/kulturvarliklari/index.html').read()
opts=re.findall(r'<option value="([a-z]+)">([^<]+)</option>',idx[idx.index('id="ilimSel"'):idx.index('</select>',idx.index('id="ilimSel"'))])
def norm(t):
  t=t.replace('İ','i').replace('I','ı').lower()
  t=''.join(c for c in unicodedata.normalize('NFKD',t) if not unicodedata.combining(c)).replace('ı','i')
  return re.sub(r'[^a-z]','',t)
M={norm(n):(v,n) for v,n in opts}; M['afyon']=M['afyonkarahisar']
LAT0=39.0; K=math.cos(math.radians(LAT0))
W0,E0,S0,N0=25.6,44.9,34.5,42.2
SC=1000/((E0-W0)*K)
def P(lon,lat): return ((lon-W0)*K*SC,(N0-lat)*SC)
def dp(pts,eps):
  if len(pts)<3: return pts
  a,b=pts[0],pts[-1]; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1e-9
  i,dm=0,0
  for k in range(1,len(pts)-1):
    d=abs(dy*pts[k][0]-dx*pts[k][1]+b[0]*a[1]-b[1]*a[0])/L
    if d>dm: i,dm=k,d
  if dm>eps: return dp(pts[:i+1],eps)[:-1]+dp(pts[i:],eps)
  return [a,b]
def path(polys,eps=0.9,minarea=4):
  out=[]
  for poly in polys:
    ring=[P(*c) for c in poly[0]]
    ar=abs(sum(ring[i][0]*ring[i-1][1]-ring[i-1][0]*ring[i][1] for i in range(len(ring))))/2
    if ar<minarea: continue
    m=len(ring)//2; r=dp(ring[:m+1],eps)[:-1]+dp(ring[m:],eps)
    if len(r)<4: continue
    out.append('M'+'L'.join(f'{x:.0f},{y:.0f}' for x,y in r)+'Z')
  return ''.join(out)
d=json.load(open('trc.json')); parts=[]
for f in d['features']:
  g=f['geometry']; polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
  v,n=M[norm(f['properties']['name'])]
  parts.append(f'<a href="ilim/{v}.html" aria-label="{n}"><path d="{path(polys)}"><title>{n}</title></path></a>')
c=json.load(open('CYP.json'))['features'][0]['geometry']
cp=path([c['coordinates']] if c['type']=='Polygon' else c['coordinates'],0.6,1)
parts.append(f'<a href="ilim/#kktc" aria-label="KKTC"><path class="kktc" d="{cp}"><title>KKTC</title></path></a>')
H=(N0-S0)*SC
svg=f'<svg class="trmap" viewBox="0 0 1000 {H:.0f}" role="img" aria-label="Türkiye ve KKTC il haritası">'+''.join(parts)+'</svg>'
open('trmap.svg','w').write(svg); print(len(svg))
