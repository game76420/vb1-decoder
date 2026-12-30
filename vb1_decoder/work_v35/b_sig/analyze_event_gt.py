import json, collections
rows=json.load(open("work_v34/b_sig_declare/census2_v34.json"))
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
        e=by.setdefault(fr,{"mn":set(),"nexts":collections.Counter(),"seqs":[]})
        e["mn"].add(m)
        if i+1<len(p["mn"]): e["nexts"][p["mn"][i+1]]+=1
        e["seqs"].append(tuple(p["mn"][i+1:i+6]))
    return by
slots=[]
for r in rows:
    if "procs" not in r: continue
    for p in r["procs"]:
        if not p["event"] or not p["full"] or not p["types"]: continue
        n=len(p["types"])
        if p["frame"]!=4*n: continue
        by=accesses(r,p)
        for pos,(typ,byref) in enumerate(zip(p["types"],p["byref"])):
            fr=6+4*(n-1-pos); e=by.get(fr)
            if e: slots.append((p,pos,typ,byref,e))
print("event GT accessed slots",len(slots),collections.Counter((t,b) for _,_,t,b,_ in slots))
bymn=collections.defaultdict(collections.Counter)
for p,pos,typ,byref,e in slots: bymn[tuple(sorted(e["mn"]))][(typ,byref)]+=1
for k,c in sorted(bymn.items(),key=lambda kv:-sum(kv[1].values()))[:25]: print(k,dict(c))
print("\nLONG-only event GT nexts:")
byn=collections.defaultdict(collections.Counter)
for p,pos,typ,byref,e in slots:
    if e["mn"]=={"LOAD_LOCAL_LONG"}:
        for n,c in e["nexts"].items(): byn[n][(typ,byref)]+=c
for n,c in sorted(byn.items(),key=lambda kv:-sum(kv[1].values())): print(n,dict(c))
