#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v36D probe3: VBRUN 字型字串/LOGFONT 模板靜態搜尋。不執行。"""
import os, re, struct
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
for rel in ("work_v3/orig/vbrun100.dll", "work_v6/runtime/VBRUN200.DLL",
            "work_v6/runtime/VBRUN300.DLL"):
    data = open(os.path.join(ROOT, rel), "rb").read()
    print("==", rel, len(data))
    for pat in (b"MS Sans Serif", b"Helv", b"System", b"MS Serif",
                b"Arial", b"FontName", b"FontSize", b"BUTTON",
                b"Button", b"Static", b"Edit", b"ListBox", b"ComboBox"):
        offs = [m.start() for m in re.finditer(re.escape(pat), data)]
        print(f"  {pat!r} {len(offs)} {[hex(o) for o in offs[:12]]}")
        for o in offs[:4]:
            s = data[max(0, o-16):o+48]
            print("    ", s)
