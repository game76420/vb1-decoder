#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v25 C: runtime common 屬性陣列原始代碼探針（靜態）。
類別陣列正值=描述子偏移、負值=common 代碼。dump 已知類別陣列
(work_v15 probe6b 位址) 與 common 描述子區，找 Caption/FontName/
BackColor/ForeColor/BorderStyle common 描述子預設。"""
import os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_decoder as D

# probe6b_out.txt 類別陣列位址 (seg 相對)
ARRAYS = {
 3: {"Label": 0x1f22, "Frame": 0x1e70, "CommandButton": 0x2528,
     "CheckBox": 0x17b8, "Menu": 0x22ce, "Image": 0x1fd0,
     "TextBox": 0x1af6, "Form": 0x1da8},
 2: {"Label": 0x1c50, "Frame": 0x1baa, "CommandButton": 0x2224,
     "CheckBox": 0x1566, "Menu": 0x1fde, "Image": 0x1cf6,
     "TextBox": 0x188e, "Form": 0x1aec},
}
for ver, rel in [(2, "work_v6/runtime/VBRUN200.DLL"),
                 (3, "work_v6/runtime/VBRUN300.DLL"),
                 (1, "work_v3/orig/vbrun100.dll")]:
    data = open(os.path.join(ROOT, rel), "rb").read()
    ne = D.NEFile(data)
    o = data.find(b"BackColor\x00")
    seg = [s for s in ne.segments if s["file_off"] <= o < s["file_off"] + s["length"]][0]
    base, slen = seg["file_off"], seg["length"]
    def s_at(r):
        if r >= slen: return None
        e = data.find(b"\0", base + r)
        if e < 0 or e - base - r > 40: return None
        s = data[base + r:e]
        if len(s) >= 2 and all(32 <= c < 127 for c in s) and s[:1].isalpha():
            return s.decode()
        return None
    def desc(off):
        if off <= 0 or off + 12 > slen: return None
        nameoff, typ, f3, f4, default = struct.unpack_from("<HHHHi", data, base + off)
        return (s_at(nameoff), typ, f3, f4, default)
    print(f"\n== VB{ver} seg{seg['index']} len={slen}")
    if ver in ARRAYS:
        for cls, arr in ARRAYS[ver].items():
            vals = []
            for k in range(60):
                v = struct.unpack_from("<h", data, base + arr + 2*k)[0]
                if v == 0: break
                vals.append(v)
            print(f" {cls} arr@{arr:#x} n={len(vals)}")
            for k, v in enumerate(vals):
                if v > 0:
                    d = desc(v)
                    print(f"   {k:2d} +{v:#06x} {d}")
                else:
                    print(f"   {k:2d} common {v}")
    # 字型名字串附近 dump (VB3 Helv/MS Sans Serif/MS Serif)
    for pat in [b"Helv\x00", b"MS Sans Serif\x00"]:
        i = data.find(pat, base, base + slen)
        if i >= 0:
            r = i - base
            print(f" string {pat!r} @{r:#x} context={data[base+r-32:base+r+64]!r}")
