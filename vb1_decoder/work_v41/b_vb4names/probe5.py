#!/usr/bin/env python3
# v41 B probe5: seg50 descriptor record format
import collections, os, re, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
rt=open(os.path.join(ROOT,"work_v38/personal_src/runtime/VB40016.DLL"),"rb").read()
ne=D.NEFile(rt,"VB40016")
segs={s["index"]:ne.segment_bytes(s) for s in ne.segments}
b=segs[50]
names={}
for m in re.finditer(rb"[A-Za-z_][A-Za-z0-9_]{1,}",b):
    # name start must be preceded by NUL or padding
    if m.start()==0 or b[m.start()-1] in (0,):
        names[m.start()]=m.group().decode()
print("names",len(names))
for reclen in (8,10,12,14,16,18,20):
    for start in range(0xdd0,0xde8):
        ok=tot=0
        for i in range(start,0x11a8-reclen+1,reclen):
            v=struct.unpack_from("<H",b,i)[0]; tot+=1; ok+= v in names
        if tot and ok/tot>0.5:
            print(f"reclen={reclen} start={start:#x} nameoff {ok}/{tot}")
# dump 12-byte records from 0xdd8
print("\n12B records 0xdd8..")
for i in range(0xdd8,0x11a8,12):
    w=struct.unpack_from("<6H",b,i)
    print(f"{i:05x} name={names.get(w[0],hex(w[0])):24s} words={[hex(x) for x in w]} bytes={b[i:i+12].hex()}")
