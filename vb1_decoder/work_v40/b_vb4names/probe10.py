#!/usr/bin/env python3
import collections, os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
exec(open(os.path.join(HERE,"probe3.py")).read().split("tokfreq=")[0])
cc=collections.Counter(); ex=[]
for name,rel in SAMPLES:
    ne=D.NEFile(open(os.path.join(ROOT,rel),"rb").read(),name)
    procs,segblob=all_procs(ne); chains={s["index"]:reloc_chains(ne,s) for s in ne.segments}
    proc_by_desc={(p["segment"],p["desc"]):p for p in procs}
    for p in procs:
        toks=D._vb4_decode_proc(segblob[p["segment"]],p["start"],p["end"],runtime)
        if not toks: continue
        for t in toks:
            if t["token"] in (0x158b,0x15a3,0x15a8):
                r1=chains[p["segment"]].get(t["pos"]+4)
                if not (r1 and r1[0]==2): continue
                tgtseg,tgtoff=r1[2],t["operands"][0]; bb=segblob[tgtseg]; code=bb[tgtoff:tgtoff+40]
                # find b8 ax ba dx ea
                found=None
                for i in range(len(code)-12):
                    if code[i]==0xB8 and code[i+3]==0xBA and code[i+6]==0xEA:
                        ax,dx=struct.unpack_from("<HH",code,i+1)[0],struct.unpack_from("<H",code,i+4)[0]
                        rdx=chains[tgtseg].get(tgtoff+i+4); rea=chains[tgtseg].get(tgtoff+i+9)
                        found=(i,ax,rdx,rea); break
                if found:
                    i,ax,rdx,rea=found
                    tp=proc_by_desc.get((rdx[2],ax)) if rdx and rdx[0]==2 else None
                    cc[("wrapper",i,"proc",bool(tp),"ea_reloc",rea)]+=1
                    if not tp and len(ex)<8: ex.append((name,tgtseg,hex(tgtoff),code.hex(),found))
                else:
                    cc[("no_wrapper",code[:8].hex())]+=1
                    if len(ex)<16: ex.append((name,tgtseg,hex(tgtoff),code.hex(),None))
print(cc.most_common(30))
for e in ex: print(e)
