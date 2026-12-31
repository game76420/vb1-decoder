#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D probe13: decoder VBX MODEL 解析 CMDIALOG/GS/QPRO200/SPREAD。"""
import glob, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_decoder as dec
files = [
    "work_v16/blind_vb1/samples/win3_lotowin/extracted/CMDIALOG.VBX",
    "work_v16/blind_vb3/samples/MLTLBL_ZIP/extracted/CMDIALOG.VBX",
    "work_v15/blind/samples/QDLR207_ZIP/extracted/GS.VBX",
    "work_v15/blind/samples/QDLR207_ZIP/extracted/QPRO200.DLL",
    "work_v15/blind/samples/QDLR207_ZIP/extracted/CSFORM.VBX",
    "work_v16/blind_vb1/samples/WNRG11_ZIP/extracted/VBGP.VBX",
    "work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTAT1.VBX",
    "work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTAT2.VBX",
    "work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTAT3.VBX",
]
for rel in files:
    path = os.path.join(ROOT, rel)
    if not os.path.exists(path):
        print(rel, "MISSING"); continue
    data = open(path, "rb").read()
    res = dec.analyze_vbx_bytes(data, os.path.basename(path))
    print("\n==", rel, len(data), "models", len(res["models"]),
          res.get("evidence"))
    for m in res["models"]:
        print("--", m.get("control_name"), m.get("class_name"),
              "parent", m.get("parent"), "nprops", len(m["props"]))
        for p in m["props"]:
            print("   ", p)
