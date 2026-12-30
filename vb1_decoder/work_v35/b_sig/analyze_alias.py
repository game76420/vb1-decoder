import json, collections, re
rows=json.load(open("work_v35/b_sig/census_v35.json"))
# alias inferred name present in blob strings?
found=0; total=0; ex=[]
for r in rows:
    blob=bytes.fromhex(r["blob_hex"]) if r.get("blob_hex") else b""
    for d in r.get("declares",[]):
        a=d.get("alias_inferred")
        if a:
            total+=1
            if a.encode() in blob:
                found+=1; ex.append((r["name"],d["dll"],d["name"],a))
print("alias_inferred",total,"vb name bytes in id2 blob",found,ex[:10])
# export-style pool names
exp=[]
for r in rows:
    for rec in r.get("pool_recs",[]):
        if not rec["is_dll"] and (rec["name"].startswith("_") or rec["name"].islower()):
            exp.append((r["name"],rec["name"]))
print("export-style/lowercase pool names",len(exp),exp[:20])
# ext w0/w2 vs nargs
byw0=collections.defaultdict(collections.Counter)
for r in rows:
    ext=r.get("ext_words") or {}
    for d in r.get("declares",[]):
        for o in d.get("desc_offs") or []:
            w=ext.get(str(o))
            if w: byw0[w[0]][d["nargs"]]+=1
print("ext w0 top",sorted(byw0.items(),key=lambda kv:-sum(kv[1].values()))[:8])
# pool link hash chain: link=0 count, link target symbol?
links=collections.Counter()
for r in rows:
    recs=r.get("pool_recs",[]); start=r.get("pool_start") or 0
    syms={90+rec["off"]-start:rec["name"] for rec in recs}
    for rec in recs:
        links["zero" if rec["link"]==0 else "sentinel48" if rec["link"]==0x48 else "sym" if rec["link"] in syms else "other"]+=1
print("pool link target",links)
# blob printable strings not in pool (potential alias names) sample count
for r in rows[:0]: pass
