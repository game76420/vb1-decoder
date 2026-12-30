import json, collections
rows=json.load(open("work_v35/b_sig/census_v35.json"))
def anchors(r,p):
    w=r["tpl_words"].get(str(p["w10"])) or []
    out={}
    for o in p["ops_uniq"]:
        if o>=4:
            wi=(o-4)//2
            if wi<len(w) and 6<=w[wi]<=400 and w[wi]%2==0:
                out.setdefault(w[wi],wi)
    return w,out
# GT: event + tile proven slots, neighbor words delta -2..+2
for delta in (-2,-1,1,2):
    corr=collections.defaultdict(collections.Counter)
    for r in rows:
        for p in r.get("procs",[]):
            w,anch=anchors(r,p)
            slots=[]
            if p["event"] and p["full"] and p["types"] and p["frame"]==4*len(p["types"]):
                slots=[(6+4*(len(p["types"])-1-i),t,b) for i,(t,b) in enumerate(zip(p["types"],p["byref"]))]
            elif p["frame_offsets"] and all(x is not None for x in p["frame_offsets"]):
                slots=[(fr,t,b) for fr,t,b,prov in zip(p["frame_offsets"],p["types"],p["byref"],p["proven"]) if prov]
            for fr,t,b in slots:
                wi=anch.get(fr)
                if wi is None: continue
                j=wi+delta
                if 0<=j<len(w): corr[w[j]][(t,b)]+=1
    tot=sum(sum(c.values()) for c in corr.values())
    maj=sum(max(c.values()) for c in corr.values())
    print(f"\ndelta {delta:+d} n={tot} distinct={len(corr)} purity={maj/tot:.3f}")
    for v,c in sorted(corr.items(),key=lambda kv:-sum(kv[1].values()))[:12]:
        print(" ",v,dict(c.most_common(4)))
print("\ntag inc examples comb:")
for r in rows:
    for p in r.get("procs",[]):
        if not p["full"] and p["name"] in ("seg4_Proc42","seg5_Proc13","seg5_Proc30","Icicle_Proc3","seg4_Proc3","seg4_Proc21","XView_Proc19","seg4_Proc15","seg5_Proc19","seg5_Proc32"):
            print(p["sample"],p["name"],"n",p["nparam"],"comb",p["types_comb"],"caller",p["types_caller"],"types",p["types"])
