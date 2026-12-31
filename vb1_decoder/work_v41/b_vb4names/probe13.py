#!/usr/bin/env python3
# v41 B probe13: descriptor segment tail (form descriptors) APH/SETUP/T1
import collections, os, struct, sys, re
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
def guid_str(g):
    return (f"{struct.unpack_from('<I',g,0)[0]:08x}-{struct.unpack_from('<H',g,4)[0]:04x}-"
            f"{struct.unpack_from('<H',g,6)[0]:04x}-{g[8]:02x}{g[9]:02x}-"+"".join(f"{b:02x}" for b in g[10:16]))
for name,rel in [("APH","work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),
("SETUP","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE"),
("T1","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),
("QUOTE","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE")]:
    data=open(os.path.join(ROOT,rel),"rb").read(); ne=D.NEFile(data,name)
    print(f"== {name}")
    for seg in ne.segments:
        if seg["flags"]!=0x1D50: continue
        blob=ne.segment_bytes(seg)
        print(f" seg{seg['index']} len={len(blob)}")
        # GUID-like records: scan for 03 00 prefix pattern used by parser, plus all offsets referenced by links
        descs=D._vb4_parse_descriptors(ne)
        links=sorted({d["link"] for d in descs if d["segment"]==seg["index"] and d["link"]})
        known={d["off"] for d in descs if d["segment"]==seg["index"]}
        print("  link targets not in descriptors:",[x for x in links if x not in known])
        for off in links:
            if off in known: continue
            print(f"  @{off} {blob[off:off+64].hex()}")
            if off+18<=len(blob):
                print(f"    guid@+2 {guid_str(blob[off+2:off+18])} words={[hex(x) for x in struct.unpack_from('<8H',blob,off+18)]}")
        # strings in segment
        print("  strings",[(m.start(),m.group().decode()) for m in re.finditer(rb"[ -~]{4,}",blob)][:30])
