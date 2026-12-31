#!/usr/bin/env python3
"""v41 F路來源池搜尋: archive.org advancedsearch,排除已用 archive ID。只靜態。"""
import json,os,urllib.parse,urllib.request
HERE=os.path.dirname(os.path.abspath(__file__))
inv=json.load(open(os.path.join(HERE,"existing_inventory.json"))); used=set(inv["archive_ids"])
QUERIES={
 "vb4book":'title:("Visual Basic 4") AND mediatype:software',
 "vb4cd":'("Visual Basic 4.0" OR "VB4") AND (cdrom OR "CD-ROM" OR companion) AND mediatype:software',
 "cica":'title:(CICA) AND mediatype:software',
 "simtel":'title:(Simtel) AND mediatype:software',
 "walnut":'title:("Walnut Creek") AND (windows OR shareware) AND mediatype:software',
 "sharecd95":'title:(shareware) AND title:(windows) AND date:[1993 TO 1997] AND mediatype:software',
 "vbasic_book":'title:("Visual Basic") AND (unleashed OR bible OR secrets OR programming OR "how to") AND mediatype:software',
 "pcsig":'title:("PC-SIG") AND mediatype:software',
}
for label,q in QUERIES.items():
 url="https://archive.org/advancedsearch.php?"+urllib.parse.urlencode(
  {"q":q,"fl[]":["identifier","title","date"],"rows":"200","output":"json"},doseq=True)
 req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
 try: d=json.loads(urllib.request.urlopen(req,timeout=60).read())
 except Exception as e: print(label,"ERR",e); continue
 docs=d["response"]["docs"]; json.dump(docs,open(os.path.join(HERE,f"search_{label}.json"),"w"),ensure_ascii=False,indent=1)
 fresh=[x for x in docs if x["identifier"] not in used]
 print(label,"total",d["response"]["numFound"],"returned",len(docs),"fresh",len(fresh))
 for x in fresh[:40]: print("  ",x["identifier"],"|",str(x.get("title"))[:90],"|",x.get("date"))
