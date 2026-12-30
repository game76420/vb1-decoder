#!/usr/bin/env python3
"""v31-E 盲測來源池搜尋（archive.org advancedsearch，只查目錄不下載樣本）。"""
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
 ("winsharezip",'identifier:(*_ZIP) AND title:(windows) AND date:[1992 TO 1994] AND mediatype:(software)'),
 ("medley",'identifier:(MEDLEY_SEC*)'),
 ("winsharezip91",'identifier:(*_ZIP) AND title:(windows) AND date:[1990 TO 1991] AND mediatype:(software)'),
 ("winsharezip95",'identifier:(*_ZIP) AND title:(windows) AND date:[1995 TO 1996] AND mediatype:(software)'),
 ("vbrun100txt",'"VBRUN100.DLL" AND mediatype:(software)'),
 ("vbrun300txt",'"VBRUN300.DLL" AND mediatype:(software)'),
 ("descvbrun100",'description:(VBRUN100) AND mediatype:(software)'),
 ("descvbrun300",'description:(VBRUN300) AND mediatype:(software)'),
 ("vb1title",'title:("visual basic") AND mediatype:(software) AND date:[1991 TO 1992]'),
 ("win3games",'identifier:(win3games*) AND mediatype:(software)'),
 ("shareware_win",'identifier:(shareware_win*) AND mediatype:(software)'),
]
for label,q in POOLS:
    try:
        docs=search(q); json.dump(docs,open(os.path.join(HERE,f"search_{label}.json"),"w"),ensure_ascii=False)
        unused=sorted({x["identifier"] for x in docs if x["identifier"] not in used})
        print(label,"total",len(docs),"unused unique",len(unused),unused[:20],flush=True)
    except Exception as e: print(label,"ERR",e,flush=True)
