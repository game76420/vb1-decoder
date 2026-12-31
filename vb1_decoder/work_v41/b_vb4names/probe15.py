#!/usr/bin/env python3
# v41 B probe15: full descriptor GUIDs T1/APH/SETUP + form desc scan all samples + IID-class correlation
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
    seg_blobs={s["index"]:ne.segment_bytes(s) for s in ne.segments}
    # descriptor GUID families
    fams=collections.Counter()
    for d in rep["descriptors"]:
        blob=seg_blobs[d["segment"]]; g=guid_str(blob[d["off"]+2:d["off"]+18])
        fams[g[2:]]+=1
        if name.startswith("T1") or name.startswith("T2"):
            print(name,"desc",d["off"],"idx",d["index"],"guid",g,"size",d["size"],"link",d["link"])
    # form desc scan: 0300 GUID ffffffff 7000 in data segs
    fds=[]
    for s in ne.segments:
        if s["flags"]!=0x1D50: continue
        blob=seg_blobs[s["index"]]
        for off in range(len(blob)-32):
            if blob[off:off+2]==b"\x03\x00" and blob[off+18:off+22]==b"\xff\xff\xff\xff" and blob[off+22:off+24]==b"\x70\x00":
                fds.append((s["index"],off,guid_str(blob[off+2:off+18])))
    print(name,"desc_guid_families",dict(fams),"form_descs",fds)
    # IID-class correlation: classes present vs e98916xx low bytes in calls
    classes={c["class_code"] for f in rep["forms"] for c in f["control_records"] if c["class_code"] is not None}
    print("  classes present",sorted(classes),"expected iid low",sorted(hex(0x19+8*c) for c in classes if c<30))
