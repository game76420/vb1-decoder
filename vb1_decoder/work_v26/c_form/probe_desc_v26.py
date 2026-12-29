#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v26 C 探針：runtime 描述子段靜態 dump（不執行）。
找含 FontName/Caption 字串的段，列出指向該字串 offset 的
u16 參照位置與周邊 12/16-byte 條目原始值，判讀預設欄。"""
import os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_decoder as D  # noqa: E402

NAMES = ["Caption", "FontName", "FontBold", "FontItalic", "FontSize",
         "FontUnderline", "FontStrikethru", "BackColor", "BorderStyle",
         "ZOrder", "Helv", "MS Sans Serif", "System", "Menu"]
for label, rel in (("VB1", "work_v3/orig/vbrun100.dll"),
                   ("VB2", "work_v6/runtime/VBRUN200.DLL"),
                   ("VB3", "work_v6/runtime/VBRUN300.DLL")):
    path = os.path.join(ROOT, rel)
    ne = D.NEFile(open(path, "rb").read())
    print(f"== {label} {rel} segments={len(ne.segments)}")
    for seg in ne.segments:
        data = ne.segment_bytes(seg)
        hits = {}
        for nm in NAMES:
            needle = nm.encode() + b"\x00"
            idx, start = [], 0
            while True:
                i = data.find(needle, start)
                if i < 0:
                    break
                # 字串起點須為邊界（前一 byte 為 0 或非字母）
                if i == 0 or not (65 <= data[i - 1] <= 122):
                    idx.append(i)
                start = i + 1
            if idx:
                hits[nm] = idx
        if "FontName" not in hits:
            continue
        print(f" seg{seg['index']} len={len(data)} flags={seg.get('flags')}")
        for nm, idxs in hits.items():
            print(f"  {nm}: {[hex(i) for i in idxs]}")
        # u16 參照：值 == 字串 offset 的位置（描述子 name 欄候選）
        for nm in ("Caption", "FontName", "FontSize", "FontBold",
                   "BackColor", "BorderStyle"):
            for off in hits.get(nm, []):
                refs = []
                needle = struct.pack("<H", off)
                start = 0
                while True:
                    i = data.find(needle, start)
                    if i < 0:
                        break
                    refs.append(i)
                    start = i + 1
                for r in refs[:8]:
                    lo = max(0, r - 4)
                    chunk = data[lo:r + 20]
                    print(f"  ref {nm}@{off:#x} at {r:#x}: "
                          + " ".join(f"{b:02x}" for b in chunk)
                          + f"  u16s={[hex(x) for x in struct.unpack('<'+'H'*(len(chunk)//2), chunk[:len(chunk)//2*2])]}")
