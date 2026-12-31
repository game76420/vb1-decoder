#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D probe6: 攔截控制項原始串流 hex（靜態，不執行樣本）。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_gui as gui
RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}
CASES = [
    ("SimpleLauncher", "work_v13/blind/samples/SL20_ZIP/extracted/SL.EXE", 2,
     {"TextBox"}),
    ("QDialer", "work_v15/blind/samples/QDLR207_ZIP/extracted/QDIALER.EXE", 3,
     {"VBX:vsPrinter", "VBX:VideoSoftAwk", "VBX:vsInForm",
      "VBX:CSFORM"}),
    ("LabStats", "work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTATS.EXE", 1,
     {"VBX:MhSpread", "VBX:MHChart", "VBX:MhInput"}),
    ("Typefacial", "work_v16/blind_vb2/samples/TYPEFAC2_ZIP/extracted/TYPEFACE.EXE", 2,
     {"VBX:MhTool"}),
    ("LottoWin", "work_v16/blind_vb1/samples/win3_lotowin/extracted/LOTTO.EXE", 1,
     {"VBX:CurTimeCtl", "VBX:CommonDialog"}),
    ("MultiLabel", "work_v16/blind_vb3/samples/MLTLBL_ZIP/extracted/MLTLBL.EXE", 3,
     {"Menu", "VBX:CSPict"}),
]
orig = gui._fp_parse_control_stream
CAP = []
def wrap(stream, form_geom=None):
    out = orig(stream, form_geom)
    CAP.append((out.get("class_name"), bytes(stream)))
    return out
gui._fp_parse_control_stream = wrap
for name, rel, ver, want in CASES:
    exe = os.path.join(ROOT, rel)
    if not os.path.exists(exe):
        print(name, "MISSING", rel); continue
    CAP.clear()
    rep = gui.decode_file(exe, os.path.join(ROOT, RT[ver]))
    forms = gui.form_preview_data(rep, exe)
    print("\n===", name, "forms", len(forms), "streams", len(CAP))
    seen = {}
    for cls, stream in CAP:
        if cls in want:
            seen.setdefault(cls, []).append(stream)
    for cls, streams in seen.items():
        for i, s in enumerate(streams[:8]):
            print(cls, i, "len", len(s), s[:220].hex())
            if len(s) > 220:
                print("   tail", s[-80:].hex())
