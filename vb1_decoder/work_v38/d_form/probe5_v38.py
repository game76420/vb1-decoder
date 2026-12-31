#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D probe5: 單一樣本靜態解碼明細（串流/props/幾何）。不執行樣本。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_gui as gui
RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}
CASES = [
    ("SimpleLauncher", "work_v13/blind/samples/SL20_ZIP/extracted/SL.EXE", 2,
     {"Text2"}),
    ("QDialer", "work_v15/blind/samples/QDLR207_ZIP/extracted/QDIALER.EXE", 3,
     {"VSInForm1", "CSForm1", "Awk1", "vsPrinter1", "vsPrinter[99]"}),
    ("LabStats", "work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTATS.EXE", 1,
     {"MhSpread1", "MhChart1", "Text3"}),
    ("Typefacial", "work_v16/blind_vb2/samples/TYPEFAC2_ZIP/extracted/TYPEFACE.EXE", 2,
     {"Style", "Category"}),
    ("LottoWin", "work_v16/blind_vb1/samples/win3_lotowin/extracted/LOTTO.EXE", 1,
     {"CurTime1"}),
]
for name, rel, ver, want in CASES:
    exe = os.path.join(ROOT, rel)
    if not os.path.exists(exe):
        print(name, "MISSING", rel); continue
    rep = gui.decode_file(exe, os.path.join(ROOT, RT[ver]))
    forms = gui.form_preview_data(rep, exe)
    print("\n===", name, "forms", len(forms))
    for f in forms:
        for c in f["controls"]:
            if c.get("name") in want:
                print(f.get("name"), "fgeom", f.get("geometry"),
                      c.get("class_name"), c.get("name"),
                      "geom", c.get("geometry"),
                      "abs", c.get("geometry_abs"),
                      "parent", c.get("parent_name"),
                      c.get("parent_pos"))
                print(" keys", sorted(c.keys()))
                app = c.get("appearance") or {}
                print(" parse", app.get("parse_ok"),
                      app.get("parse_error"), "props", app.get("props"))
                for k in ("stream", "raw", "stream_hex", "record_hex"):
                    if c.get(k):
                        v = c[k]
                        print(" ", k, v.hex() if isinstance(v, bytes)
                              else str(v)[:400])
