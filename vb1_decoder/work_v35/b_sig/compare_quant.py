import json, collections
b=json.load(open("work_v35/b_sig/quant_before.json"))
a=json.load(open("work_v35/b_sig/quant_after.json"))
print("before sig",b["sig"]); print("after sig",a["sig"])
print("before decl",b["declare"]); print("after decl",a["declare"])
bs={s["name"]:s for s in b["samples"]}; as_={s["name"]:s for s in a["samples"]}
reg=[]
for name in bs:
    bt=bs[name].get("totals",{}); at=as_[name].get("totals",{})
    for k in ("pseudo_restored","sig_full_proven","desyncs"):
        if (at.get(k) or 0)<(bt.get(k) or 0) and k!="desyncs": reg.append((name,k,bt.get(k),at.get(k)))
        if k=="desyncs" and (at.get(k) or 0)>(bt.get(k) or 0): reg.append((name,k,bt.get(k),at.get(k)))
print("per-sample regressions",reg)
binc={(x["sample"],x["mod"],x["name"]) for x in b["incomplete"]}
ainc={(x["sample"],x["mod"],x["name"]) for x in a["incomplete"]}
print("inc before",len(binc),"after",len(ainc),"new inc",sorted(ainc-binc),"resolved",len(binc-ainc))
print("resolved by sample",collections.Counter(x[0] for x in binc-ainc).most_common())
print("remaining by sample",collections.Counter(x["sample"] for x in a["incomplete"]).most_common())
print("remaining kp/np/tp",collections.Counter((x["kp"],x["np"],x["tp"]) for x in a["incomplete"]))
print("remaining inferred any",sum(1 for x in a["incomplete"] if x["complete_inferred"] or x["complete_caller_inferred"] or x["complete_event_shape_inferred"] or x["complete_combined_inferred"]))
