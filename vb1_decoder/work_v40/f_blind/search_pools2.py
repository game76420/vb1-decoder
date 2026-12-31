#!/usr/bin/env python3
"""v40 F路來源池2: identifier 後綴鏡像池(_EXE/_LZH/...)與點號形式、其他 collection。"""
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
POOLS=[]
for suf in ("LZH","ARJ","ARC","ZOO","PAK","COM","DLL","VBX","HLP","EXE"):
    POOLS.append((f"id{suf.lower()}9196",f'identifier:(*_{suf}) AND date:[1991 TO 1996] AND mediatype:(software)'))
POOLS+=[
 ("iddotzip9196",'identifier:(*.ZIP) AND date:[1991 TO 1996] AND mediatype:(software)'),
 ("iddotexe9196",'identifier:(*.EXE) AND date:[1991 TO 1996] AND mediatype:(software)'),
 ("zip9900vb",'identifier:(*_ZIP) AND date:[1999 TO 2000] AND mediatype:(software) AND (description:("visual basic" OR "VB4" OR "VB40016" OR "VBRUN") OR title:("visual basic"))'),
 ("collwin3x",'collection:(windows3x)'),
 ("collvintage9196",'collection:(vintage_software) AND date:[1991 TO 1996]'),
 ("collsharecdroms",'collection:(sharewarecdroms) AND date:[1993 TO 1997]'),
 ("collwin95share",'collection:(win95shareware)'),
 ("descvbxfile",'description:("VBX") AND mediatype:(software) AND date:[1991 TO 1996]'),
 ("subjwin31",'subject:("windows 3.1") AND mediatype:(software) AND date:[1991 TO 1996]'),
 ("idshare9196",'identifier:(*SHARE*) AND date:[1991 TO 1996] AND mediatype:(software)'),
]
for label,q in POOLS:
    try:
        docs,nf=search(q); json.dump(docs,open(os.path.join(HERE,f"search_{label}.json"),"w"),ensure_ascii=False)
        unused=sorted({x["identifier"] for x in docs if x["identifier"] not in used})
        print(label,"numFound",nf,"got",len(docs),"unused unique",len(unused),unused[:6],flush=True)
    except Exception as e: print(label,"ERR",repr(e),flush=True)
