#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v31 D: runtime 預設 LOGFONT 靜態 dump (不執行)。"""
import os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(HERE,"pkg_before"))
import vb1_decoder as D
for ver,rel,segidx,center in [(1,"work_v3/orig/vbrun100.dll",107,0x22e8),
                              (2,"work_v6/runtime/VBRUN200.DLL",96,0xb58),
                              (3,"work_v6/runtime/VBRUN300.DLL",101,0xc02)]:
    data=open(os.path.join(ROOT,rel),"rb").read()
    ne=D.NEFile(data)
    seg=[s for s in ne.segments if s["index"]==segidx][0]
    sdata=ne.segment_bytes(seg)
    print(f"\n== VB{ver} seg{segidx} len={len(sdata)} System@{center:#x}")
    lo=center-64
    for off in range(lo,center+80,16):
        chunk=sdata[off:off+16]
        print(f" {off:#06x} {chunk.hex(' '):48} {chunk!r}")
    # LOGFONT guess: face at center, preceding 28 bytes fields
    print(" i16s before face:",struct.unpack_from("<14h",sdata,center-28))
    print(" u8s before face:",list(sdata[center-28:center]))
    # alias table VB3 seg101 0xbd8..
    if ver==3:
        print(" alias area u16s:",[hex(x) for x in struct.unpack_from("<16H",sdata,0xbd0)])
    if ver==2:
        print(" alias area u16s:",[hex(x) for x in struct.unpack_from("<16H",sdata,0xb30)])
