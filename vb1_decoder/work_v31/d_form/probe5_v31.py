#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v31 D: common 描述子表 dump (靜態)。Caption 描述子起 8-byte 條目
{name u16,type u16,field u32} 與 12-byte 混排判讀。"""
import os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(HERE,"pkg_before"))
import vb1_decoder as D
for ver,rel,start in [(1,"work_v3/orig/vbrun100.dll",0x13c0),
                      (2,"work_v6/runtime/VBRUN200.DLL",0x1258),
                      (3,"work_v6/runtime/VBRUN300.DLL",0x147c)]:
    data=open(os.path.join(ROOT,rel),"rb").read()
    ne=D.NEFile(data)
    o=data.find(b"BackColor\x00")
    seg=[s for s in ne.segments if s["file_off"]<=o<s["file_off"]+s["length"]][0]
    base=seg["file_off"]; seglen=seg["length"]
    def s_at(rel_):
        if rel_<0 or rel_>=seglen: return None
        e=data.find(b"\0",base+rel_)
        if e<0 or e-base-rel_>40 or e-base-rel_<1: return None
        s=data[base+rel_:e]
        return s.decode() if all(32<=c<127 for c in s) else None
    print(f"\n== VB{ver} from {start:#x}")
    # 先找 BackColor 描述子位置, 回溯找表頭: 往前 8-byte 步進名字可讀
    bc=None
    for rel_ in range(0,seglen-12,2):
        if s_at(struct.unpack_from("<H",data,base+rel_)[0])=="BackColor":
            bc=rel_; break
    print("BackColor desc",hex(bc))
    for off in range(bc-8*14, bc+8*30, 8):
        name_off,typ,field=struct.unpack_from("<HHI",data,base+off)
        print(f" {off:#06x} name={s_at(name_off)!r:22} type={typ:#06x} field={field:#010x} "
              f"raw={data[base+off:base+off+8].hex()}")
