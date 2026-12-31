#!/usr/bin/env python3
"""v37 E路盲測來源池搜尋（archive.org advancedsearch，只查目錄）。
win3coll(1991-1994)已枯竭、VB1/VB2密度池不足；本腳本查新查詢未用數，
選密度高者存 search_<label>.json。既有池沿用 v36 search_*.json。"""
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
 ("win3coll9598",'collection:(softwarelibrary_win3) AND date:[1995 TO 1998]'),
 ("win3collnodate",'collection:(softwarelibrary_win3) AND NOT date:[1991 TO 1998]'),
 ("medleyid",'identifier:(MEDLEY*) AND mediatype:(software)'),
 ("win3id",'identifier:(win3_*) AND mediatype:(software)'),
 ("vbrun100dlltxt",'"VBRUN100.DLL" AND mediatype:(software)'),
 ("vbrun100txt2",'"VBRUN100" AND mediatype:(software) AND date:[1991 TO 1996]'),
 ("vbrun200txt2",'"VBRUN200" AND mediatype:(software) AND date:[1992 TO 1996]'),
 ("zip91upper",'identifier:(*_ZIP) AND date:[1991 TO 1991] AND mediatype:(software)'),
 ("vbdesc9194",'description:("visual basic") AND mediatype:(software) AND date:[1991 TO 1994]'),
 ("win31coll",'collection:(softwarelibrary_win31) AND date:[1991 TO 1996]'),
]
for label,q in POOLS:
    try:
        docs=search(q); json.dump(docs,open(os.path.join(HERE,f"search_{label}.json"),"w"),ensure_ascii=False)
        unused=sorted({x["identifier"] for x in docs if x["identifier"] not in used})
        print(label,"total",len(docs),"unique",len({x['identifier'] for x in docs}),"unused unique",len(unused),unused[:10],flush=True)
    except Exception as e: print(label,"ERR",e,flush=True)
