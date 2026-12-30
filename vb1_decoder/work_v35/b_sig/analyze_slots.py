import json, collections
rows=json.load(open("work_v35/b_sig/census_v35.json"))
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
        e=by.setdefault(fr,{"mn":set(),"nexts":set(),"nexts4":set()})
        e["mn"].add(m)
        if i+1<len(p["mn"]): e["nexts"].add(p["mn"][i+1])
        for k in range(i+1,min(len(p["mn"]),i+5)):
            if p["mn"][k].startswith(("BOS","CALL")): break
            e["nexts4"].add(p["mn"][k])
    return by
# GT slots: event (frame=4n assumed) + tile proven
gt=collections.defaultdict(collections.Counter)
incslots=[]
for r in rows:
    for p in r.get("procs",[]):
        by=accesses(r,p)
        if p["event"] and p["full"] and p["types"] and p["frame"]==4*len(p["types"]):
            for pos,(typ,byref) in enumerate(zip(p["types"],p["byref"])):
                fr=6+4*(len(p["types"])-1-pos); e=by.get(fr)
                if e: gt[tuple(sorted(e["mn"]))][(typ,byref,4)]+=1
        if p["frame_offsets"] and all(x is not None for x in p["frame_offsets"]):
            # slot widths from frame offsets sorted desc; slot = diff to next lower or frame-(first-6)
            fos=p["frame_offsets"]
            for pos,(fr,typ,byref,prov) in enumerate(zip(fos,p["types"],p["byref"],p["proven"])):
                slot=(fos[pos-1]-fr) if pos>0 else (p["frame"]-(fr-6))
                e=by.get(fr)
                key=tuple(sorted(e["mn"])) if e else None
                if prov and not p["event"]:
                    gt[key][(typ,byref,slot)]+=1
                if not p["full"] and not prov:
                    incslots.append((p,pos,fr,slot,e))
print("GT mn sets:")
for k,c in sorted(gt.items(),key=lambda kv:-sum(kv[1].values())):
    print(k,dict(c))
print("\nINC unproven slots detail:")
cnt=collections.Counter()
for p,pos,fr,slot,e in incslots:
    cnt[(tuple(sorted(e["mn"])) if e else None,slot,p["types_comb"][pos] if p["types_comb"] else None)]+=1
for k,v in cnt.most_common(30): print(v,k)
print("\nLONG inc nexts:")
byn=collections.Counter(); byn4=collections.Counter()
for p,pos,fr,slot,e in incslots:
    if e and e["mn"]=={"LOAD_LOCAL_LONG"}:
        for n in e["nexts"]: byn[n]+=1
        for n in e["nexts4"]: byn4[n]+=1
print("next",byn.most_common())
print("next4",byn4.most_common())
print("\nFAR_DWORD / INT inc examples:")
for p,pos,fr,slot,e in incslots:
    if e and e["mn"]!={"LOAD_LOCAL_LONG"}:
        print(p["sample"],p["name"],pos,"slot",slot,"mn",sorted(e["mn"]),"nexts",sorted(e["nexts"]),"comb",p["types_comb"],"types",p["types"])
