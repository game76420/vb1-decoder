#!/usr/bin/env python3
# v41 B probe9: SLTG hexdump small samples
import os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
for name,rel in [("TDEMO40","work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
                 ("QUOTEDAY","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE")]:
    data=open(os.path.join(ROOT,rel),"rb").read(); ne=D.NEFile(data,name)
    for r in D._vb4_named_resources(ne):
        if r["type_name"].upper()!="TYPELIB": continue
        blob=data[r["file_off"]:r["file_off"]+r["length"]]
        print(f"== {name} len={len(blob)}")
        for i in range(0,len(blob),16):
            chunk=blob[i:i+16]
            print(f"{i:04x} {' '.join(f'{x:02x}' for x in chunk):48s} {''.join(chr(x) if 32<=x<127 else '.' for x in chunk)}")
