#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D probe14: 目標 VBX MODEL 緊湊表（decoder 靜態解析）。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_decoder as dec
FILES = {
    "VideoSoftAwk": "work_v15/blind/samples/QDLR207_ZIP/extracted/GS.VBX",
    "CSFORM": "work_v15/blind/samples/QDLR207_ZIP/extracted/CSFORM.VBX",
    "CGroupBox": "work_v16/blind_vb1/samples/WNRG11_ZIP/extracted/VBGP.VBX",
    "MhSpread": "work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTAT1.VBX",
    "MHChart": "work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTAT3.VBX",
    "MhTool": "work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTAT1.VBX",
}
for want, rel in FILES.items():
    data = open(os.path.join(ROOT, rel), "rb").read()
    res = dec.analyze_vbx_bytes(data, os.path.basename(rel))
    for m in res["models"]:
        if m.get("control_name") != want:
            continue
        print("\n--", want, "parent", m.get("parent"),
              "nprops", len(m["props"]))
        for p in m["props"]:
            if "std_id" in p:
                print(p["index"], "std", p["std_id"], p.get("name"))
            else:
                print(p["index"], p.get("name"), "type", p.get("type_code"),
                      p.get("type"), "flags", hex(p.get("flags") or 0),
                      "default", p.get("default"))
        break
