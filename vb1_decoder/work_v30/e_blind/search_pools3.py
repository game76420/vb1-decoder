import json,os,urllib.parse,urllib.request
HERE=os.path.dirname(os.path.abspath(__file__))
inv=json.load(open(os.path.join(HERE,'existing_inventory.json'))); used=set(inv['archive_ids'])
def search(q):
    docs=[]; page=1
    while True:
        p=urllib.parse.urlencode({"q":q,"fl[]":["identifier","title"],"rows":1000,"page":page,"output":"json"},doseq=True)
        req=urllib.request.Request("https://archive.org/advancedsearch.php?"+p,headers={"User-Agent":"Mozilla/5.0"})
        d=json.loads(urllib.request.urlopen(req,timeout=90).read())
        docs+=d["response"]["docs"]
        if len(docs)>=d["response"]["numFound"] or not d["response"]["docs"]: break
        page+=1
    return docs
for label,q in [("coll_win3share",'collection:(windows_3_shareware)'),
                ("reqvbrun200",'"requires VBRUN200" AND mediatype:(software)'),
                ("vbrun200zip",'identifier:(*_ZIP) AND "VBRUN200"'),
                ("winapps",'identifier:(winapps*) AND mediatype:(software)'),
                ("w3share",'identifier:(w3_*) AND mediatype:(software)'),
                ("vb200app",'"Visual Basic 2.0" AND mediatype:(software) AND date:[1992 TO 1995]')]:
    try:
        docs=search(q); json.dump(docs,open(os.path.join(HERE,f"search_{label}.json"),"w"),ensure_ascii=False)
        unused=sorted({x["identifier"] for x in docs if x["identifier"] not in used})
        print(label,"total",len(docs),"unused unique",len(unused),unused[:30])
    except Exception as e: print(label,"ERR",e)
