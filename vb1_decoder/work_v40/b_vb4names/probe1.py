#!/usr/bin/env python3
import collections, os, struct, sys, json
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE)
import vb1_decoder as D
SAMPLES=[
 ("QUOTEDAY","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE"),
 ("WORDADAY","work_v38/f_vb4/samples/WORD10_4_ZIP/unpacked/WORDADAY.EXE"),
 ("APHVB423","work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),
 ("RUMMY516","work_v38/f_vb4/samples/MRUMMY/unpacked/rummy516.EXE"),
 ("GINRUM16","work_v38/f_vb4/samples/GINRMM/unpacked/GINRUM16.EXE"),
 ("TDEMO40","work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
 ("T1VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),
 ("T2VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE"),
 ("fishoot","work_v37/e_blind/samples/fishoot/extracted/fishoot.exe"),
 ("ctltk16","work_v38/e_blind/samples/CTLTK16_ZIP/extracted/ctltk16.exe"),
 ("SETUP1","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE"),
]
RT=os.path.join(ROOT,"work_v38/personal_src/runtime/VB40016.DLL")
runtime=D._Vb4RuntimeInfo(open(RT,"rb").read())

for name,rel in SAMPLES:
    path=os.path.join(ROOT,rel); data=open(path,"rb").read(); ne=D.NEFile(data,name)
    procs,unres,segs=D._vb4_find_procs(ne)
    # thunk raw + relocations per segment
    reloc_by_seg={}
    for s in ne.segments:
        reloc_by_seg[s["index"]]={r["off"]:r for r in D._vb23_relocations(ne,s)}
    print(f"\n== {name} segs={[(s['index'],hex(s['flags']),s['length']) for s in ne.segments]}")
    print(" reloc counts", {k:len(v) for k,v in reloc_by_seg.items() if v})
    # all thunks
    nth=0; ea_stats=collections.Counter(); unresolved_detail=[]
    proc_keys={(p["thunk_segment"],p["thunk_offset"]) for p in procs}
    for s in ne.segments:
        blob=ne.segment_bytes(s)
        for m in D._VB4_THUNK_RE.finditer(blob):
            nth+=1
            cx,ax,dx=[struct.unpack("<H",m.group(i))[0] for i in (1,2,3)]
            ea_off,ea_seg=struct.unpack_from("<HH",blob,m.start()+13)
            # reloc entries covering m.start()+? : ea at +12 opcode, +13 off, +15 seg
            rels=[(o-m.start(),reloc_by_seg[s["index"]][o]) for o in range(m.start(),m.start()+22) if o in reloc_by_seg[s["index"]]]
            ea_stats[(ea_off==ax, bool(rels))]+=1
            if (s["index"],m.start()) not in proc_keys:
                unresolved_detail.append((s["index"],hex(m.start()),hex(cx),hex(ax),hex(dx),hex(ea_off),hex(ea_seg),rels,
                    {idx: [hex(struct.unpack_from("<H",bb,ax+2*i)[0]) if ax+2*i+2<=len(bb) else None for i in range(-1,8)] for idx,bb in segs.items() if ax+16<=len(bb)}))
    print(f" thunks={nth} resolved={len(procs)} unres={len(unres)} ea_off==ax/reloc={dict(ea_stats)}")
    for u in unresolved_detail: print("  UNRES",u)
    # resolved: check ea_seg reloc target == proc segment? cx vs desc words
    match=collections.Counter()
    for p in procs:
        s=[x for x in ne.segments if x["index"]==p["thunk_segment"]][0]; blob=ne.segment_bytes(s)
        ea_off,ea_seg=struct.unpack_from("<HH",blob,p["thunk_offset"]+13)
        rels=[reloc_by_seg[p["thunk_segment"]][o] for o in range(p["thunk_offset"],p["thunk_offset"]+22) if o in reloc_by_seg[p["thunk_segment"]]]
        tgt=[r["target_seg"] for r in rels]
        match[(ea_off==p["desc"], p["segment"] in tgt, tuple(sorted(set(tgt)))== (p["segment"],))]+=1
        # cx relation
        dw=p["descriptor_words"]
        match[("cx",p["thunk_cx"],dw[0] if dw else None)]+=0
    print(" resolved ea/reloc match", {k:v for k,v in match.items() if v})
    # descriptor words distribution
    dwc=[collections.Counter() for _ in range(12)]
    for p in procs:
        for i,w in enumerate(p["descriptor_words"][:12]): dwc[i][w]+=1
    for i,c in enumerate(dwc): print(f"  desc[{i}] distinct={len(c)} top={c.most_common(8)}")
    cxv=collections.Counter(p["thunk_cx"] for p in procs)
    print("  thunk_cx top",cxv.most_common(10))
