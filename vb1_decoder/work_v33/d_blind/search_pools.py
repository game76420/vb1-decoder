#!/usr/bin/env python3
"""v33-D 盲測來源池搜尋（archive.org advancedsearch，只查目錄）。"""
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
POOLS=[
 ("vbrun100txt",'"VBRUN100.DLL" AND mediatype:(software)'),
 ("vbrun300txt",'"VBRUN300.DLL" AND mediatype:(software)'),
 ("reqvbrun200",'"requires VBRUN200" AND mediatype:(software)'),
 ("descvbx",'description:(VBX) AND mediatype:(software) AND date:[1992 TO 1996]'),
 ("zip97_98",'identifier:(*_ZIP) AND date:[1997 TO 1998] AND mediatype:(software)'),
]
for label,q in POOLS:
    try:
        docs=search(q); json.dump(docs,open(os.path.join(HERE,f"search_{label}.json"),"w"),ensure_ascii=False)
        unused=sorted({x["identifier"] for x in docs if x["identifier"] not in used})
        print(label,"total",len(docs),"unused unique",len(unused),unused[:15],flush=True)
    except Exception as e: print(label,"ERR",e,flush=True)
# 既有池未用數
for label in ("zip9294","zip9596","descvbrun300"):
    docs=json.load(open(os.path.join(HERE,f"search_{label}.json")))
    unused=sorted({x["identifier"] for x in docs if x["identifier"] not in used})
    print(label,"(v32 search) total",len(docs),"unused unique",len(unused),flush=True)
