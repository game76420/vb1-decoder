import json, collections
rows=json.load(open("work_v34/b_sig_declare/census2_v34.json"))
# GT: full procs tile params accessed via LOAD_LOCAL_LONG only
def accesses(r,p):
    w=r["tpl_words"].get(str(p["w10"])) or []
    uniq=set(p["ops_uniq"]); by={}
    for i,(m,ops) in enumerate(zip(p["mn"],p["operands"])):
        if "LOCAL" not in m or not ops or ops[0] not in uniq: continue
        if m in ("LOCAL_CLEANUP","LOAD_LOCAL_VARIANT_ADDR","STORE_LOCAL_VARIANT"): continue
        o=ops[0]
        if o<4: continue
        wi=(o-4)//2
        if wi>=len(w): continue
        fr=w[wi]
        if not (6<=fr<=400 and fr%2==0): continue
        e=by.setdefault(fr,{"mn":set(),"nexts":collections.Counter(),"seqs":[],"ops":set()})
        e["mn"].add(m); e["ops"].add(o)
        if i+1<len(p["mn"]): e["nexts"][p["mn"][i+1]]+=1
        e["seqs"].append(tuple(p["mn"][i+1:i+5]))
    return by
gt=[]; inc=[]
for r in rows:
    if "procs" not in r: continue
    for p in r["procs"]:
        if not p["frame_offsets"] or any(x is None for x in p["frame_offsets"]): continue
        by=accesses(r,p)
        for pos,(fr,typ,prov,byref) in enumerate(zip(p["frame_offsets"],p["types"],p["proven"],p["byref"])):
            e=by.get(fr)
            if not e or e["mn"]!={"LOAD_LOCAL_LONG"}: continue
            (gt if prov else inc).append((p,pos,fr,typ,byref,e))
print("GT LONG-only proven slots",len(gt),collections.Counter((t,b) for _,_,_,t,b,_ in gt))
print("INC LONG-only unprov slots",len(inc))
# next mnemonic -> GT types
byn=collections.defaultdict(collections.Counter)
for p,pos,fr,typ,byref,e in gt:
    for n,c in e["nexts"].items(): byn[n][typ]+=c
for n,c in sorted(byn.items(),key=lambda kv:-sum(kv[1].values())):
    print("GT next",n,dict(c))
print()
byn2=collections.defaultdict(int)
for p,pos,fr,typ,byref,e in inc:
    for n,c in e["nexts"].items(): byn2[n]+=c
for n,c in sorted(byn2.items(),key=lambda kv:-kv[1]): print("INC next",n,c)
# op spacing example
for r in rows:
    if "procs" not in r: continue
    for p in r["procs"]:
        if p["full"] and p["frame_offsets"] and len(p["frame_offsets"])>=3 and all(x is not None for x in p["frame_offsets"]):
            by=accesses(r,p)
            print("spacing ex",p["sample"],p["name"],p["frame_offsets"],{fr:sorted(e["ops"]) for fr,e in by.items() if fr in p["frame_offsets"]})
            raise SystemExit
