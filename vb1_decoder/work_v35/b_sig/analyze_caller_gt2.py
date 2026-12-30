import json, collections, importlib.util
s=importlib.util.spec_from_file_location("dec","work_v35/b_sig/backup_v34_decoder.py")
DEC=importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
def markers_mn(insns,idx):
    seq=[]
    for j in range(idx-1,max(-1,idx-80),-1):
        m=insns[j].get("mnemonic") or ""
        if m.startswith("BOS"): break
        seq.append(m)
    seq.reverse(); out=[]
    for i,m in enumerate(seq):
        if m=="ARG_FRAME_STORE_B":
            prev=seq[i-1] if i else ""
            if prev in ("PUSH_TYPE_8004","LOAD_LOCAL_TYPED"): out.append((m+":"+prev,("Variant",False)))
            elif prev=="INT_TO_LONG": out.append((m+":"+prev,("Long",False)))
            else: out.append((m,(None,None)))
        elif m in DEC._VB32_CALLER_MARKERS: out.append((m,DEC._VB32_CALLER_MARKERS[m]))
        elif m.startswith("LOAD_LOCAL_ADDR") or m.startswith("LOAD_GLOBAL_ADDR") or m=="LOAD_ARRAY_ELEM_ADDR_B":
            out.append((m,(None,None)))
    return out
rows=json.load(open("work_v35/b_sig/census_v35.json"))
gt=collections.defaultdict(collections.Counter); gain=[]; slotgain=0
for r in rows:
    procs=r.get("procs",[])
    if not procs: continue
    markers=collections.defaultdict(list)
    for p in procs:
        ins=[{"mnemonic":m,"operands":ops} for m,ops in zip(p["mn"],p["operands"])]
        for i,insn in enumerate(ins):
            m=insn["mnemonic"] or ""; ops=insn["operands"] or []
            if m in ("CALL_PROC","CALL_DESC") and len(ops)>=2 and ops[0]>0:
                mk=markers_mn(ins,i)
                if len(mk)==ops[0]: markers[ops[1]].append(tuple(mk))
    for p in procs:
        if p["event"] or not p["nparam"]: continue
        mks=markers.get(p["desc"],[])
        if not mks: continue
        covered=[]
        for pos in range(p["nparam"]):
            vals={m[pos][1] for m in mks if len(m)==p["nparam"]}
            mns={m[pos][0] for m in mks if len(m)==p["nparam"]}
            if len(vals)!=1: continue
            (t,b)=next(iter(vals))
            if not t: continue
            if p["full"] and pos<len(p["types"]):
                for mn in mns: gt[(mn,t,b)][(p["types"][pos],p["byref"][pos])]+=1
            elif not p["full"] and pos<len(p["proven"]) and not p["proven"][pos]:
                covered.append(pos)
        if not p["full"]:
            un=[i for i,x in enumerate(p["proven"]) if not x]
            if un and all(i in covered for i in un):
                gain.append((p["sample"],p["name"],p["nparam"],len(mks)))
            slotgain+=len(covered)
print("GT per marker mn (unique per proc position)")
for k,c in sorted(gt.items(),key=lambda kv:-sum(kv[1].values())):
    print(k,dict(c))
print("\ninc full gain est if caller unique proven",len(gain),"slots",slotgain)
for g in gain: print(g)
