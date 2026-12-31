#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v36D probe5: LOGFONT 模板 offset 的程式碼引用搜尋。靜態。"""
import os, struct, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "pkg_before"))
import vb1_decoder as D
CASES = [("work_v3/orig/vbrun100.dll", 0x40e48),
         ("work_v6/runtime/VBRUN200.DLL", 0x45678),
         ("work_v6/runtime/VBRUN300.DLL", 0x47ce2)]
for rel, face in CASES:
    data = open(os.path.join(ROOT, rel), "rb").read()
    ne = D.NEFile(data)
    seg = [s for s in ne.segments
           if s["file_off"] <= face < s["file_off"] + s["length"]][0]
    tmpl = face - 18 - seg["file_off"]
    print(f"== {rel} data seg{seg['index']} face_off={face-seg['file_off']:#x} "
          f"tmpl_off={tmpl:#x}")
    pat = struct.pack("<H", tmpl)
    hits = []
    for s in ne.segments:
        if not s["is_code"]:
            continue
        blob = data[s["file_off"]:s["file_off"] + s["length"]]
        i = 0
        while True:
            i = blob.find(pat, i)
            if i < 0:
                break
            hits.append((s["index"], i, blob[max(0, i-8):i+10].hex(" ")))
            i += 1
    print(f"  raw u16 hits in code: {len(hits)}")
    for h in hits[:40]:
        print("   seg%d +%#x %s" % h)
    # 也找 face offset 本身與 tmpl+8 (weight) 等
    for delta in (18, 8, 0x12):
        pat2 = struct.pack("<H", tmpl + delta)
        n = 0
        for s in ne.segments:
            if s["is_code"]:
                n += data[s["file_off"]:s["file_off"]+s["length"]].count(pat2)
        print(f"  tmpl+{delta:#x} raw hits {n}")
