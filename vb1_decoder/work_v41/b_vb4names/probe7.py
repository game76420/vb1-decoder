#!/usr/bin/env python3
# v41 B probe7: seg50 pointer arrays / class tables structure
import collections, os, re, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
rt=open(os.path.join(ROOT,"work_v38/personal_src/runtime/VB40016.DLL"),"rb").read()
ne=D.NEFile(rt,"VB40016")
segs={s["index"]:ne.segment_bytes(s) for s in ne.segments}
b=segs[50]
names={}
for m in re.finditer(rb"[A-Za-z_][A-Za-z0-9_]{1,}",b):
    if m.start()==0 or b[m.start()-1]==0:
        names[m.start()]=m.group().decode()
def rec_name(off):
    if off+2>len(b): return None
    v=struct.unpack_from("<H",b,off)[0]
    return names.get(v)
# scan u16 runs in 0x1100..0x2000 that point to records (record name valid) or name offsets
for base in range(0x1100,0x2100,2):
    v=struct.unpack_from("<H",b,base)[0]
    rn=rec_name(v) if 0x300<=v<0x4500 else None
    nm=names.get(v)
    if rn or nm:
        print(f"{base:05x} -> {v:05x} rec={rn} name={nm}")
