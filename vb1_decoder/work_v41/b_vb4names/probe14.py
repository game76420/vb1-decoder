#!/usr/bin/env python3
# v41 B probe14: link chain -> form descriptor -> control set verification
import collections, os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
RT=os.path.join(ROOT,"work_v38/personal_src/runtime/VB40016.DLL")
def guid_str(g):
    return (f"{struct.unpack_from('<I',g,0)[0]:08x}-{struct.unpack_from('<H',g,4)[0]:04x}-"
            f"{struct.unpack_from('<H',g,6)[0]:04x}-{g[8]:02x}{g[9]:02x}-"+"".join(f"{b:02x}" for b in g[10:16]))
SAMPLES=[("QUOTEDAY","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE"),("WORDADAY","work_v38/f_vb4/samples/WORD10_4_ZIP/unpacked/WORDADAY.EXE"),
("APHVB423","work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),("RUMMY516","work_v38/f_vb4/samples/MRUMMY/unpacked/rummy516.EXE"),
("GINRUM16","work_v38/f_vb4/samples/GINRMM/unpacked/GINRUM16.EXE"),("TDEMO40","work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
("T1VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),("T2VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE"),
("fishoot","work_v37/e_blind/samples/fishoot/extracted/fishoot.exe"),("ctltk16","work_v38/e_blind/samples/CTLTK16_ZIP/extracted/ctltk16.exe"),
("SETUP1","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE")]
for name,rel in SAMPLES:
    data=open(os.path.join(ROOT,rel),"rb").read(); ne=D.NEFile(data,name)
    rep=D.analyze(os.path.join(ROOT,rel),RT)
    descs=rep["descriptors"]; chains=D._vb4_reloc_chains(ne)
    seg_blobs={s["index"]:ne.segment_bytes(s) for s in ne.segments}
    by_off={(d["segment"],d["off"]):d for d in descs}
    # form descriptors: link targets not in descs, parse GUID
    form_descs={}
    for d in descs:
        if not d["link"]: continue
        reloc=chains[d["segment"]].get(d["off"]+26)
        tgt=(reloc[2] if reloc and reloc[0]==2 else d["segment"], d["link"])
        if tgt not in by_off and tgt not in form_descs:
            blob=seg_blobs[tgt[0]]
            if tgt[1]+18<=len(blob) and blob[tgt[1]:tgt[1]+2]==b"\x03\x00":
                form_descs[tgt]=guid_str(blob[tgt[1]+2:tgt[1]+18])
    # chain follow
    groups=collections.defaultdict(list); orphans=[]
    for d in descs:
        cur=(d["segment"],d["off"]); seen=set(); end=None
        while True:
            if cur in form_descs: end=cur; break
            rec=by_off.get(cur)
            if rec is None or cur in seen: break
            seen.add(cur)
            if not rec["link"]: break
            reloc=chains[rec["segment"]].get(rec["off"]+26)
            cur=(reloc[2] if reloc and reloc[0]==2 else rec["segment"], rec["link"])
        if end: groups[end].append(d)
        else: orphans.append(d)
    # _IID resources
    res=[]
    for r in D._vb4_named_resources(ne):
        if r["type_name"].upper().startswith("_IID_"):
            blob=data[r["file_off"]:r["file_off"]+r["length"]]
            res.append((r["type_name"][5:],guid_str(blob[4:20])))
    print(f"== {name} forms={[f['name'] for f in rep['forms']]} iid_res={res}")
    print(f"   form_descs={form_descs} orphans={len(orphans)}/{len(descs)}")
    for end,ds in sorted(groups.items()):
        print(f"   chain->{end} {form_descs[end]} n={len(ds)} keys={sorted((d['index'],d['guid_byte']) for d in ds)}")
    for f in rep["forms"]:
        keys=sorted({(c["index"],0x1A+8*(c["class_code"] or 0)+(1 if c["array_index"] is not None else 0))
                     for c in f["control_records"] if c["class_code"] is not None and c["class_code"] not in (22,23,255)})
        print(f"   form {f['name']} keys={keys}")
