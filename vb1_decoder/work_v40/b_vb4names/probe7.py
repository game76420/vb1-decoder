#!/usr/bin/env python3
import collections, os, struct, sys, re
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
exec(open(os.path.join(HERE,"probe3.py")).read().split("tokfreq=")[0])

for name,rel in SAMPLES:
    ne=D.NEFile(open(os.path.join(ROOT,rel),"rb").read(),name)
    procs,segblob=all_procs(ne)
    chains={s["index"]:reloc_chains(ne,s) for s in ne.segments}
    descs=D._vb4_parse_descriptors(ne)
    thunk_at={(p["thunk_segment"],p["thunk_offset"]):p for p in procs}
    hc=collections.Counter()
    for d in descs:
        ch=chains[d["segment"]]
        for h in d["handlers"]:
            # tail starts d.off+28? desc off = guid-2; header 2+16+12=30? parse: o=guid, off=o-2, fields at o+16..o+28, tail o+28 = off+30. slot i in tail.
            for base in (30,28):
                r=ch.get(d["off"]+base+h["slot"]+2)
                if r: hc[("base",base,r[0],r[2])]+=0; hc[("base_ok",base)]+=1
            r=ch.get(d["off"]+30+h["slot"]+2)
            if r:
                tp=thunk_at.get((r[2],h["stub_off"]))
                hc[("handler_thunk_resolved",bool(tp))]+=1
            else: hc[("handler_no_reloc",)]+=1
    print(name,"handler reloc",{k:v for k,v in hc.items() if v})
    # call target dump first few + stats: bytes at target in same seg, reloc at target+2?
    cc=collections.Counter(); shown=0
    for p in procs:
        toks=D._vb4_decode_proc(segblob[p["segment"]],p["start"],p["end"],runtime)
        if not toks: continue
        for t in toks:
            if t["token"]==0x1670 and len(t["operands"])>=2:
                argb,tgt=t["operands"][:2]; bb=segblob[p["segment"]]
                words=[struct.unpack_from("<H",bb,tgt+2*i)[0] for i in range(6)] if tgt+12<=len(bb) else []
                r=chains[p["segment"]].get(tgt+2); r0=chains[p["segment"]].get(tgt)
                cc[("reloc_tgt+2",r[0] if r else None,"reloc_tgt",r0[0] if r0 else None)]+=1
                # word0 = thunk offset in reloc target seg?
                if r and r[0]==2:
                    tp=thunk_at.get((r[2],words[0])) if words else None
                    cc[("call_target_thunk",bool(tp))]+=1
                    if tp: cc[("argb_vs_dw",argb,tp["dw"][9],tp["dw"][7])]+=0
                if shown<3:
                    shown+=1; print(f"  call@{p['segment']}:{t['pos']:#x} argb={argb} tgt={tgt:#x} words={[hex(w) for w in words]} reloc+2={r} reloc0={r0} bytes={bb[tgt:tgt+32].hex(' ')}")
    print(" call",{k:v for k,v in cc.items() if v})
    # descriptor raw dump first 2
    if name in ("QUOTEDAY","RUMMY516"):
        for d in descs[:3]:
            bb=segblob[d["segment"]]; o=d["off"]
            print(f"  desc seg{d['segment']}@{o:#x} idx={d['index']} guid={d['guid_byte']:#x} size={d['size']} link={d['link']:#x} c={d['c']}")
            print("   ",bb[o:o+30+d["size"]].hex(' '))
            print("   relocs in desc",[(hex(k-o),v) for k,v in sorted(chains[d["segment"]].items()) if o<=k<o+30+d["size"]])
