import json, collections
rows=json.load(open("work_v35/b_sig/census_v35.json"))
# find tag pair (k,-1510x) in template near param anchors; GT type of preceding frame param
corr=collections.defaultdict(collections.Counter); ex=[]
for r in rows:
    for p in r.get("procs",[]):
        w=r["tpl_words"].get(str(p["w10"])) or []
        anch={}
        for o in p["ops_uniq"]:
            if o>=4:
                wi=(o-4)//2
                if wi<len(w) and 6<=w[wi]<=400 and w[wi]%2==0: anch.setdefault(w[wi],wi)
        slots=[]
        if p["event"] and p["full"] and p["types"] and p["frame"]==4*len(p["types"]):
            slots=[(6+4*(len(p["types"])-1-i),t,b,True) for i,(t,b) in enumerate(zip(p["types"],p["byref"]))]
        elif p["frame_offsets"] and all(x is not None for x in p["frame_offsets"]):
            slots=[(fr,t,b,prov) for fr,t,b,prov in zip(p["frame_offsets"],p["types"],p["byref"],p["proven"])]
        for fr,t,b,prov in slots:
            wi=anch.get(fr)
            if wi is None: continue
            nxt=tuple(w[wi+1:wi+3])
            if len(nxt)==2 and nxt[1] in (-15103,-15102,-15101,-15100) and 0<=nxt[0]<=8:
                corr[nxt][(t,b,prov,p["full"])]+=1
                if len(ex)<20: ex.append((p["sample"],p["name"],fr,t,b,prov,nxt))
            if wi+1<len(w) and w[wi+1]==0:
                corr[("zero",)][(t,b,prov,p["full"])]+=1
for k,c in sorted(corr.items(),key=lambda kv:-sum(kv[1].values())): print(k,dict(c))
print(ex)
# access mn for array-tagged accessed params in inc/full
print("\narray tag accessed mn:")
cnt=collections.Counter()
for r in rows:
    for p in r.get("procs",[]):
        w=r["tpl_words"].get(str(p["w10"])) or []
        # map wi->mn
        bywi=collections.defaultdict(set)
        for m,ops in zip(p["mn"],p["operands"]):
            if ops and "LOCAL" in m:
                bywi[(ops[0]-4)//2].add(m)
        for wi in range(len(w)-2):
            if 6<=w[wi]<=400 and w[wi]%2==0 and w[wi+2] in (-15103,-15102,-15101) and 0<=w[wi+1]<=8:
                if wi in bywi:
                    cnt[tuple(sorted(bywi[wi]))]+=1
for k,v in cnt.most_common(20): print(v,k)
