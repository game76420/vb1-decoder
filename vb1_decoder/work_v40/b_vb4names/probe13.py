#!/usr/bin/env python3
import collections, os, struct, sys, re
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
exec(open(os.path.join(HERE,"probe3.py")).read().split("tokfreq=")[0])
for name,rel in SAMPLES:
    path=os.path.join(ROOT,rel); rep=D.analyze(path,RT)
    print(f"\n== {name} forms={[(f['name'],f['segment'],len(f['control_records'])) for f in rep['forms']]}")
    print(" desc segs",collections.Counter(d["segment"] for d in rep["descriptors"]),"totals desc",rep["totals"]["descriptors"],rep["totals"]["descriptors_matched_proven"],rep["totals"]["descriptors_matched_inferred"],rep["totals"]["descriptors_ambiguous"])
    print(" events slot/class",collections.Counter((e["class_guess"],e["slot"]) for e in rep["events"]).most_common(30))
    print(" typelib members",rep["public_member_entries"][:10])
    # descriptor link chain
    ne=D.NEFile(open(path,"rb").read(),name); segblob={s["index"]:ne.segment_bytes(s) for s in ne.segments}
    chains={s["index"]:reloc_chains(ne,s) for s in ne.segments}
    for d in rep["descriptors"][:5]:
        r=chains[d["segment"]].get(d["off"]+26)
        print("  desc",d["segment"],hex(d["off"]),"idx",d["index"],"guid",hex(d["guid_byte"]),"size",d["size"],"link",hex(d["link"]),"link_reloc",r,"c",d["c"],"handlers",d["handlers"])
