#!/usr/bin/env python3
import collections, os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
exec(open(os.path.join(HERE,"probe1.py")).read().split("RT=")[0].split("import vb1_decoder as D")[1].join(["import vb1_decoder as D\n",""]) if False else "")
SAMPLES=[
 ("QUOTEDAY","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE"),("WORDADAY","work_v38/f_vb4/samples/WORD10_4_ZIP/unpacked/WORDADAY.EXE"),
 ("APHVB423","work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),("RUMMY516","work_v38/f_vb4/samples/MRUMMY/unpacked/rummy516.EXE"),
 ("GINRUM16","work_v38/f_vb4/samples/GINRMM/unpacked/GINRUM16.EXE"),("TDEMO40","work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
 ("T1VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),("T2VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE"),
 ("fishoot","work_v37/e_blind/samples/fishoot/extracted/fishoot.exe"),("ctltk16","work_v38/e_blind/samples/CTLTK16_ZIP/extracted/ctltk16.exe"),
 ("SETUP1","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE")]

def reloc_chains(ne,seg):
    """NE reloc chain walk: entry off=head, word at pos=next (0xffff end)."""
    blob=ne.segment_bytes(seg); out={}
    for r in D._vb23_relocations(ne,seg):
        pos=r["off"]; seen=set()
        while pos!=0xFFFF and pos+2<=len(blob) and pos not in seen:
            seen.add(pos); nxt=struct.unpack_from("<H",blob,pos)[0]
            out[pos]=(r["type"],r["flags"],r["target_seg"],r["ord"])
            if nxt==pos: break
            pos=nxt
    return out

tot=collections.Counter()
for name,rel in SAMPLES:
    path=os.path.join(ROOT,rel); ne=D.NEFile(open(path,"rb").read(),name)
    procs,unres,segs=D._vb4_find_procs(ne)
    chains={s["index"]:reloc_chains(ne,s) for s in ne.segments}
    segblob={s["index"]:ne.segment_bytes(s) for s in ne.segments}
    print(f"\n== {name} chain sizes { {k:len(v) for k,v in chains.items() if v} } types {collections.Counter(v[:2] for c in chains.values() for v in c.values())}")
    # every thunk: dx loc = +10, ea seg loc=+15
    stats=collections.Counter()
    for s in ne.segments:
        blob=segblob[s["index"]]
        for m in D._VB4_THUNK_RE.finditer(blob):
            cx,ax,dx=[struct.unpack("<H",m.group(i))[0] for i in (1,2,3)]
            dxr=chains[s["index"]].get(m.start()+10); ear=chains[s["index"]].get(m.start()+15); eao=chains[s["index"]].get(m.start()+13)
            stats[("dx_reloc",dxr[:3] if dxr else None)]+=0
            stats[("has_dx",bool(dxr),"has_ea_seg",bool(ear),"has_ea_off",bool(eao))]+=1
            if dxr:
                tgt=dxr[2]; bb=segblob.get(tgt,b"")
                ok = ax>=2 and ax+24<=len(bb) and struct.unpack_from("<H",bb,ax-2)[0]==0x1069
                dw=[struct.unpack_from("<H",bb,ax+2*i)[0] for i in range(12)] if ax+24<=len(bb) else []
                stats[("dx_target_exitproc",ok)]+=1
                if not ok: print("  thunk dx tgt not exitproc",s["index"],hex(m.start()),hex(ax),"tgt",tgt,dw)
            else:
                print("  thunk no dx reloc",s["index"],hex(m.start()),hex(ax),hex(cx))
    print(" ",{k:v for k,v in stats.items() if v})
    # resolved proc segment == dx target?
    c=collections.Counter()
    for p in procs:
        dxr=chains[p["thunk_segment"]].get(p["thunk_offset"]+10)
        c[(dxr[2]==p["segment"] if dxr else None)]+=1
    print("  resolved seg==dx_target",dict(c))
    # descriptor relations
    rel_stats=collections.Counter()
    for p in procs:
        dw=p["descriptor_words"]
        if len(dw)>=12:
            rel_stats[("d3-d7",dw[3]-dw[7])]+=1
            rel_stats[("d9_vs_d7",(dw[7]-8)//4==dw[9],dw[7]%4)]+=1
            rel_stats[("d0mod4",dw[0]%4,dw[0]//4)]+=1
            rel_stats[("d4",dw[4])]+=1
            rel_stats[("d11_sign",dw[11] if dw[11]<0x8000 else dw[11]-0x10000)]+=0
            rel_stats[("cx16384",p["thunk_cx"]==16384)]+=1
    print("  desc rel",{k:v for k,v in rel_stats.items() if v and k[0]!="d11_sign"})
    d11=collections.Counter((p["descriptor_words"][11] if p["descriptor_words"][11]<0x8000 else p["descriptor_words"][11]-0x10000) for p in procs if len(p["descriptor_words"])>11)
    print("  d11 signed top",d11.most_common(12))
    # unresolved via dx target
    for u in unres:
        dxr=chains[u["thunk_segment"]].get(u["thunk_offset"]+10)
        print("  UNRES",u,"dx_reloc",dxr)
        if dxr:
            bb=segblob.get(dxr[2],b""); ax=u["ax"]
            if ax+24<=len(bb):
                print("    words@ax-2..",[hex(struct.unpack_from("<H",bb,ax-2+2*i)[0]) for i in range(14)])
    tot.update()
