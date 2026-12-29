#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v25 C: runtime 描述子預設探針（靜態，不執行 runtime/VBX/樣本）。
描述子 12B [name_off u16][type u16][f3 u16][f4 u16][default i32]。
列關注屬性全部描述子變體 + 類別陣列引用鄰居指紋。"""
import os, struct, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_decoder as D

WANT = ["Caption", "FontName", "FontSize", "FontBold", "Alignment",
        "BackStyle", "WordWrap", "AutoSize", "MultiLine", "Stretch",
        "Checked", "Shortcut", "Visible", "Enabled", "BackColor",
        "ForeColor", "BorderStyle", "Value", "Default", "Cancel",
        "TabIndex", "Text", "WindowList", "FillStyle", "Shape",
        "BorderWidth", "DrawStyle", "ScrollBars", "PasswordChar",
        "MaxLength", "Style", "Sorted", "Columns", "MultiSelect"]
COMMON = {-4: "BackColor", -5: "ForeColor", -10: "Enabled",
          -11: "Visible", -13: "Caption", -14: "FontName",
          -20: "TabIndex", -29: "BorderStyle?"}

for ver, rel in [(1, "work_v3/orig/vbrun100.dll"),
                 (2, "work_v6/runtime/VBRUN200.DLL"),
                 (3, "work_v6/runtime/VBRUN300.DLL")]:
    data = open(os.path.join(ROOT, rel), "rb").read()
    ne = D.NEFile(data)
    o = data.find(b"BackColor\x00")
    seg = [s for s in ne.segments
           if s["file_off"] <= o < s["file_off"] + s["length"]][0]
    base, slen = seg["file_off"], seg["length"]
    def s_at(rel_):
        if rel_ >= slen: return None
        e = data.find(b"\0", base + rel_)
        if e < 0 or e - base - rel_ > 40: return None
        s = data[base + rel_:e]
        if len(s) >= 2 and all(32 <= c < 127 for c in s) and s[:1].isalpha():
            return s.decode()
        return None
    def desc_name(off):
        if off <= 0 or off + 12 > slen: return None
        return s_at(struct.unpack_from("<H", data, base + off)[0])
    def is_desc(r):
        return 0 <= r < slen - 12 and s_at(struct.unpack_from("<H", data, base + r)[0])
    print(f"\n== VB{ver} seg{seg['index']} len={slen}")
    # 全部描述子普查（名稱計數）
    allnames = collections.Counter()
    descs = []
    for rel_ in range(0, slen - 12, 2):
        name = s_at(struct.unpack_from("<H", data, base + rel_)[0])
        if not name: continue
        if not (is_desc(rel_ - 12) or is_desc(rel_ + 12)): continue
        allnames[name] += 1
        if name in WANT:
            nameoff, typ, f3, f4, default = struct.unpack_from("<HHHHi", data, base + rel_)
            descs.append((name, rel_, typ, f3, f4, default))
    print("descriptor name census total", sum(allnames.values()),
          "unique", len(allnames))
    for name, off, typ, f3, f4, default in descs:
        refs = []
        for r in range(0, slen - 1, 2):
            if r == off: continue
            if struct.unpack_from("<H", data, base + r)[0] != off: continue
            neigh = []
            for k in range(-2, 3):
                rr = r + 2 * k
                if not (0 <= rr < slen - 1):
                    neigh.append("?"); continue
                v = struct.unpack_from("<h", data, base + rr)[0]
                if k == 0: neigh.append(f"[{name}]")
                elif v > 0: neigh.append(desc_name(v) or f"+{v:#x}")
                elif v < 0: neigh.append(COMMON.get(v, str(v)))
                else: neigh.append("0")
            refs.append((r, " ".join(neigh)))
        print(f" {name:12s} @{off:#06x} type={typ:#06x} f3={f3} f4={f4} "
              f"default={default} ({default & 0xffffffff:#010x}) refs={len(refs)}")
        for r, n in refs[:6]:
            print(f"    array@{r:#06x} {n}")
    # 字串常數：預設字型名候選在資料段出現位置
    for pat in [b"MS Sans Serif\x00", b"Helv\x00", b"System\x00",
                b"MS Serif\x00", b"Arial\x00"]:
        idx = []
        start = 0
        while True:
            i = data.find(pat, base + start, base + slen)
            if i < 0: break
            idx.append(i - base); start = i - base + 1
        if idx:
            print(f" string {pat!r} in seg at {[hex(x) for x in idx]}")
