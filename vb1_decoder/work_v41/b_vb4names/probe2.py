#!/usr/bin/env python3
# v41 B probe2: VB40016 static GUID / resource / string inventory
import collections, os, re, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
rt=open(os.path.join(ROOT,"work_v38/personal_src/runtime/VB40016.DLL"),"rb").read()
ne=D.NEFile(rt,"VB40016")
print("size",len(rt),"segments",[(s["index"],hex(s["flags"]),s["length"]) for s in ne.segments])
nr=D._vb4_named_resources(ne)
print("named res types",collections.Counter(r["type_name"] for r in nr))
for r in nr:
    if r["type_name"].upper() in ("TYPELIB",) or r["type_name"].upper().startswith("_IID"):
        print(r, rt[r["file_off"]:r["file_off"]+16].hex())
print("SLTG",[hex(m.start()) for m in re.finditer(b"SLTG",rt)])
print("MSFT",[hex(m.start()) for m in re.finditer(b"MSFT",rt)])
# GUID family e98916xx-45da-101b-b176-08002b336f60 raw bytes pattern
pat=re.compile(rb"[\x00-\xff]\x16\x89\xe9\xda\x45\x1b\x10\xb1\x76\x08\x00\x2b\x33\x6f\x60",re.S)
hits=[(hex(m.start()),rt[m.start()]) for m in pat.finditer(rt)]
print("e98916xx GUID hits in runtime",len(hits),hits[:80])
for name,guid in [("fcfb3d22","fcfb3d22-a0fa-1068-a738-08002b3371b5"),
                  ("a4c466b8","a4c466b8-499f-101b-bb78-00aa00383cbb"),
                  ("79b1f92x","79b1f926-ec2c-101a-b1f9-08002b2b8cda"),
                  ("ef404e01","ef404e01-eda6-101a-8daf-00dd010f7ebb")]:
    p=guid.split("-"); raw=struct.pack("<IHH",int(p[0],16),int(p[1],16),int(p[2],16))+bytes.fromhex(p[3]+p[4])
    print(name,"raw hits",[hex(m.start()) for m in re.finditer(re.escape(raw),rt)])
for kw in [b"Caption",b"IVB",b"_IID_",b"ZOrder",b"SetFocus",b"AddItem",b"ListIndex",
           b"BackColor",b"ForeColor",b"Visible",b"Enabled",b"Font",b"MousePointer",
           b"DragMode",b"TabIndex",b"ToolTipText",b"WhatsThisHelpID"]:
    print(kw, len(re.findall(re.escape(kw),rt)),
          [hex(m.start()) for m in re.finditer(re.escape(kw),rt)][:5])
# export names full
print("resident/nonresident name tables sample")
try:
    print(ne.summary())
except Exception as e: print(e)
