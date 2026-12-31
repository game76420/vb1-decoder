#!/usr/bin/env python3
# v41 B probe8: runtime data segment reloc/far-ptr array inventory
import collections, os, re, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
rt=open(os.path.join(ROOT,"work_v38/personal_src/runtime/VB40016.DLL"),"rb").read()
ne=D.NEFile(rt,"VB40016")
chains=D._vb4_reloc_chains(ne)
for seg in ne.segments:
    ch=chains.get(seg["index"],{})
    if ch:
        print(f"seg{seg['index']} flags={seg['flags']:#x} len={seg['length']} relocs={len(ch)}",
              collections.Counter((v[0],v[2]) for v in ch.values()).most_common(6))
# seg51 strings
b=ne.segment_bytes([s for s in ne.segments if s["index"]==51][0])
strs=[(m.start(),m.group().decode()) for m in re.finditer(rb"[ -~]{4,}",b)]
print("seg51 strings",len(strs),strs[:80])
b50=ne.segment_bytes([s for s in ne.segments if s["index"]==50][0])
print("seg50 0x1900..0x1980",b50[0x1900:0x1980].hex())
for i in range(0x18e8,0x19c0,16):
    chunk=b50[i:i+16]
    print(f"{i:05x} {' '.join(f'{x:02x}' for x in chunk):48s} {''.join(chr(x) if 32<=x<127 else '.' for x in chunk)}")
