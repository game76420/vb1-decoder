#!/usr/bin/env python3
"""archive.org advancedsearch：VBRUN100/200/300 全 identifier（不限 _ZIP）+ Win3 shareware 合輯候選。"""
import json,os,re,urllib.parse,urllib.request
HERE=os.path.dirname(os.path.abspath(__file__))
inv=json.load(open(os.path.join(HERE,'existing_inventory.json'))); used=set(inv['archive_ids'])
def search(q,rows=1000):
    p=urllib.parse.urlencode({"q":q,"fl[]":["identifier","title","date"],"rows":rows,"output":"json"},doseq=True)
    req=urllib.request.Request("https://archive.org/advancedsearch.php?"+p,headers={"User-Agent":"Mozilla/5.0"})
    return json.loads(urllib.request.urlopen(req,timeout=90).read())
for ver in (1,2,3):
    d=search(f"VBRUN{ver}00")
    json.dump(d,open(os.path.join(HERE,f"search_VBRUN{ver}00.json"),"w"),ensure_ascii=False)
    docs=d["response"]["docs"]
    pool=[x for x in docs if x["identifier"] not in used and not re.search(r'VBRUN|runtime',x["identifier"],re.I)]
    zippool=[x for x in pool if x["identifier"].upper().endswith("_ZIP")]
    print(ver,"docs",len(docs),"unused",len(pool),"unused_ZIP",len(zippool))
    print("  ZIP:",[x["identifier"] for x in zippool[:40]])
    print("  nonZIP sample:",[x["identifier"] for x in pool if not x["identifier"].upper().endswith("_ZIP")][:40])
for label,q in [("collections1",'title:(windows 3.1 shareware) AND mediatype:(software)'),
                ("collections2",'title:(windows 3 games) AND mediatype:(software)'),
                ("collections3",'identifier:(win31*) AND mediatype:(software)'),
                ("collections4",'title:(simtel windows) AND mediatype:(software)'),
                ("collections5",'title:(cica) AND mediatype:(software)')]:
    try:
        d=search(q,200); json.dump(d,open(os.path.join(HERE,f"search_{label}.json"),"w"),ensure_ascii=False)
        docs=d["response"]["docs"]
        print(label,len(docs),[(x["identifier"],(x.get("title") or "")[:50]) for x in docs[:25] if x["identifier"] not in used])
    except Exception as e: print(label,"ERR",e)
