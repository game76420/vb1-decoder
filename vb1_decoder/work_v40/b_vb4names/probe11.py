#!/usr/bin/env python3
import collections, os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
exec(open(os.path.join(HERE,"probe3.py")).read().split("tokfreq=")[0])
for name,rel in SAMPLES[:4]:
    ne=D.NEFile(open(os.path.join(ROOT,rel),"rb").read(),name)
    procs,segblob=all_procs(ne); chains={s["index"]:reloc_chains(ne,s) for s in ne.segments}
    print(name,"procs by seg",collections.Counter(p["segment"] for p in procs))
    if name=="APHVB423":
        for p in procs: print(" proc seg",p["segment"],"desc",hex(p["desc"]),"thunk",p["thunk_segment"],hex(p["thunk_offset"]),"cx",p["cx"],"dw",p["dw"])
        bb=segblob[5]
        for ax in (0x13c2,0x802,0x27b2):
            print(hex(ax),[hex(struct.unpack_from("<H",bb,ax-4+2*i)[0]) for i in range(16)])
        # wrapper relocs
        for off in (0xfba,0xf38):
            print(hex(off),[(hex(k-off),v) for k,v in sorted(chains[5].items()) if off<=k<off+40])
# all wrapper ea reloc + ax vs desc in any seg
cc=collections.Counter()
for name,rel in SAMPLES:
    ne=D.NEFile(open(os.path.join(ROOT,rel),"rb").read(),name)
    procs,segblob=all_procs(ne); chains={s["index"]:reloc_chains(ne,s) for s in ne.segments}
    descs={(p["segment"],p["desc"]) for p in procs}
    for p in procs:
        toks=D._vb4_decode_proc(segblob[p["segment"]],p["start"],p["end"],runtime)
        if not toks: continue
        for t in toks:
            if t["token"] in (0x158b,0x15a3,0x15a8):
                r1=chains[p["segment"]].get(t["pos"]+4)
                if not (r1 and r1[0]==2): continue
                tgtseg,tgtoff=r1[2],t["operands"][0]; bb=segblob[tgtseg]; code=bb[tgtoff:tgtoff+40]
                for i in range(len(code)-12):
                    if code[i]==0xB8 and code[i+3]==0xBA and code[i+6]==0xEA:
                        ax=struct.unpack_from("<H",code,i+1)[0]
                        rdx=chains[tgtseg].get(tgtoff+i+4); rea=chains[tgtseg].get(tgtoff+i+7)
                        cc[("ea_reloc",rea,"ax_in_descs_anyseg",any(d==ax for s,d in descs),"ax_seg_match",(rdx[2],ax) in descs if rdx else None)]+=1
                        # words at ax in rdx seg
                        if rdx:
                            bb2=segblob[rdx[2]]
                            cc[("word_ax-2",hex(struct.unpack_from("<H",bb2,ax-2)[0]) if 2<=ax<len(bb2) else None)]+=1
                        break
print(cc.most_common(20))
