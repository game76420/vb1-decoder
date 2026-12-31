#!/usr/bin/env python3
import collections, os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
exec(open(os.path.join(HERE,"probe3.py")).read().split("tokfreq=")[0])
for name,rel in SAMPLES:
    path=os.path.join(ROOT,rel); ne=D.NEFile(open(path,"rb").read(),name)
    procs,segblob=all_procs(ne); chains={s["index"]:reloc_chains(ne,s) for s in ne.segments}
    descs=D._vb4_parse_descriptors(ne)
    desc_at={(d["segment"],d["off"]):d for d in descs}
    # link edges
    edges={}; pointed=set()
    for d in descs:
        r=chains[d["segment"]].get(d["off"]+26)
        if r and r[0]==2 and d["link"]:
            tgt=(r[2],d["link"]); edges[(d["segment"],d["off"])]=tgt; pointed.add(tgt)
    heads=[d for d in descs if (d["segment"],d["off"]) not in pointed]
    groups=[]
    seen=set()
    for h in heads:
        grp=[]; cur=(h["segment"],h["off"])
        while cur in desc_at and cur not in seen:
            seen.add(cur); grp.append(desc_at[cur]); cur=edges.get(cur)
        groups.append(grp)
    print(f"\n{name}: descs={len(descs)} heads={len(heads)} groups={[(len(g),collections.Counter(d['guid_byte'] for d in g).most_common(3)) for g in groups]} unseen={len(descs)-len(seen)}")
    # event proc signature by class/slot
    thunk_at={(p["thunk_segment"],p["thunk_offset"]):p for p in procs}
    sig=collections.defaultdict(collections.Counter)
    for d in descs:
        cls=D._FP_CLASS_NAMES.get((d["guid_byte"]-0x1A)//8 if d["guid_byte"]>=0x1A else -1)
        for h in d["handlers"]:
            r=chains[d["segment"]].get(d["off"]+30+h["slot"]+2)
            p=thunk_at.get((r[2],h["stub_off"])) if r else None
            if p:
                toks=D._vb4_decode_proc(segblob[p["segment"]],p["start"],p["end"],runtime)
                pos=set()
                if toks:
                    for t in toks:
                        if t["operands"] and D._vb4_signed(t["operands"][0]) in (6,10,14,18,22,26):
                            sem=D._vb4_semantic(t["token"])
                            if sem and "local" in sem[0] or t["token"] in (0x29bc,0x29c9,0x29da,0x29f3,0x2a01,0x3eff):
                                pos.add(D._vb4_signed(t["operands"][0]))
                sig[(cls,h["slot"])][(p["dw"][9],p["dw"][0],tuple(sorted(pos)),p["cx"])]+=1
    for k in sorted(sig,key=lambda x:(str(x[0]),x[1])):
        print("  ev",k,dict(sig[k]))
