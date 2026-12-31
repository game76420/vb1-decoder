#!/usr/bin/env python3
"""v39 F路來源池: v38 search_*.json 未用數 + 新池 archive.org advancedsearch(只查目錄)。"""
import glob,json,os,urllib.parse,urllib.request
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
inv=json.load(open(os.path.join(HERE,'existing_inventory.json'))); used=set(inv['archive_ids'])
for f in sorted(glob.glob(os.path.join(ROOT,"work_v38","e_blind",'search_*.json'))):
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
 ("descvb40016",'description:("VB40016") AND mediatype:(software)'),
 ("descvbrun100",'description:("VBRUN100") AND mediatype:(software)'),
 ("descvbrun200",'description:("VBRUN200") AND mediatype:(software)'),
 ("descvb4_9597",'description:("Visual Basic 4") AND mediatype:(software) AND date:[1995 TO 1997]'),
 ("win3coll8992",'collection:(softwarelibrary_win3) AND date:[1989 TO 1992]'),
 ("zip8991",'identifier:(*_ZIP) AND date:[1989 TO 1991] AND mediatype:(software)'),
 ("vbdesc8994",'description:("visual basic") AND mediatype:(software) AND date:[1989 TO 1994]'),
]
for label,q in POOLS:
    try:
        docs=search(q); json.dump(docs,open(os.path.join(HERE,f"search_{label}.json"),"w"),ensure_ascii=False)
        unused=sorted({x["identifier"] for x in docs if x["identifier"] not in used})
        print("NEW",label,"total",len(docs),"unused unique",len(unused),unused[:10],flush=True)
    except Exception as e: print("NEW",label,"ERR",e,flush=True)
