#!/usr/bin/env python3
"""v40 F路來源池3: VB2/VB4 追加角度(只查目錄)。"""
import json,os,urllib.parse,urllib.request
HERE=os.path.dirname(os.path.abspath(__file__))
inv=json.load(open(os.path.join(HERE,'existing_inventory.json'))); used=set(inv['archive_ids'])
def search(q):
    docs=[]; page=1
    while True:
        p={"q":q,"fl[]":["identifier","title"],"rows":1000,"page":page,"output":"json"}
        req=urllib.request.Request("https://archive.org/advancedsearch.php?"+urllib.parse.urlencode(p,doseq=True),
                                   headers={"User-Agent":"Mozilla/5.0"})
        d=json.loads(urllib.request.urlopen(req,timeout=90).read())
        docs+=d["response"]["docs"]
        if len(docs)>=d["response"]["numFound"] or not d["response"]["docs"] or page>=10: break
        page+=1
    return docs,d["response"]["numFound"]
POOLS=[
 ("iddotzip9700",'identifier:(*.ZIP) AND date:[1997 TO 2000] AND mediatype:(software)'),
 ("iddotzipall",'identifier:(*.ZIP) AND mediatype:(software)'),
 ("zip9900win31",'identifier:(*_ZIP) AND date:[1999 TO 2000] AND mediatype:(software) AND description:("windows 3.1" OR "16-bit" OR "win16")'),
 ("descvbrun200dll",'description:("VBRUN200.DLL") AND mediatype:(software)'),
 ("titlevb34",'title:(VB4 OR VB3 OR "VB 4" OR "VB 3") AND mediatype:(software) AND date:[1993 TO 1998]'),
 ("id16zip9900",'identifier:(*16_ZIP) AND date:[1999 TO 2000] AND mediatype:(software)'),
 ("collwin95lib",'collection:(softwarelibrary_win95)'),
 ("collwin95games",'collection:(softwarelibrary_win95_games)'),
 ("descvbapp",'description:("written in visual basic" OR "created with visual basic" OR "developed in visual basic") AND mediatype:(software) AND date:[1991 TO 1998]'),
 ("subjvbapp",'subject:("vb") AND mediatype:(software) AND date:[1991 TO 1998]'),
 ("idvbx9198",'identifier:(*VBX*) AND mediatype:(software) AND date:[1991 TO 1998]'),
 ("zip9198vbname",'identifier:(*VB*_ZIP) AND date:[1991 TO 1998] AND mediatype:(software)'),
]
for label,q in POOLS:
    try:
        docs,nf=search(q); json.dump(docs,open(os.path.join(HERE,f"search_{label}.json"),"w"),ensure_ascii=False)
        unused=sorted({x["identifier"] for x in docs if x["identifier"] not in used})
        print(label,"numFound",nf,"got",len(docs),"unused unique",len(unused),unused[:6],flush=True)
    except Exception as e: print(label,"ERR",repr(e),flush=True)
