#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v35D probe5: runtime 描述子預設 (ControlBox/Max/Min/Font/BackColor)。
靜態讀 VBRUN100/200/300, 不執行。描述子 12B 同 v25 probe。"""
import collections, os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_decoder as D

WANT = ["ControlBox", "MaxButton", "MinButton", "FontName", "FontSize",
        "FontBold", "BackColor", "ForeColor", "Icon", "WindowState",
        "BorderStyle", "Caption", "Visible", "Enabled"]
COMMON = {-4: "BackColor", -5: "ForeColor", -10: "Enabled",
          -11: "Visible", -13: "Caption", -14: "FontName",
          -20: "TabIndex"}
for ver, rel in [(1, "work_v3/orig/vbrun100.dll"),
                 (2, "work_v6/runtime/VBRUN200.DLL"),
                 (3, "work_v6/runtime/VBRUN300.DLL")]:
    data = open(os.path.join(ROOT, rel), "rb").read()
    ne = D.NEFile(data)
    o = data.find(b"BackColor\x00")
    seg = [s for s in ne.segments
           if s["file_off"] <= o < s["file_off"] + s["length"]][0]
    base, slen = seg["file_off"], seg["length"]

    def s_at(r):
        if r >= slen:
            return None
        e = data.find(b"\0", base + r)
        if e < 0 or e - base - r > 40:
            return None
        s = data[base + r:e]
        if len(s) >= 2 and all(32 <= c < 127 for c in s) and s[:1].isalpha():
            return s.decode()
        return None

    def desc_name(off):
        if off <= 0 or off + 12 > slen:
            return None
        return s_at(struct.unpack_from("<H", data, base + off)[0])

    def is_desc(r):
        return 0 <= r < slen - 12 and s_at(
            struct.unpack_from("<H", data, base + r)[0])
    print(f"\n== VB{ver}")
    for rel_ in range(0, slen - 12, 2):
        name = s_at(struct.unpack_from("<H", data, base + rel_)[0])
        if name not in WANT:
            continue
        if not (is_desc(rel_ - 12) or is_desc(rel_ + 12)):
            continue
        nameoff, typ, f3, f4, default = struct.unpack_from(
            "<HHHHi", data, base + rel_)
        refs = []
        for r in range(0, slen - 1, 2):
            if r == rel_:
                continue
            if struct.unpack_from("<H", data, base + r)[0] != rel_:
                continue
            neigh = []
            for k in range(-3, 4):
                rr = r + 2 * k
                if not (0 <= rr < slen - 1):
                    neigh.append("?")
                    continue
                v = struct.unpack_from("<h", data, base + rr)[0]
                if k == 0:
                    neigh.append(f"[{name}]")
                elif v > 0:
                    neigh.append(desc_name(v) or f"+{v:#x}")
                elif v < 0:
                    neigh.append(COMMON.get(v, str(v)))
                else:
                    neigh.append("0")
            refs.append(" ".join(neigh))
        print(f" {name:12s} @{rel_:#06x} type={typ:#06x} f3={f3} f4={f4} "
              f"default={default} ({default & 0xffffffff:#010x}) refs={len(refs)}")
        for n in refs[:8]:
            print(f"    {n}")
