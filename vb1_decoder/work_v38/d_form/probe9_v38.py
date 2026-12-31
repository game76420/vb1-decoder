#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D probe9: Form/TextBox/VBMsg 原始串流。"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_gui as gui
RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}
# 樣本路徑由 rows_before 取得
import pickle
rows = pickle.load(open(os.path.join(HERE, "rows_before.pkl"), "rb"))
plan = {r["sample"]: {"exe": os.path.join(ROOT, r["rel"]),
                      "ver": r["ver"]} for r in rows}
orig = gui._fp_parse_control_stream
CAP = []
def wrap(stream, form_geom=None):
    out = orig(stream, form_geom)
    CAP.append((out.get("class_name"), bytes(stream),
                out.get("parse_ok"), out.get("parse_error"),
                out.get("props")))
    return out
gui._fp_parse_control_stream = wrap
for name, want in [("MeasurePleasure", {"Form"}),
                   ("InvestorsToolkit", {"Form"}),
                   ("LottoWin", {"Form"}),
                   ("SimpleLauncher", {"TextBox"}),
                   ("PrintSwitch", {"VBX:VBMsg", "VBX:Init"}),
                   ("MultiLabel", {"Menu"}),
                   ("VirtualElectronicScorebook", {"VBX:VBAScroll",
                                                  "VBX:Mh3dCalendar"}),
                   ("Register", {"VBX:CGroupBox"})]:
    p = plan.get(name)
    if not p:
        print(name, "NOT IN PLAN"); continue
    CAP.clear()
    rep = gui.decode_file(p["exe"], os.path.join(ROOT, RT[p["ver"]]))
    forms = gui.form_preview_data(rep, p["exe"])
    print("\n===", name, p["exe"], "ver", p["ver"])
    for cls, s, ok, err, props in CAP:
        if cls in want and (not ok or cls == "Menu"):
            print(cls, "len", len(s), "ok", ok, err, "props", props)
            print("  ", s[:260].hex())
            if len(s) > 260:
                print("   tail", s[-60:].hex())
