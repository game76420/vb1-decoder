#!/usr/bin/env python3
"""v38 B: nparam未證實30支 - descriptor words/template block census."""
import json, collections, os
HERE=os.path.dirname(os.path.abspath(__file__))
data=json.load(open(os.path.join(HERE,"census_sig34.json")))
# descriptor word distributions by group
groups=collections.defaultdict(list)
for s in data:
    for p in s["debug"]["procs"]:
        if not p["words"]: continue
        sig=p["sig"]
        if sig.get("event") or p["event"]: g="event"
        elif sig.get("nparam_proven") and sig.get("param_desc_tile"): g="tile"
        elif sig.get("nparam_proven"): g="nparam_proven_notile"
        else: g="nparam_unproven"
        groups[g].append((s["name"],p))
for g,items in groups.items():
    print(g,len(items))
    for wi in range(28):
        vals=collections.Counter(p["words"][wi] for _,p in items if len(p["words"])>wi)
        print(f"  w{wi}: distinct={len(vals)} top={vals.most_common(5)}")
print("\norphans detail:")
for name,p in groups["nparam_unproven"]:
    tpl=None
    print(name,p["label"],"seg",p["seg"],"idx",p["idx"],"words",p["words"],"sig",p["sig"],"ninsn",len(p["insns"]))
# operand ranges per proc (local/desc operands) and template words in range for orphans vs neighbors
print("\norphan template neighborhood:")
for s in data:
    procs=s["debug"]["procs"]
    # group by w10 in order
    for idx,p in enumerate(procs):
        if p["sig"].get("nparam_proven") or p["event"]: continue
        tpl=s["debug"]["templates"].get(str(p["w10"])) or []
        def ops_range(q):
            ops=[o[0] for mn,o,t in q["insns"] if o and 4<=o[0]<0x8000 and ("LOCAL" in mn or "DESC" in mn)]
            return (min(ops),max(ops)) if ops else None
        print(s["name"],p["label"],"w10",p["w10"],"tpl_len",len(tpl),"ops",ops_range(p),
              "prev",[(q["label"],ops_range(q)) for q in procs[max(0,idx-2):idx] if q["w10"]==p["w10"]],
              "next",[(q["label"],ops_range(q)) for q in procs[idx+1:idx+3] if q["w10"]==p["w10"]])
