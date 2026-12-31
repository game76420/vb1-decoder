#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D probe16: 攔截 MHChart/VBMsg/MhTool 完整串流 hex 到檔案。"""
import os, pickle, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_gui as gui
RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}
rows = pickle.load(open(os.path.join(HERE, "rows_before.pkl"), "rb"))
plan = {r["sample"]: (os.path.join(ROOT, r["rel"]), r["ver"])
        for r in rows}
orig = gui._fp_parse_control_stream
CAP = []
def wrap(stream, form_geom=None):
    out = orig(stream, form_geom)
    CAP.append((out.get("class_name"), bytes(stream)))
    return out
gui._fp_parse_control_stream = wrap
out = open(os.path.join(HERE, "streams_v38.txt"), "w")
for name, want in [("LabStats", {"VBX:MHChart"}),
                   ("PrintSwitch", {"VBX:VBMsg"}),
                   ("Typefacial", {"VBX:MhTool"})]:
    CAP.clear()
    exe, ver = plan[name]
    rep = gui.decode_file(exe, os.path.join(ROOT, RT[ver]))
    gui.form_preview_data(rep, exe)
    seen = {}
    for cls, s in CAP:
        if cls in want:
            seen.setdefault(cls, []).append(s)
    for cls, ss in seen.items():
        for i, s in enumerate(ss):
            out.write(f"{name} {cls} {i} {len(s)} {s.hex()}\n")
            print(name, cls, i, len(s))
out.close()
