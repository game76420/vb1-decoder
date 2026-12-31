#!/usr/bin/env python3
import collections, os, struct, sys, itertools
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
exec(open(os.path.join(HERE,"probe3.py")).read().split("tokfreq=")[0])
for name,rel in SAMPLES:
    path=os.path.join(ROOT,rel); rep=D.analyze(path,RT); ne=D.NEFile(open(path,"rb").read(),name)
    procs,segblob=all_procs(ne); chains={s["index"]:reloc_chains(ne,s) for s in ne.segments}
    descs=D._vb4_parse_descriptors(ne); desc_at={(d["segment"],d["off"]):d for d in descs}
    edges={}; pointed=set()
    for d in descs:
        r=chains[d["segment"]].get(d["off"]+26)
        if r and r[0]==2 and d["link"]:
            edges[(d["segment"],d["off"])]=(r[2],d["link"]); pointed.add((r[2],d["link"]))
    groups=[]; seen=set()
    for h in [d for d in descs if (d["segment"],d["off"]) not in pointed]:
        grp=[]; cur=(h["segment"],h["off"])
        while cur in desc_at and cur not in seen:
            seen.add(cur); grp.append(desc_at[cur]); cur=edges.get(cur)
        groups.append(grp)
    # form eligible keys like match_descriptors
    form_keys=[]
    for f in rep["forms"]:
        uniq={}
        for c in f["control_records"]:
            if c["index"] not in uniq: uniq[c["index"]]=c
            elif c["array_index"] is not None: uniq[c["index"]]=dict(uniq[c["index"]],array_index=c["array_index"])
        keys={}
        for c in uniq.values():
            if c["class_code"] is None or c["class_code"] in (22,23,255): continue
            g=0x1A+8*c["class_code"]+(1 if c["array_index"] is not None else 0)
            keys[(c["index"],g)]=c
        form_keys.append(keys)
    poss=[]
    for grp in groups:
        ks=[(d["index"],d["guid_byte"]) for d in grp]
        poss.append([fi for fi,keys in enumerate(form_keys) if all(k in keys for k in ks)])
    print(f"\n{name}: chains={len(groups)} sizes={[len(g) for g in groups]} poss={[len(p) for p in poss]} form_eligible={[len(k) for k in form_keys]} desc={len(descs)}")
    # exact cover backtracking: assign each chain to a form, keys disjoint, cover all form keys? count solutions up to 5
    sols=[]
    order=sorted(range(len(groups)),key=lambda i:len(poss[i]))
    used=[set() for _ in form_keys]; assign={}
    def bt(j):
        if len(sols)>=5: return
        if j==len(order):
            if all(used[fi]==set(form_keys[fi]) for fi in range(len(form_keys))): sols.append(dict(assign))
            return
        gi=order[j]; ks={(d["index"],d["guid_byte"]) for d in groups[gi]}
        for fi in poss[gi]:
            if ks & used[fi]: continue
            used[fi]|=ks; assign[gi]=fi; bt(j+1); used[fi]-=ks; del assign[gi]
    bt(0)
    print(" exact-cover solutions(capped5)",len(sols))
    if sols:
        # descriptors with same form in all sols
        agree=sum(len(groups[gi]) for gi in range(len(groups)) if len({s[gi] for s in sols})==1)
        print(" chain-agree descriptors",agree,"/",len(descs))
