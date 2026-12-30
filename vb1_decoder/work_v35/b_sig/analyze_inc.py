import json, collections
rows=json.load(open("work_v34/b_sig_declare/census2_v34.json"))
inc=[]; full=[]
for r in rows:
    if "procs" not in r: continue
    words=r["tpl_words"]
    for p in r["procs"]:
        (full if p["full"] else inc).append((r,p))
print("inc",len(inc),"full",len(full))
# access mn per frame
def accesses(r,p):
    w=r["tpl_words"].get(str(p["w10"])) or []
    by=collections.defaultdict(lambda: {"mn":set(),"nexts":set(),"nexts4":set(),"ops":set()})
    # shared approx: ops_uniq only
    uniq=set(p["ops_uniq"])
    for i,(m,ops) in enumerate(zip(p["mn"],p["operands"])):
        if "LOCAL" not in m or not ops or ops[0] not in uniq: continue
        if m in ("LOCAL_CLEANUP","LOAD_LOCAL_VARIANT_ADDR","STORE_LOCAL_VARIANT"): continue
        o=ops[0]
        if o<4: continue
        wi=(o-4)//2
        if wi>=len(w): continue
        fr=w[wi]
        if not (6<=fr<=400 and fr%2==0): continue
        e=by[fr]; e["mn"].add(m); e["ops"].add(o)
        if i+1<len(p["mn"]): e["nexts"].add(p["mn"][i+1])
        for k in range(i+1,min(len(p["mn"]),i+5)):
            if p["mn"][k].startswith(("BOS","CALL")): break
            e["nexts4"].add(p["mn"][k])
    return by
cnt=collections.Counter(); ex=collections.defaultdict(list)
for r,p in inc:
    by=accesses(r,p)
    fos=p["frame_offsets"]
    if fos and all(x is not None for x in fos):
        for pos,(fr,typ,prov) in enumerate(zip(fos,p["types"],p["proven"])):
            if prov: continue
            e=by.get(fr)
            key=("tile_unprov", tuple(sorted(e["mn"])) if e else None)
            cnt[key]+=1
            if len(ex[key])<3: ex[key].append((p["sample"],p["name"],pos,fr,p["types"],p["types_comb"],sorted(e["nexts"]) if e else None,sorted(e["nexts4"]) if e else None))
    else:
        cnt[("no_frame_offsets",p["np"],p["nparam"],p["frame"],len(by))]+=1
        if len(ex[("nofr",)])<5: pass
for k,v in cnt.most_common(40):
    print(v,k)
    for e in ex.get(k,[])[:2]: print("   ",e)
# no frame offsets detail
nf=[(r,p) for r,p in inc if not (p["frame_offsets"] and all(x is not None for x in p["frame_offsets"]))]
print("no_frame",len(nf), collections.Counter((p["sample"]) for r,p in nf))
print("nf nparam/frame",collections.Counter((p["nparam"],p["frame"]) for r,p in nf).most_common(20))
print("nf call_nargs",collections.Counter(tuple(p["call_nargs"]) for r,p in nf).most_common(10))
for r,p in nf[:10]:
    by=accesses(r,p); print(p["sample"],p["name"],"np",p["np"],"nparam",p["nparam"],"frame",p["frame"],"call",p["call_nargs"],"acc",{fr:sorted(e["mn"]) for fr,e in sorted(by.items())},"comb",p["types_comb"])
