#!/usr/bin/env python3
"""v40 F路來源池: archive.org advancedsearch 新角度(只查目錄)。
歷輪 *_ZIP 池受 rows 上限截斷(zip9194 回 9996),本輪按年拆分+排序變體
取完整集合;另試 VB 描述/標題/identifier 新池。"""
import json,os,urllib.parse,urllib.request
HERE=os.path.dirname(os.path.abspath(__file__))
inv=json.load(open(os.path.join(HERE,'existing_inventory.json'))); used=set(inv['archive_ids'])
def search(q,sort=None):
    docs=[]; page=1
    while True:
        p={"q":q,"fl[]":["identifier","title"],"rows":1000,"page":page,"output":"json"}
        if sort: p["sort[]"]=sort
        req=urllib.request.Request("https://archive.org/advancedsearch.php?"+urllib.parse.urlencode(p,doseq=True),
                                   headers={"User-Agent":"Mozilla/5.0"})
        d=json.loads(urllib.request.urlopen(req,timeout=90).read())
        docs+=d["response"]["docs"]
        if len(docs)>=d["response"]["numFound"] or not d["response"]["docs"] or page>=10: break
        page+=1
    return docs,d["response"]["numFound"]
POOLS=[]
for y in range(1989,2002):
    POOLS.append((f"zip{y}",f'identifier:(*_ZIP) AND date:[{y} TO {y}] AND mediatype:(software)',None))
POOLS+=[
 ("zip9194_idasc",'identifier:(*_ZIP) AND date:[1991 TO 1994] AND mediatype:(software)','identifier asc'),
 ("zip9194_iddesc",'identifier:(*_ZIP) AND date:[1991 TO 1994] AND mediatype:(software)','identifier desc'),
 ("zip9598_idasc",'identifier:(*_ZIP) AND date:[1995 TO 1998] AND mediatype:(software)','identifier asc'),
 ("zip9598_iddesc",'identifier:(*_ZIP) AND date:[1995 TO 1998] AND mediatype:(software)','identifier desc'),
 ("idvb9598",'identifier:(*VB*) AND mediatype:(software) AND date:[1995 TO 1998]',None),
 ("descvb4all",'description:("Visual Basic 4") AND mediatype:(software)',None),
 ("descvb30",'description:("Visual Basic 3.0" OR "VB 3.0") AND mediatype:(software)',None),
 ("descvb20",'description:("Visual Basic 2.0" OR "VB 2.0") AND mediatype:(software)',None),
 ("descvbrun300dll",'description:("VBRUN300.DLL") AND mediatype:(software)',None),
 ("subjvb9598",'subject:("visual basic") AND mediatype:(software) AND date:[1995 TO 1998]',None),
 ("titlevb9598",'title:("visual basic") AND mediatype:(software) AND date:[1995 TO 1998]',None),
 ("idwin31",'identifier:(*WIN31*) AND mediatype:(software)',None),
 ("idexe9197",'identifier:(*_EXE) AND date:[1991 TO 1997] AND mediatype:(software)',None),
 ("idscr9197",'identifier:(*_SCR) AND date:[1991 TO 1997] AND mediatype:(software)',None),
 ("desc16bitvb",'description:("16-bit" AND "visual basic") AND mediatype:(software)',None),
 ("collsharewarecd",'collection:(cdromshareware) AND date:[1993 TO 1997]',None),
]
for label,q,sort in POOLS:
    try:
        docs,nf=search(q,sort); json.dump(docs,open(os.path.join(HERE,f"search_{label}.json"),"w"),ensure_ascii=False)
        unused=sorted({x["identifier"] for x in docs if x["identifier"] not in used})
        print(label,"numFound",nf,"got",len(docs),"unused unique",len(unused),unused[:6],flush=True)
    except Exception as e: print(label,"ERR",repr(e),flush=True)
