import json,os,urllib.parse,urllib.request
HERE=os.path.dirname(os.path.abspath(__file__))
inv=json.load(open(os.path.join(HERE,'existing_inventory.json'))); used=set(inv['archive_ids'])
def search(q):
    docs=[]; page=1
    while True:
        p=urllib.parse.urlencode({"q":q,"fl[]":["identifier","title"],"rows":1000,"page":page,"output":"json"},doseq=True)
        req=urllib.request.Request("https://archive.org/advancedsearch.php?"+p,headers={"User-Agent":"Mozilla/5.0"})
        d=json.loads(urllib.request.urlopen(req,timeout=90).read()); docs+=d["response"]["docs"]
        if len(docs)>=d["response"]["numFound"] or not d["response"]["docs"]: break
        page+=1
    return docs
POOLS=[("vb2txt",'"Visual Basic 2" AND mediatype:(software) AND date:[1992 TO 1995]'),
("vb3txt",'"Visual Basic 3" AND mediatype:(software) AND date:[1993 TO 1996]'),
("vb1txt",'"Visual Basic 1" AND mediatype:(software) AND date:[1991 TO 1994]'),
("zip9192",'identifier:(*_ZIP) AND date:[1991 TO 1992] AND mediatype:(software)')]
for label,q in POOLS:
    try:
        docs=search(q); json.dump(docs,open(os.path.join(HERE,f"search_{label}.json"),"w"),ensure_ascii=False)
        unused=sorted({x["identifier"] for x in docs if x["identifier"] not in used})
        print(label,"total",len(docs),"unused",len(unused),unused[:15],flush=True)
    except Exception as e: print(label,"ERR",e,flush=True)
