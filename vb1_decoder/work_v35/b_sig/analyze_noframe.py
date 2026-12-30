import json, collections
rows=json.load(open("work_v35/b_sig/census_v35.json"))
# group by sample+w10 proc order as in census (module order may differ from decoder seg order but approx)
for r in rows:
    procs=r.get("procs",[])
    if not procs: continue
    groups=collections.OrderedDict()
    for p in procs: groups.setdefault(p["w10"],[]).append(p)
    for w10,items in groups.items():
        words=r["tpl_words"].get(str(w10)) or []
        ranges=[]
        for p in items:
            ops=[o for o in p["ops_uniq"] if o>=4]
            ranges.append(((min(ops)-4)//2,(max(ops)-4)//2) if ops else None)
        for i,p in enumerate(items):
            if p["full"] or (p["frame_offsets"] and all(x is not None for x in p["frame_offsets"])): continue
            lo=0
            for k in range(i-1,-1,-1):
                if ranges[k]: lo=ranges[k][1]+1; break
            hi=len(words)
            for k in range(i+1,len(items)):
                if ranges[k]: hi=ranges[k][0]; break
            anchors=[]
            for o in p["ops_uniq"]:
                if o>=4:
                    wi=(o-4)//2
                    if wi<len(words) and 6<=words[wi]<=400 and words[wi]%2==0:
                        anchors.append((wi,words[wi]))
            print(p["sample"],p["name"],"n",p["nparam"],"frame",p["frame"],"np",p["np"],"call",p["call_nargs"],"anchors",anchors,"interval",lo,hi,"words",words[lo:hi][:60])
