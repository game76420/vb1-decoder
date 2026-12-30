#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v31 D: runtime 字串 xref 靜態搜尋 (不執行)。Helv/MS Sans Serif/
System 字串所在段 + 全段 u16 offset 參照位置。"""
import os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(HERE,"pkg_before"))
import vb1_decoder as D
for ver,rel in [(1,"work_v3/orig/vbrun100.dll"),
                (2,"work_v6/runtime/VBRUN200.DLL"),
                (3,"work_v6/runtime/VBRUN300.DLL")]:
    data=open(os.path.join(ROOT,rel),"rb").read()
    ne=D.NEFile(data)
    print(f"\n== VB{ver} segments={len(ne.segments)}")
    for nm in ("Helv","MS Sans Serif","MS Serif","System","Arial",
               "Courier","Times New Roman"):
        needle=nm.encode()+b"\x00"
        for seg in ne.segments:
            sdata=ne.segment_bytes(seg)
            start=0
            while True:
                i=sdata.find(needle,start)
                if i<0: break
                if i==0 or not (65<=sdata[i-1]<=122):
                    # context strings around
                    ctx=sdata[max(0,i-40):i+60]
                    print(f" {nm!r} seg{seg['index']}@{i:#x} flags={seg.get('flags')} ctx={ctx!r}")
                    # u16 refs in all segments
                    refs=[]
                    for seg2 in ne.segments:
                        d2=ne.segment_bytes(seg2)
                        nd=struct.pack("<H",i); st=0
                        while True:
                            j=d2.find(nd,st)
                            if j<0: break
                            refs.append((seg2['index'],j,d2[max(0,j-6):j+10].hex()))
                            st=j+1
                    print(f"   u16 refs={len(refs)} {refs[:12]}")
                start=i+1
