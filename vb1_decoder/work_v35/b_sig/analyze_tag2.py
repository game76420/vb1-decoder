import json, collections
rows=json.load(open("work_v35/b_sig/census_v35.json"))
def accesses(r,p):
    w=r["tpl_words"].get(str(p["w10"])) or []
    uniq=set(p["ops_uniq"]); by={}
    for i,(m,ops) in enumerate(zip(p["mn"],p["operands"])):
        if "LOCAL" not in m or not ops or ops[0] not in uniq: continue
        o=ops[0]
        if o<4: continue
        wi=(o-4)//2
        if wi>=len(w): continue
        fr=w[wi]
        e=by.setdefault((wi,fr),set()); e.add(m)
    return by
for r in rows:
    for p in r.get("procs",[]):
        if (p["sample"],p["name"]) in [("GroceryManager202","seg4_Proc21"),("GroceryManager202","seg4_Proc3"),("Spades27","seg5_Proc13"),("Spades27","seg7_Proc15"),("ICICLE.EXE","Icicle_Proc3"),("GradeBook302","seg4_Proc42"),("3DXWD.EXE","XView_Proc19"),("WinBond31a","ee1_Proc36"),("PrintSwitch13","seg5_Proc0")]:
            print(p["sample"],p["name"],"n",p["nparam"],"frame",p["frame"],"acc",{k:sorted(v) for k,v in sorted(accesses(r,p).items()) if 6<=k[1]<=400})
