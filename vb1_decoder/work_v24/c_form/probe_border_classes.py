#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""BorderStyle 描述子 -> 類別對映探針（靜態，不執行 runtime）。
類別屬性陣列：u16 陣列，正值=描述子偏移、負值=共通代碼、0 結尾；
index=串流 prop id（work_v15/fontstate/report.md §1.1）。
對每個 BorderStyle 描述子找陣列引用，印前後鄰居屬性名指紋，
與 _EXP_PROP_NAMES 序號表比對定類別。"""
import os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_decoder as D

for ver, rel in [(2, "work_v6/runtime/VBRUN200.DLL"),
                 (3, "work_v6/runtime/VBRUN300.DLL"),
                 (1, "work_v3/orig/vbrun100.dll")]:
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
    def desc_name(off):
        if off <= 0 or off + 12 > seg["length"]:
            return None
        return s_at(struct.unpack_from("<H", data, base + off)[0])
    # 共通表：負代碼 -> 名稱（已知 -10 Enabled -11 Visible -13 Caption
    # -14 FontName ... 只標已知）
    COMMON = {-10: "Enabled", -11: "Visible", -13: "Caption",
              -14: "FontName", -20: "TabIndex", -29: "BorderStyle?"}
    print(f"\n== VB{ver}")
    # 找 BorderStyle 描述子
    descs = []
    for rel_ in range(0, seg["length"] - 12, 2):
        if s_at(struct.unpack_from("<H", data, base + rel_)[0]) \
                == "BorderStyle":
            def is_desc(r):
                return 0 <= r < seg["length"] - 12 and \
                    s_at(struct.unpack_from("<H", data, base + r)[0])
            if is_desc(rel_ - 12) or is_desc(rel_ + 12):
                default = struct.unpack_from("<i", data, base + rel_ + 8)[0]
                descs.append((rel_, default))
    for off, default in descs:
        refs = []
        for r in range(0, seg["length"] - 1, 2):
            if struct.unpack_from("<H", data, base + r)[0] != off:
                continue
            if r == off:
                continue
            # 鄰居指紋：前後 3 個陣列元素解析名
            neigh = []
            for k in range(-3, 4):
                rr = r + 2 * k
                if not (0 <= rr < seg["length"] - 1):
                    neigh.append("?")
                    continue
                v = struct.unpack_from("<h", data, base + rr)[0]
                if k == 0:
                    neigh.append("[BorderStyle]")
                elif v > 0:
                    neigh.append(desc_name(v) or f"+{v:#x}")
                elif v < 0:
                    neigh.append(COMMON.get(v, str(v)))
                else:
                    neigh.append("0")
            refs.append((r, neigh))
        print(f" desc @{off:#06x} default={default} refs={len(refs)}")
        for r, neigh in refs:
            print(f"   array@{r:#06x} {' '.join(neigh)}")
