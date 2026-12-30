import json, collections, importlib.util
s=importlib.util.spec_from_file_location("dec","work_v35/b_sig/backup_v34_decoder.py")
DEC=importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
rows=json.load(open("work_v35/b_sig/census_v35.json"))
# collect caller markers per desc per sample
gt=collections.defaultdict(collections.Counter); inc_est=collections.Counter(); examples=[]
for r in rows:
    procs=r.get("procs",[])
    if not procs: continue
    markers=collections.defaultdict(list)
    for p in procs:
        ins=[{"mnemonic":m,"operands":ops} for m,ops in zip(p["mn"],p["operands"])]
        for i,insn in enumerate(ins):
            m=insn["mnemonic"] or ""; ops=insn["operands"] or []
            if m in ("CALL_PROC","CALL_DESC") and len(ops)>=2 and ops[0]>0:
                mk=DEC._vb32_caller_markers(ins,i)
                if len(mk)==ops[0]:
                    markers[ops[1]].append(tuple(mk))
    for p in procs:
        if p["event"] or not p["nparam"]: continue
        mks=markers.get(p["desc"],[])
        if not mks: continue
        for pos in range(p["nparam"]):
            vals={m[pos] for m in mks if len(m)==p["nparam"]}
            if len(vals)!=1: continue
            (t,b)=next(iter(vals))
            if not t: continue
            if p["full"] and pos<len(p["types"]):
                gt[(t,b)][(p["types"][pos],p["byref"][pos])]+=1
            elif not p["full"]:
                # unproven slot?
                if pos<len(p["proven"]) and not p["proven"][pos]:
                    inc_est[(t,b,len(mks)>=2)]+=1
print("GT caller marker -> true type")
for k,c in sorted(gt.items(),key=lambda kv:-sum(kv[1].values())):
    print(k,dict(c),"purity",round(max(c.values())/sum(c.values()),4))
print("\nINC unproven slot caller marker unique")
for k,v in inc_est.most_common(): print(k,v)
