import json, collections
rows=json.load(open("work_v35/b_sig/census_v35.json"))
ds=[(r["name"],d) for r in rows for d in r.get("declares",[])]
print("pool",len(ds),"typed",sum(d["typed"] for _,d in ds),"strict",sum(d["strict"] for _,d in ds),"transfer",sum(d["transfer"] for _,d in ds))
un=[(s,d) for s,d in ds if not d["typed"]]
print("untyped",len(un),"calls0",sum(d["calls"]==0 for _,d in un),"calls>0",sum(d["calls"]>0 for _,d in un))
wc=[(s,d) for s,d in un if d["calls"]>0]
print("with calls: no arg_types (solver none/multi)",sum(not d["arg_types"] for _,d in wc))
for s,d in wc:
    if not d["arg_types"]: print(" solver",s,d["dll"],d["name"],"nargs",d["nargs"],"calls",d["calls"])
anypos=sum(1 for _,d in wc for a in d["arg_types"] if a["type"]=="Any")
print("with calls Any positions",anypos,"declares with Any",sum(any(a["type"]=="Any" for a in d["arg_types"]) for _,d in wc))
print("grades untyped with calls",collections.Counter(a["grade"] for _,d in wc for a in d["arg_types"]))
print("transfer source untyped",collections.Counter(d["transfer_source"] for _,d in un))
# positions
print("positions total",sum(len(d["arg_types"]) for _,d in ds))
