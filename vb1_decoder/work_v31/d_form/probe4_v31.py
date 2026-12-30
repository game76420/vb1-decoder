#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v31 D: runtime 描述子靜態探針 (不執行)。找 BackColor/ForeColor/
FontName 等描述子預設值 + 類別屬性陣列引用指紋。"""
import os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(HERE,"pkg_before"))
import vb1_decoder as D
WANT={"BackColor","ForeColor","FillColor","BorderColor","FontName",
      "FontSize","FontBold","Caption","BorderStyle","BackStyle"}
for ver,rel in [(1,"work_v3/orig/vbrun100.dll"),
                (2,"work_v6/runtime/VBRUN200.DLL"),
                (3,"work_v6/runtime/VBRUN300.DLL")]:
    data=open(os.path.join(ROOT,rel),"rb").read()
    ne=D.NEFile(data)
    o=data.find(b"BackColor\x00")
    seg=[s for s in ne.segments if s["file_off"]<=o<s["file_off"]+s["length"]][0]
    base=seg["file_off"]; seglen=seg["length"]
    def s_at(rel_):
        if rel_<0 or rel_>=seglen: return None
        e=data.find(b"\0",base+rel_)
        if e<0 or e-base-rel_>40 or e-base-rel_<2: return None
        s=data[base+rel_:e]
        if all(32<=c<127 for c in s) and s[:1].isalpha():
            return s.decode()
        return None
    def desc_name(off):
        if off<=0 or off+12>seglen: return None
        return s_at(struct.unpack_from("<H",data,base+off)[0])
    print(f"\n== VB{ver} seglen={seglen}")
    descs=[]
    for rel_ in range(0,seglen-12,2):
        nm=s_at(struct.unpack_from("<H",data,base+rel_)[0])
        if nm in WANT:
            # 描述子判準: 鄰居 +-12 也是描述子名, 或 type 高位合理
            typ=struct.unpack_from("<H",data,base+rel_+2)[0]
            neigh_ok = desc_name(rel_-12) or desc_name(rel_+12)
            if neigh_ok:
                field,default=struct.unpack_from("<Ii",data,base+rel_+4)
                descs.append((rel_,nm,typ,field,default))
    for off,nm,typ,field,default in descs:
        refs=[]
        for r in range(0,seglen-1,2):
            if struct.unpack_from("<H",data,base+r)[0]!=off or r==off:
                continue
            neigh=[]
            for k in range(-4,5):
                rr=r+2*k
                if not (0<=rr<seglen-1): neigh.append("?"); continue
                v=struct.unpack_from("<h",data,base+rr)[0]
                if k==0: neigh.append(f"[{nm}]")
                elif v>0: neigh.append(desc_name(v) or f"+{v:#x}")
                elif v<0: neigh.append(str(v))
                else: neigh.append("0")
            refs.append((r,neigh))
        print(f" {nm} desc@{off:#06x} type={typ:#06x} field={field:#010x} "
              f"default={default} ({default&0xffffffff:#010x}) refs={len(refs)}")
        for r,neigh in refs[:14]:
            print(f"    array@{r:#06x} {' '.join(neigh)}")
