#!/usr/bin/env python3
import collections, os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
exec(open(os.path.join(HERE,"probe3.py")).read().split("tokfreq=")[0])

for name,rel in SAMPLES:
    ne=D.NEFile(open(os.path.join(ROOT,rel),"rb").read(),name)
    procs,segblob=all_procs(ne)
    chains={s["index"]:reloc_chains(ne,s) for s in ne.segments}
    stubs=D._vb4_parse_stubs(ne); descs=D._vb4_parse_descriptors(ne)
    thunk_at={(p["thunk_segment"],p["thunk_offset"]):p for p in procs}
    stub_keys={(s["segment"],s["off"]) for s in stubs}
    print(f"\n== {name} thunks={len(procs)} stubs={len(stubs)} stub==thunk {len(stub_keys & set(thunk_at))} desc={len(descs)}")
    # stub fields vs thunk
    c=collections.Counter()
    for s in stubs:
        p=thunk_at.get((s["segment"],s["off"]))
        if p: c[("A==cx",s["a_field"]==p["cx"],"B==desc",s["body_off"]==p["desc"],"Cchain",chains[s["segment"]].get(s["off"]+10))]+=0; c[(s["a_field"]==p["cx"],s["body_off"]==p["desc"])]+=1
    print(" stub A/B match",dict(c))
    # handler y vs thunk segment candidates
    by_off=collections.defaultdict(list)
    for p in procs: by_off[p["thunk_offset"]].append(p)
    yc=collections.Counter(); yex=[]
    for d in descs:
        for h in d["handlers"]:
            cands=by_off.get(h["stub_off"],[])
            yc[("ncand",len(cands))]+=1
            yc[("y_in_cand_seg",h["y"] in [p["thunk_segment"] for p in cands])]+=1
            yc[("y",h["y"])]+=0
            if len(yex)<8: yex.append((d["segment"],hex(d["off"]),d["index"],h,[(p["thunk_segment"],p["segment"],hex(p["desc"])) for p in cands]))
    print(" handler",{k:v for k,v in yc.items() if v})
    for e in yex: print("  ",e)
    # call 1670 target
    cc=collections.Counter(); argbytes_by_target=collections.defaultdict(set)
    for p in procs:
        toks=D._vb4_decode_proc(segblob[p["segment"]],p["start"],p["end"],runtime)
        if not toks: continue
        for t in toks:
            if t["token"]==0x1670 and len(t["operands"])>=2:
                argb,tgt=t["operands"][:2]
                tp=thunk_at.get((p["segment"],tgt))
                cc[("target_thunk_same_seg",bool(tp))]+=1
                if tp: argbytes_by_target[(tp["thunk_segment"],tp["thunk_offset"])].add(argb)
            if t["token"] in (0x1675,0x161e) and t["operands"]:
                cc[(hex(t["token"]),"argb",t["operands"][0])]+=1
    print(" call",{k:v for k,v in cc.items() if k[0]=="target_thunk_same_seg"})
    print(" 1675/161e argb",sorted([(k,v) for k,v in cc.items() if k[0]!="target_thunk_same_seg"])[:20])
    # argbytes vs target desc
    ac=collections.Counter()
    for key,abs_ in argbytes_by_target.items():
        p=thunk_at[key]; dw=p["dw"]
        for a in abs_: ac[(a,dw[9],dw[7],dw[0],p["cx"]==16384)]+=1
    print(" call argb vs (d9,d7,d0,cx4000) top",ac.most_common(15))
    # descriptor segment relocs: what targets?
    for s in ne.segments:
        if s["flags"]==0x1d50:
            ch=chains[s["index"]]
            print(f"  descseg{s['index']} reloc targets {collections.Counter((v[0],v[2]) for v in ch.values())}")
