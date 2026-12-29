#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""runtime 描述子預設探針（靜態分析，不執行 runtime）。
描述子 12B: [name_off u16][type u16][f3 u16][f4 u16][default i32]
(work_v15/color/report.md §2)。掃資料段 stride-12 鏈，列
BorderStyle/FontName/FontSize/FontBold 等描述子與預設值。"""
import os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_decoder as D

WANT = {"BorderStyle", "FontName", "FontSize", "FontBold", "FontItalic",
        "BackStyle", "Alignment", "BorderWidth", "FillStyle", "Shape",
        "DrawStyle", "Enabled", "Visible"}
for ver, rel in [(1, "work_v3/orig/vbrun100.dll"),
                 (2, "work_v6/runtime/VBRUN200.DLL"),
                 (3, "work_v6/runtime/VBRUN300.DLL")]:
    data = open(os.path.join(ROOT, rel), "rb").read()
    ne = D.NEFile(data)
    o = data.find(b"BackColor\x00")
    seg = [s for s in ne.segments
           if s["file_off"] <= o < s["file_off"] + s["length"]][0]
    base = seg["file_off"]
    def s_at(rel_):
        if rel_ >= seg["length"]:
            return None
        e = data.find(b"\0", base + rel_)
        if e < 0 or e - base - rel_ > 40:
            return None
        s = data[base + rel_:e]
        if len(s) >= 2 and all(32 <= c < 127 for c in s) \
                and s[:1].isalpha():
            return s.decode()
        return None
    print(f"\n== VB{ver} seg{seg['index']} len={seg['length']}")
    seen = set()
    for rel_ in range(0, seg["length"] - 12, 2):
        name = s_at(struct.unpack_from("<H", data, base + rel_)[0])
        if name not in WANT:
            continue
        # 驗證 stride-12 鄰居也是描述子（前或後）
        def is_desc(r):
            return 0 <= r < seg["length"] - 12 and \
                s_at(struct.unpack_from("<H", data, base + r)[0])
        if not (is_desc(rel_ - 12) or is_desc(rel_ + 12)):
            continue
        if rel_ in seen:
            continue
        seen.add(rel_)
        nameoff, typ, f3, f4, default = struct.unpack_from(
            "<HHHHi", data, base + rel_)
        print(f"  @{rel_:#06x} {name:12s} type={typ:#06x} f3={f3} "
              f"f4={f4} default={default} ({default & 0xffffffff:#x})")
