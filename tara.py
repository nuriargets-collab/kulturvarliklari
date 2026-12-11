import json, urllib.request, urllib.parse, time, re, sys, os
H={"User-Agent":"kulturvarliklari-gorsel/1.0 (iletisim@kulturvarliklari.com.tr)"}
def get(u, raw=False):
    for i in range(3):
        try:
            b=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=40).read()
            return b if raw else json.loads(b)
        except Exception: time.sleep(3)
    return None if raw else {}
OK=re.compile(r"^(CC BY(-SA)? ?[0-9.]*|CC0( 1.0)?|Public domain|PD.*)$", re.I)
C="https://commons.wikimedia.org/w/api.php?"; WD="https://www.wikidata.org/w/api.php?"
sh,n=int(sys.argv[1]),int(sys.argv[2])
L=[x for k,x in enumerate(json.load(open("liste.json"))) if k%n==sh]
os.makedirs("out/t",exist_ok=True); res={}
for x in L:
    sid=x["sid"]; titles=[]  # (title, kaynak, öncelik, mesafe)
    qid=x.get("qid") or ""; cat=x.get("cat") or ""
    if qid:
        j=get(WD+urllib.parse.urlencode({"action":"wbgetentities","ids":qid,"props":"claims|sitelinks","format":"json"}))
        en=(j.get("entities") or {}).get(qid,{}); cl=en.get("claims",{})
        for p in ("P18","P8592","P3451","P5775"):
            for c in cl.get(p,[]):
                v=c["mainsnak"].get("datavalue",{}).get("value")
                if isinstance(v,str): titles.append(("File:"+v,"wd",0,None))
        if not cat:
            for c in cl.get("P373",[]):
                cat=c["mainsnak"].get("datavalue",{}).get("value","") or cat
        sl=(en.get("sitelinks") or {}).get("commonswiki",{}).get("title","")
        if not cat and sl.startswith("Category:"): cat=sl[9:]
    if cat:
        j=get(C+urllib.parse.urlencode({"action":"query","format":"json","list":"categorymembers","cmtitle":"Category:"+cat.replace("_"," "),"cmtype":"file","cmlimit":40}))
        titles+=[(m["title"],"kat",1,None) for m in (j.get("query") or {}).get("categorymembers",[])]
    if x.get("flag") in (0,1,4) and x.get("lat"):
        j=get(C+urllib.parse.urlencode({"action":"query","format":"json","list":"geosearch","gscoord":f'{x["lat"]}|{x["lng"]}',"gsradius":600,"gsnamespace":6,"gslimit":30}))
        titles+=[(m["title"],"geo",2,round(m.get("dist",0))) for m in (j.get("query") or {}).get("geosearch",[])]
    for q in {x["name"], x.get("en") or x["name"]}:
        j=get(C+urllib.parse.urlencode({"action":"query","format":"json","list":"search","srsearch":q,"srnamespace":6,"srlimit":40}))
        titles+=[(m["title"],"ara",3,None) for m in (j.get("query") or {}).get("search",[])]
    seen={}; 
    for t in titles:
        if t[0] not in seen: seen[t[0]]=t
    tl=list(seen); cands=[]
    for i in range(0,len(tl),40):
        j=get(C+urllib.parse.urlencode({"action":"query","format":"json","prop":"imageinfo","iiprop":"url|size|extmetadata|mime","iiurlwidth":400,"titles":"|".join(tl[i:i+40])}))
        for pg in (j.get("query") or {}).get("pages",{}).values():
            ii=(pg.get("imageinfo") or [{}])[0]; m=ii.get("extmetadata") or {}
            if ii.get("mime") not in ("image/jpeg","image/png"): continue
            lic=(m.get("LicenseShortName") or {}).get("value","").strip()
            if not OK.match(lic) or max(ii.get("width",0),ii.get("height",0))<1000: continue
            art=re.sub("<[^>]+>","",(m.get("Artist") or {}).get("value","")).strip()[:80]
            t=seen.get(pg["title"]) or ("", "ara",3,None)
            cands.append({"title":pg["title"],"src":t[1],"pr":t[2],"dist":t[3],"lic":lic,"artist":art,"page":ii.get("descriptionurl"),"thumb":ii.get("thumburl"),"url":ii.get("url"),"w":ii.get("width"),"h":ii.get("height")})
    cands.sort(key=lambda c:(c["pr"], c["dist"] if c["dist"] is not None else 0))
    cands=cands[:12]
    for k,c in enumerate(cands):
        b=get(c["thumb"],raw=True)
        if b: open(f"out/t/{sid}_{k}.jpg","wb").write(b)
    res[sid]={"q":x["name"]+" / "+x["city"],"c":cands}
    print(sid,len(tl),len(cands),flush=True); time.sleep(0.2)
json.dump(res,open(f"out/aday{sh}.json","w"),ensure_ascii=False,indent=1)
