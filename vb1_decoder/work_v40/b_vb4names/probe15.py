#!/usr/bin/env python3
import collections, os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
exec(open(os.path.join(HERE,"probe3.py")).read().split("tokfreq=")[0])
for name,rel in SAMPLES[:2]+[SAMPLES[10]]:
    path=os.path.join(ROOT,rel); rep=D.analyze(path,RT); ne=D.NEFile(open(path,"rb").read(),name)
    procs,segblob=all_procs(ne); chains={s["index"]:reloc_chains(ne,s) for s in ne.segments}
    descs=D._vb4_parse_descriptors(ne); desc_at={(d["segment"],d["off"]):d for d in descs}
    edges={}; pointed=set()
    for d in descs:
        r=chains[d["segment"]].get(d["off"]+26)
        if r and r[0]==2 and d["link"]:
            edges[(d["segment"],d["off"])]=(r[2],d["link"]); pointed.add((r[2],d["link"]))
    print(f"\n{name}")
    for f in rep["forms"]:
        uniq={}
        for c in f["control_records"]:
            uniq.setdefault(c["index"],c)
        print(f" form {f['name']} seg{f['segment']} uniq={len(uniq)}",[(c["index"],c["class_guess"],c["name"]) for c in uniq.values()])
    seen=set()
    for h in [d for d in descs if (d["segment"],d["off"]) not in pointed]:
        grp=[]; cur=(h["segment"],h["off"])
        while cur in desc_at and cur not in seen:
            seen.add(cur); d=desc_at[cur]; grp.append((d["index"],hex(d["guid_byte"]),d["size"])); cur=edges.get(cur)
        print(" group",grp)
    # cx vs proc segment/form event
    print(" cx values",collections.Counter(p["cx"] for p in procs).most_common(10))
