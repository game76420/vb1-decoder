#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D probe18: Form appearance 串流攔截。"""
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
orig = gui._fp_appearance
CAP = []
def wrap(stream, class_name):
    out = orig(stream, class_name)
    if class_name == "Form" and not out.get("parse_ok"):
        CAP.append((bytes(stream), out.get("parse_error"),
                    out.get("props")))
    return out
gui._fp_appearance = wrap
for name in ("MeasurePleasure", "InvestorsToolkit", "LottoWin",
             "TimeKeeper", "NetChess", "MapDraw", "WingDir",
             "TurboThought"):
    CAP.clear()
    exe, ver = plan[name]
    rep = gui.decode_file(exe, os.path.join(ROOT, RT[ver]))
    gui.form_preview_data(rep, exe)
    print("\n===", name, "form parse_fail", len(CAP))
    for s, err, props in CAP[:6]:
        print("len", len(s), err, props)
        print(" ", s[:200].hex(' '))
