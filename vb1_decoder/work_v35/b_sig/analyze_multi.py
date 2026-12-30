import json, collections
rows=json.load(open("work_v35/b_sig/census_v35.json"))
for r in rows:
    for p in r.get("procs",[]):
        if (p["sample"],p["name"]) in [("GradeBook302","seg7_Proc0"),("GradeBook302","seg7_Proc20"),("Spades27","seg5_Proc0"),("GroceryManager202","seg4_Proc21")]:
            w=r["tpl_words"].get(str(p["w10"])) or []
            by=collections.defaultdict(set)
            for m,ops in zip(p["mn"],p["operands"]):
                if ops and "LOCAL" in m and ops[0]>=4:
                    wi=(ops[0]-4)//2
                    if wi<len(w): by[(wi,w[wi])].add(m)
            arr=[(m,ops) for m,ops in zip(p["mn"],p["operands"]) if "ARRAY" in m]
            print(p["sample"],p["name"],"n",p["nparam"],"acc",{k:sorted(v) for k,v in sorted(by.items()) if 6<=k[1]<=400},"arrayops",arr[:6],"comb",p["types_comb"])
