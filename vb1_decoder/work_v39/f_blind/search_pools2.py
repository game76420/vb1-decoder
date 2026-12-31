#!/usr/bin/env python3
"""v39 F路 VB1/VB4 追加來源池查詢(只查目錄,量測前)。"""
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
 ("descvbrun100dll",'description:("VBRUN100.DLL") AND mediatype:(software)'),
 ("subjvb9194",'subject:("visual basic") AND mediatype:(software) AND date:[1991 TO 1994]'),
 ("win3games",'collection:(softwarelibrary_win3_games)'),
 ("zipwin9194",'identifier:(*_WIN) AND date:[1991 TO 1994] AND mediatype:(software)'),
 ("descvb10",'description:("VB 1.0" OR "Visual Basic 1.0" OR "VB1") AND mediatype:(software) AND date:[1991 TO 1995]'),
 ("descvb40016dll",'description:("VB40016.DLL") AND mediatype:(software)'),
 ("descvb4_16",'description:("VB4 16" OR "Visual Basic 4.0 16" OR "VB40016") AND mediatype:(software)'),
 ("win95coll9597",'collection:(softwarelibrary_win95_shareware) AND date:[1995 TO 1997]'),
]
for label,q in POOLS:
    try:
        docs=search(q); json.dump(docs,open(os.path.join(HERE,f"search_{label}.json"),"w"),ensure_ascii=False)
        unused=sorted({x["identifier"] for x in docs if x["identifier"] not in used})
        print("NEW",label,"total",len(docs),"unused unique",len(unused),unused[:10],flush=True)
    except Exception as e: print("NEW",label,"ERR",e,flush=True)
