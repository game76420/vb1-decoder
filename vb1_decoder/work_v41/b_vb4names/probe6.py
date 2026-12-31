#!/usr/bin/env python3
# v41 B probe6: seg50 8B descriptor records + pointer arrays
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
for start in (0xdd8,0xddc,0xde0):
    for reclen in (6,8,10,12):
        ok=tot=0
        for i in range(start,0x1130-reclen+1,reclen):
            v=struct.unpack_from("<H",b,i)[0]; tot+=1; ok+= v in names
        print(f"start={start:#x} reclen={reclen} {ok}/{tot}")
print("\n8B records 0xdd8..0x1130")
recs={}
for i in range(0xdd8,0x1130,8):
    w=struct.unpack_from("<4H",b,i)
    recs[i]=w
    print(f"{i:05x} {names.get(w[0],hex(w[0])):24s} f1={w[1]:04x} f2={w[2]:04x} f3={w[3]:04x}")
print("\npointer array 0x112c..0x11a8 as u16 -> record name")
for i in range(0x112c,0x11a8,2):
    v=struct.unpack_from("<H",b,i)[0]
    w=recs.get(v)
    print(f"{i:05x} -> {v:05x} {names.get(w[0],hex(w[0])) if w else '?'} {w}")
# relocations in seg50
chains=D._vb4_reloc_chains(ne)
ch=chains.get(50,{})
print("\nseg50 relocs",len(ch),collections.Counter((v[0],v[2]) for v in ch.values()).most_common(10))
for pos in sorted(ch)[:40]: print(hex(pos),ch[pos],b[pos:pos+4].hex())
