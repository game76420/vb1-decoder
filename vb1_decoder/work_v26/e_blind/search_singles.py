import json,urllib.parse,urllib.request,re
inv=json.load(open('existing_inventory.json')); used=set(inv['archive_ids'])
for ver in (1,2,3):
 q=urllib.parse.urlencode({"q":f"VBRUN{ver}00","fl[]":["identifier","title"],"rows":600,"output":"json"},doseq=True)
 req=urllib.request.Request("https://archive.org/advancedsearch.php?"+q,headers={"User-Agent":"Mozilla/5.0"})
 d=json.loads(urllib.request.urlopen(req,timeout=60).read())
 json.dump(d,open(f"search_VBRUN{ver}00.json","w"),ensure_ascii=False)
 docs=d["response"]["docs"]
 pool=[x for x in docs if x["identifier"] not in used and x["identifier"].upper().endswith("_ZIP") and not re.search(r'VBRUN|runtime',x["identifier"],re.I)]
 print(ver,"docs",len(docs),"unused _ZIP",len(pool),[x["identifier"] for x in pool[:40]])
