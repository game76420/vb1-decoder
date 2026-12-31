#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v36D probe10: 長尾 VBX MODEL pprops 靜態解析 (不執行 VBX)。"""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "pkg_before"))
src = open(os.path.join(ROOT, "work_v19/research_vbx_model.py")).read()
head = src.split("\ndef main()")[0]
head = head.replace('sys.path.insert(0, ROOT)',
                    'sys.path.insert(0, os.path.join(ROOT, "work_v36/d_form/pkg_before"))')
g = {"__name__": "rvm", "__file__": os.path.join(ROOT, "work_v19/research_vbx_model.py")}
exec(compile(head, "research_vbx_model_head", "exec"), g)
TARGETS = [
    "work_v15/blind/samples/QDLR207_ZIP/extracted/CSFORM.VBX",
    "work_v15/blind/samples/QDLR207_ZIP/extracted/GSV.VBX",
    "work_v15/blind/samples/QDLR207_ZIP/extracted/GS.VBX",
    "work_v16/blind_vb3/samples/MLTLBL_ZIP/extracted/CSPICT.VBX",
    "work_v16/blind_vb3/samples/MLTLBL_ZIP/extracted/CSPICTUR.VBX",
    "work_v16/blind_vb3/samples/FMONS342_ZIP/extracted/MSGBLAST.VBX",
    "work_v16/blind_vb3/samples/PSW30_ZIP/extracted/VBMSG.VBX",
    "work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTAT1.VBX",
    "work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTAT2.VBX",
    "work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTAT3.VBX",
    "work_v13/blind/samples/WIZFMT30_ZIP/extracted/MUSCLE.VBX",
]
for rel in TARGETS:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        print("MISSING", rel); continue
    models = g["find_models"](p)
    print(f"\n== {rel} models={len(models)}")
    for m in models:
        print(f"  {m['class']} defname={m['defname']} parent={m['parent']} "
              f"nprops={len(m['props'])}")
        print("   ", [n for _, n in m["props"]])
