#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v31 D: runtime Button/Edit/Scrollbar 類別名 xref (靜態)。"""
import os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(HERE,"pkg_before"))
import vb1_decoder as D
rel="work_v6/runtime/VBRUN300.DLL"
data=open(os.path.join(ROOT,rel),"rb").read(); ne=D.NEFile(data)
targets={0x146:"Button",0x14e:"Edit",0x154:"Scrollbar"}
# Edit offset check
seg100=[s for s in ne.segments if s["index"]==100][0]
d100=ne.segment_bytes(seg100)
for nm in (b"Button\x00",b"Edit\x00",b"Scrollbar\x00"):
    print(nm,[hex(i) for i in range(len(d100)) if d100.startswith(nm,i)][:8])
for off,nm in targets.items():
    needle=struct.pack("<H",off)
    print(f"\n{nm} @{off:#x}")
    for seg in ne.segments:
        d=ne.segment_bytes(seg); st=0
        while True:
            j=d.find(needle,st)
            if j<0: break
            # push imm16 = 68 lo hi ; mov r16,imm = B8-BF lo hi
            if j>0 and d[j-1] in (0x68,) or (j>0 and 0xb8<=d[j-1]<=0xbf):
                print(f" seg{seg['index']}@{j-1:#x} {d[max(0,j-9):j+14].hex(' ')}")
            st=j+1
