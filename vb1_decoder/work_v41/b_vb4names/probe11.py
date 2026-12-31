#!/usr/bin/env python3
# v41 B probe11: T1/T2 variant + descriptor ambiguity (APH/SETUP)
import collections, os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
RT=os.path.join(ROOT,"work_v38/personal_src/runtime/VB40016.DLL")
for name,rel in [("T1","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),
("T2","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE")]:
    data=open(os.path.join(ROOT,rel),"rb").read(); ne=D.NEFile(data,name)
    print(f"== {name} size={len(data)} segs={[(s['index'],hex(s['flags']),s['length']) for s in ne.segments]}")
    print(" imports",ne.summary()["imported_modules"])
    chains=D._vb4_reloc_chains(ne)
    procs,unres,segs=D._vb4_find_procs(ne,chains=chains)
    print(" procs",procs,"unres",unres)
    for u in unres:
        blob=ne.segment_bytes([s for s in ne.segments if s["index"]==u["thunk_segment"]][0])
        print(f"  thunk seg{u['thunk_segment']}@{u['thunk_offset']:#x} bytes={blob[u['thunk_offset']:u['thunk_offset']+24].hex()}")
        dxrel=chains[u["thunk_segment"]].get(u["thunk_offset"]+10)
        print("   dx reloc",dxrel)
        if dxrel:
            tb=segs.get(dxrel[2]) or ne.segment_bytes([s for s in ne.segments if s["index"]==dxrel[2]][0])
            ax=u["ax"]; w=D._vb4_desc_words(tb,ax)
            print(f"   desc seg{dxrel[2]} ax={ax:#x} words={[hex(x) for x in w]}")
            print(f"   stream tail {tb[max(0,ax-64):ax+24].hex()}")
    rep=D.analyze(os.path.join(ROOT,rel),RT)
    print(" totals",{k:rep["totals"][k] for k in ("forms","controls_total","descriptors","events_total","thunks","resolved_procs","declares_complete","declare_candidates")})
    print(" forms",[(f["name"],[(c["name"],c["class_guess"],c["index"]) for c in f["control_records"]]) for f in rep["forms"]])
    print(" events",rep["events"])
    print(" declares",[(d["name"],d.get("dll")) for d in rep["declares"]])
    print(" public",rep["public_members"],"typelib",rep["typelib_members"])
    print(" descriptors",rep["descriptors"])
# descriptor ambiguity
for name,rel in [("APH","work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),
("SETUP","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE")]:
    rep=D.analyze(os.path.join(ROOT,rel),RT)
    print(f"== {name} desc proven/inferred/ambig",rep["totals"]["descriptors_matched_proven"],rep["totals"]["descriptors_matched_inferred"],rep["totals"]["descriptors_ambiguous"])
    for e in rep["events"]:
        if not e["form"]:
            print("  unbound event",e)
