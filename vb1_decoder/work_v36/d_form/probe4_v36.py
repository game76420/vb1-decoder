#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v36D probe4: System 字串前後 hex + NE segment 定位 (LOGFONT 模板?)。"""
import os, struct, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "pkg_before"))
import vb1_decoder as D
for rel, offs in (("work_v3/orig/vbrun100.dll", [0x40e48, 0x40fac]),
                  ("work_v6/runtime/VBRUN200.DLL", [0x45678, 0x45698]),
                  ("work_v6/runtime/VBRUN300.DLL", [0x47ce2, 0x46f34])):
    data = open(os.path.join(ROOT, rel), "rb").read()
    ne = D.NEFile(data)
    print("==", rel, "segments", len(ne.segments))
    for o in offs:
        seg = [s for s in ne.segments
               if s["file_off"] <= o < s["file_off"] + s["length"]]
        print(f" off {o:#x} seg {seg}")
        for start in range(o - 64, o + 96, 16):
            chunk = data[start:start + 16]
            print(f"  {start:#08x} {chunk.hex(' '):48s} "
                  f"{''.join(chr(b) if 32 <= b < 127 else '.' for b in chunk)}")
        # LOGFONT 假設: face at o, lfHeight at o-18
        h, w, esc, ori, wt = struct.unpack_from("<hhhhh", data, o - 18)
        print(f"  LOGFONT? height={h} width={w} esc={esc} ori={ori} "
              f"weight={wt} bytes18={data[o-18:o].hex(' ')}")
