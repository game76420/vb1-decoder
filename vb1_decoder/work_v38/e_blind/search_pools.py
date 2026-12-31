#!/usr/bin/env python3
"""v38 E路盲測來源池:沿用 v37 search_*.json 目錄快照算未用數,並查新池
(archive.org advancedsearch,只查目錄)。VB1/VB2 密度池已枯竭(v37 報告),
新池試 description visual basic 1995-1998 / title / VBX 等。"""
import glob,json,os,urllib.parse,urllib.request
HERE=os.path.dirname(os.path.abspath(__file__))
inv=json.load(open(os.path.join(HERE,'existing_inventory.json'))); used=set(inv['archive_ids'])
for f in sorted(glob.glob(os.path.join(HERE,'search_*.json'))):
    docs=json.load(open(f))
    if isinstance(docs,dict): docs=docs["response"]["docs"]
    unused=sorted({x["identifier"] for x in docs if x["identifier"] not in used})
    print(os.path.basename(f),"total",len(docs),"unused unique",len(unused),unused[:5],flush=True)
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
 ("vbdesc9598",'description:("visual basic") AND mediatype:(software) AND date:[1995 TO 1998]'),
 ("vbtitle9198",'title:("visual basic") AND mediatype:(software) AND date:[1991 TO 1998]'),
 ("vbxdesc",'description:("VBX") AND mediatype:(software) AND date:[1992 TO 1996]'),
 ("win3share",'collection:(softwarelibrary_win3_shareware) AND date:[1991 TO 1996]'),
 ("zip90",'identifier:(*_ZIP) AND date:[1990 TO 1990] AND mediatype:(software)'),
 ("descvbrun300b",'description:("VBRUN300") AND mediatype:(software)'),
]
for label,q in POOLS:
    try:
        docs=search(q); json.dump(docs,open(os.path.join(HERE,f"search_{label}.json"),"w"),ensure_ascii=False)
        unused=sorted({x["identifier"] for x in docs if x["identifier"] not in used})
        print("NEW",label,"total",len(docs),"unused unique",len(unused),unused[:10],flush=True)
    except Exception as e: print("NEW",label,"ERR",e,flush=True)
