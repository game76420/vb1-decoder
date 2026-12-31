#!/usr/bin/env python3
import collections, os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
exec(open(os.path.join(HERE,"probe3.py")).read().split("tokfreq=")[0])
# wrapper distinct targets + descriptor scan
for name,rel in SAMPLES:
    ne=D.NEFile(open(os.path.join(ROOT,rel),"rb").read(),name)
    procs,segblob=all_procs(ne); chains={s["index"]:reloc_chains(ne,s) for s in ne.segments}
    wrappers={}
    for seg,bb in segblob.items():
        # native wrapper pattern anywhere: 59 5a 36 a1 32 00 ... b8 ax ba dx ea (PROCCALLENGINE reloc)
        for i in range(len(bb)-28):
            if bb[i:i+6]==bytes.fromhex("595a36a13200") and bb[i+15]==0xB8 and bb[i+18]==0xBA and bb[i+21]==0xEA:
                ax=struct.unpack_from("<H",bb,i+16)[0]
                rdx=chains[seg].get(i+19); rea=chains[seg].get(i+22)
                if rdx and rea and rea[0]==3 and rea[3]==186:
                    wrappers[(seg,i)]=(rdx[2],ax)
    # descriptor scan in pcode segs (flags 1d10) + thunk segs
    scan=[]
    for s in ne.segments:
        if not (s["flags"]&0x10): continue
        bb=segblob[s["index"]]
        for ax in range(2,len(bb)-24,2):
            endtok=struct.unpack_from("<H",bb,ax-2)[0]
            if endtok not in (0x1069,0x104a,0x1032,0x103f): continue
            dw=[struct.unpack_from("<H",bb,ax+2*i)[0] for i in range(12)]
            if dw[0]%4 or not (4<=dw[0]<=64): continue
            if dw[3]!=dw[7]+14 or dw[7]%4 or dw[9]!=(dw[7]-8)//4: continue
            if dw[4] not in (8,10) or dw[5] or dw[6] or dw[8] or dw[10]: continue
            if not (0<dw[2]<=ax): continue
            scan.append((s["index"],ax,endtok,dw))
    thunk_descs={(p["segment"],p["desc"]) for p in procs}
    wrap_descs=set(wrappers.values())
    scan_descs={(s,a) for s,a,e,dw in scan}
    print(f"{name}: thunk_procs={len(procs)} wrappers={len(wrappers)} wrapper_targets={len(wrap_descs)} scan_descs={len(scan_descs)} scan∩thunk={len(scan_descs&thunk_descs)} scan∩wrap={len(scan_descs&wrap_descs)} wrap_not_scan={len(wrap_descs-scan_descs)} endtok={collections.Counter(hex(e) for s,a,e,dw in scan)}")
    # T detail
    if name.startswith("T1"):
        for p in procs:
            toks=D._vb4_decode_proc(segblob[p["segment"]],p["start"],p["end"],runtime)
            print(" T proc",p,"toks",len(toks) if toks else None,collections.Counter(hex(t["token"]) for t in toks).most_common(15) if toks else "")
            print("  first",[(hex(t["token"]),t["operands"][:4]) for t in toks[:25]] if toks else "")
