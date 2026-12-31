#!/usr/bin/env python3
# v41 B probe12: T variant stream decode attempt + APH descriptor ambiguity detail
import collections, os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
RT=os.path.join(ROOT,"work_v38/personal_src/runtime/VB40016.DLL")
runtime=D._Vb4RuntimeInfo(open(RT,"rb").read())
for name,rel in [("T1","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),
("T2","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE")]:
    data=open(os.path.join(ROOT,rel),"rb").read(); ne=D.NEFile(data,name)
    seg5=ne.segment_bytes([s for s in ne.segments if s["index"]==5][0])
    for ax in (0x20,0x13ca if name=="T1" else 0x13f6):
        w=D._vb4_desc_words(seg5,ax)
        start=ax-w[2]
        toks=D._vb4_decode_proc(seg5,start,ax,runtime)
        print(name,hex(ax),"desc",[hex(x) for x in w],"stream",hex(start),hex(ax),
              "toks",None if toks is None else len(toks))
        if toks:
            print(" first",[(hex(t["token"]),t["oplen"],t["proven"]) for t in toks[:20]])
            print(" last",[(hex(t["token"]),t["oplen"],t["proven"]) for t in toks[-20:]])
            print(" proven",sum(t["proven"] for t in toks),
                  "sem",collections.Counter((D._vb4_semantic(t["token"]) or (None,None,"未知"))[2] for t in toks))
    # all thunk-like / wrapper patterns in seg3?
    seg3=ne.segment_bytes([s for s in ne.segments if s["index"]==3][0])
    print(name,"seg3 head",seg3[:64].hex(),"thunk pat",len(D._VB4_THUNK_RE.findall(seg3)),
          "strings",[m.group()[:40] for m in __import__('re').finditer(rb"[ -~]{6,}",seg3)][:10])
# APH ambiguity: forms/controls/descriptors/chains
rel="work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"
data=open(os.path.join(ROOT,rel),"rb").read(); ne=D.NEFile(data,"APH")
rep=D.analyze(os.path.join(ROOT,rel),RT)
for f in rep["forms"]:
    print("APH form",f["name"],[(c["name"],c["class_guess"],c["index"],c["array_index"]) for c in f["control_records"]])
print("APH descriptors")
for d in rep["descriptors"]: print(d)
chains=D._vb4_reloc_chains(ne)
for d in rep["descriptors"]:
    print(" desc",d["segment"],d["off"],"link",d["link"],"link reloc",chains[d["segment"]].get(d["off"]+26),
          "handler relocs",[(h["slot"],chains[d["segment"]].get(d["off"]+30+h["slot"]+2)) for h in d["handlers"]])
