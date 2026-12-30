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
for label,q in [("win31u",'identifier:(win31_*) AND mediatype:(software)'),
                ("windows31",'identifier:(windows31_*) AND mediatype:(software)'),
                ("w31",'identifier:(w31_*) AND mediatype:(software)'),
                ("win311",'identifier:(win311_*) AND mediatype:(software)'),
                ("vbrun200txt",'"VBRUN200.DLL" AND mediatype:(software)'),
                ("vbrun2txt",'"VBRUN200" AND mediatype:(software)'),
                ("vb2title",'title:("visual basic") AND mediatype:(software) AND date:[1991 TO 1996]'),
                ("sharewin",'identifier:(shareware_windows*) AND mediatype:(software)'),
                ("simtelwin",'identifier:(simtel*) AND mediatype:(software)')]:
    try:
        docs=search(q); json.dump(docs,open(os.path.join(HERE,f"search_{label}.json"),"w"),ensure_ascii=False)
        unused=sorted({x["identifier"] for x in docs if x["identifier"] not in used})
        print(label,"total",len(docs),"unused unique",len(unused),unused[:25])
    except Exception as e: print(label,"ERR",e)
