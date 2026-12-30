import json, collections
rows=json.load(open("work_v35/b_sig/census_v35.json"))
# Spades19 access mn at frame26; Grocery21 etc already known
for r in rows:
    for p in r.get("procs",[]):
        if (p["sample"],p["name"]) in [("Spades27","seg5_Proc19"),("Spades27","seg5_Proc31"),("GradeBook302","seg7_Proc1"),("ViaPrint","seg5_Proc3")]:
            w=r["tpl_words"].get(str(p["w10"])) or []
            by=collections.defaultdict(set)
            for m,ops in zip(p["mn"],p["operands"]):
                if ops and "LOCAL" in m and ops[0]>=4:
                    wi=(ops[0]-4)//2
                    if wi<len(w): by[(wi,w[wi])].add(m)
            print(p["sample"],p["name"],{k:sorted(v) for k,v in sorted(by.items()) if 6<=k[1]<=400})
