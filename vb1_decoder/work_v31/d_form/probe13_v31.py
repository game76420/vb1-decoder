#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v31 D: NE segment relocation 解析 (靜態), 解 lcall 目標。"""
import os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(HERE,"pkg_before"))
import vb1_decoder as D
rel="work_v6/runtime/VBRUN300.DLL"
data=open(os.path.join(ROOT,rel),"rb").read(); ne=D.NEFile(data)
def relocs(segidx):
    seg=[s for s in ne.segments if s["index"]==segidx][0]
    print("seg",seg)
    if not (seg["flags"]&0x0100):
        print(" no reloc flag"); return {}
    p=seg["file_off"]+seg["length"]
    n=struct.unpack_from("<H",data,p)[0]; p+=2
    print(" reloc count",n)
    out={}
    for i in range(n):
        typ,flags,off=struct.unpack_from("<BBH",data,p)
        a,b=struct.unpack_from("<HH",data,p+4)
        # flags&3: 0 internal ref (a=seg,b=off or ordinal),1 import ordinal,2 import name,3 OS fixup
        out[off]=(typ,flags,a,b)
        p+=8
    return out
for idx in (82,85,11,32):
    r=relocs(idx)
    for off in sorted(r):
        if off<0x600:
            print(f"  @{off:#x} type={r[off][0]} flags={r[off][1]} a={r[off][2]} b={r[off][3]:#x}")
