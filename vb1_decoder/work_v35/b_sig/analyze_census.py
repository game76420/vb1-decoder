import json, collections, struct
rows=json.load(open("work_v35/b_sig/census_v35.json"))
procs=[p for r in rows for p in r.get("procs",[])]
inc=[p for p in procs if not p["full"]]
print("procs",len(procs),"inc",len(inc))
print("inc sample",collections.Counter(p["sample"] for p in inc).most_common())
print("kp/np/tp/tile/scan",collections.Counter((p["kp"],p["np"],p["tp"],p["tile"],p["scan"]) for p in inc))
print("nparam",collections.Counter(p["nparam"] for p in inc))
print("comb",sum(p["comb"] for p in inc),"caller",sum(bool(p["types_caller"]) for p in inc),"eventshape",sum(bool(p["types_event"]) for p in inc),"v27",sum(bool(p["types_v27"]) for p in inc))
# unproven slots access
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
        e=by.setdefault(fr,{"mn":set(),"nexts":set(),"nexts4":set(),"ops":set()})
        e["mn"].add(m); e["ops"].add(o)
        if i+1<len(p["mn"]): e["nexts"].add(p["mn"][i+1])
        for k in range(i+1,min(len(p["mn"]),i+5)):
            if p["mn"][k].startswith(("BOS","CALL")): break
            e["nexts4"].add(p["mn"][k])
    return by
rowmap={}
for r in rows:
    for p in r.get("procs",[]): rowmap[id(p)]=r
cnt=collections.Counter(); slotcnt=collections.Counter()
for p in inc:
    r=rowmap[id(p)]; by=accesses(r,p)
    fos=p["frame_offsets"]
    if fos and all(x is not None for x in fos):
        un=[(pos,fr) for pos,(fr,prov) in enumerate(zip(fos,p["proven"])) if not prov]
        kinds=[]
        for pos,fr in un:
            e=by.get(fr)
            k=tuple(sorted(e["mn"])) if e else None
            kinds.append(k); slotcnt[k]+=1
        cnt[("tile/scan",tuple(kinds))]+=1
    else:
        cnt[("no_frame",p["np"],p["nparam"],p["frame"],len(by),tuple(p["call_nargs"]))]+=1
print("\nunproven slot access mn:")
for k,v in slotcnt.most_common(): print(v,k)
print("\ninc categories:")
for k,v in cnt.most_common(30): print(v,k)
# descriptor words GT correlation: full procs types vs words
print("\ndescriptor words distinct (full vs inc):")
full=[p for p in procs if p["full"]]
for i in range(28):
    fv=collections.Counter(p["words"][i] for p in full if len(p["words"])>i)
    iv=collections.Counter(p["words"][i] for p in inc if len(p["words"])>i)
    print(i,"full distinct",len(fv),fv.most_common(4),"inc distinct",len(iv))
# w12 blocks
print("\nw12 blocks:")
nz=0; tot=0; ex=[]
for r in rows:
    for off,h in (r.get("w12_blocks") or {}).items():
        b=bytes.fromhex(h); tot+=1
        if any(b): nz+=1; ex.append((r["name"],off,b[:64].hex()))
print("ext w12 blocks",tot,"nonzero192",nz)
for e in ex[:10]: print(e)
# pool records
print("\npool:")
allrecs=[(r["name"],rec) for r in rows for rec in r.get("pool_recs",[])]
print("records",len(allrecs),"dll",sum(rec["is_dll"] for _,rec in allrecs))
# gaps between records: off+1+len+3 vs next off
gaps=collections.Counter(); tailbytes=collections.Counter()
for r in rows:
    recs=r.get("pool_recs",[]); blob=bytes.fromhex(r["blob_hex"]) if r.get("blob_hex") else b""
    for a,b in zip(recs,recs[1:]):
        gaps[b["off"]-(a["off"]+1+len(a["name"])+3)]+=1
    for rec in recs:
        if blob:
            p=rec["off"]+1+len(rec["name"])+2
            if p<len(blob): tailbytes[blob[p]]+=1
print("record gaps",gaps.most_common())
print("tail byte after link",tailbytes.most_common())
print("link values distinct",len(set(rec["link"] for _,rec in allrecs)),collections.Counter(rec["link"] for _,rec in allrecs).most_common(5))
# duplicate names in pool per sample (alias second entry?)
dup=0; dupex=[]
for r in rows:
    names=[rec["name"].lower() for rec in r.get("pool_recs",[]) if not rec["is_dll"]]
    c=collections.Counter(names)
    d={k:v for k,v in c.items() if v>1}
    if d: dup+=1; dupex.append((r["name"],d))
print("samples with duplicate pool func names",dup,dupex[:10])
# ext words fields
print("\next words:")
exts=[(r["name"],off,w) for r in rows for off,w in (r.get("ext_words") or {}).items()]
print("ext recs",len(exts))
for i in range(28):
    vals=collections.Counter(w[i] for _,_,w in exts)
    print(i,"distinct",len(vals),vals.most_common(4))
