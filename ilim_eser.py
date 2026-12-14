import re,glob,json,html
# 1) Niğde steli era fix in all eserler indexes
for f in glob.glob('eserler/index.html')+glob.glob('*/eserler/index.html'):
    t=open(f).read()
    if 'nigde-steli.html" data-era="rom"' not in t: continue
    t=t.replace('nigde-steli.html" data-era="rom"','nigde-steli.html" data-era="demir"')
    for era,d in (('rom',-1),('demir',1)):
        t=re.sub(r'(data-era="%s">[^<]*<span>)(\d+)'%era,lambda m:m.group(1)+str(int(m.group(2))+d),t,count=1)
    open(f,'w').write(t)
idx=open('eserler/index.html').read()
def info(slug):
    m=re.search(r'id="(E\d+)" href="%s\.html".*?<b>([^<]*)</b><i>([^<]*)</i><small>🏛 ([^<·]*?) ·'%slug,idx,re.S)
    return m.groups()
J=[('trabzon','trabzon-bronz-hermes-heykeli','rom'),
   ('gazimagusa','salamis-efes-artemisi-heykelcigi','rom'),
   ('amasya','amasya-tesup-heykelcigi','hit'),
   ('kayseri','kayseri-herakles-lahdi','rom'),
   ('nigde','nigde-steli','dem'),
   ('antalya','alanya-bronz-herakles-heykeli','rom'),
   ('ankara','gordion-cakil-tasi-mozaigi','dem')]
ROMKK=('<div class="era" id="rom"><h2>Roma dönemi</h2><div class="rng">MÖ 58 – MS 330</div><p>Kıbrıs Roma eyaleti oldu; Salamis&#x27;in tiyat­rosu, hamam­ları ve gymna­si­umu bu dönemde büyüdü.</p><div class="cards"><a class="pcard" href="../yer/salamis-orenyeri.html"><img loading="lazy" src="../img/QSL01.jpg" alt="" width="320" height="200"><span class="pc-b"><b>Salamis Örenyeri</b><span>Ören Yeri</span></span></a></div></div>')
for il,slug,era in J:
    f='ilim/%s.html'%il; t=open(f).read()
    if 'eserler/%s.html'%slug in t: print('var',il); continue
    eid,name,date,muze=info(slug)
    card=('<a class="pcard star" href="../eserler/%s.html"><img loading="lazy" src="../img/eser/%s.jpg" alt="" width="320" height="200"><span class="pc-b"><b>%s</b><span>%s</span><span class="tg">Bugün: %s</span></span></a>'%(slug,eid,name,date,muze.strip()))
    if 'id="%s"'%era not in t:
        assert il=='gazimagusa'
        t=t.replace('<div class="era" id="biz">',ROMKK+'<div class="era" id="biz">',1)
        t=re.sub(r'🗓 (\d+) dönem',lambda m:'🗓 %d dönem'%(int(m.group(1))+1),t,count=1)
    i=t.index('<div class="era" id="%s">'%era); j=t.index('<div class="cards">',i)+len('<div class="cards">')
    # after existing star cards
    while t.startswith('<a class="pcard star"',j): j=t.index('</a>',j)+4
    t=t[:j]+card+t[j:]
    if '⭐' in t: t=re.sub(r'⭐ (\d+) yıldız eser',lambda m:'⭐ %d yıldız eser'%(int(m.group(1))+1),t,count=1)
    else: t=re.sub(r'(📍 \d+ tarihi yer</span>)',r'\1<span>⭐ 1 yıldız eser</span>',t,count=1)
    # rows: rebuild from eras (first card name per era)
    rows=[]
    for m in re.finditer(r'<div class="era" id="[a-z]+"><h2>([^<]*)</h2>.*?<div class="cards">.*?<b>([^<]*)</b>',t,re.S):
        rows.append([html.unescape(m.group(1)),html.unescape(m.group(2))])
    t=re.sub(r'"rows": \[.*?\]\]',lambda m:'"rows": '+json.dumps(rows,ensure_ascii=False),t,count=1)
    open(f,'w').write(t); print('ok',il,eid,rows)
