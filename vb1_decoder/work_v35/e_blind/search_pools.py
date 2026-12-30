#!/usr/bin/env python3
"""v35 E路盲測來源池搜尋（archive.org advancedsearch，只查目錄）。
既有池 zip9192/zip9294/zip9596/descvbx 沿用 v34 search_*.json；
本腳本查新查詢的未用數，選密度高者存 search_<label>.json。"""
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
 ("descvbrun100b",'description:(VBRUN100) AND mediatype:(software)'),
 ("descvbrun200b",'description:(VBRUN200) AND mediatype:(software)'),
 ("vbrun200dlltxt",'"VBRUN200.DLL" AND mediatype:(software)'),
 ("reqvbrun100b",'"requires VBRUN100" AND mediatype:(software)'),
 ("ziplower9194",'identifier:(*_zip) AND date:[1991 TO 1994] AND mediatype:(software)'),
 ("win3coll",'collection:(softwarelibrary_win3) AND date:[1991 TO 1994]'),
 ("vbtitle9194",'title:(visual basic) AND mediatype:(software) AND date:[1991 TO 1994]'),
]
for label,q in POOLS:
    try:
        docs=search(q); json.dump(docs,open(os.path.join(HERE,f"search_{label}.json"),"w"),ensure_ascii=False)
        unused=sorted({x["identifier"] for x in docs if x["identifier"] not in used})
        print(label,"total",len(docs),"unused unique",len(unused),unused[:10],flush=True)
    except Exception as e: print(label,"ERR",e,flush=True)
