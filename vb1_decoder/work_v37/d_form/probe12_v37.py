#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v37D probe12: 長尾 VBX MODEL 靜態解析。"""
import glob, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
src = open(os.path.join(ROOT, "work_v19/research_vbx_model.py")).read()
head = src.split("\ndef main()")[0]
head = head.replace('sys.path.insert(0, ROOT)',
                    'sys.path.insert(0, os.path.join(ROOT, "work_v37/d_form/pkg_before"))')
g = {"__name__": "rvm",
     "__file__": os.path.join(ROOT, "work_v19/research_vbx_model.py")}
exec(compile(head, "rvm_head", "exec"), g)
for name in ["work_v16/blind_vb2/samples/WINWAL_ZIP/extracted/MHIN200.VBX",
             "work_v16/blind_vb2/samples/VES10_ZIP/extracted/MHGCAL.VBX",
             "work_v16/blind_vb3/samples/PSW30_ZIP/extracted/VBMSG.VBX",
             "work_v16/blind_vb2/samples/WYNSAG11_ZIP/extracted/MHGCMD.VBX"]:
    hits = [os.path.join(ROOT, name)] if os.path.exists(os.path.join(ROOT, name)) else []
    if not hits:
        print("MISSING", name); continue
    p = hits[0]
    print("\n==", os.path.relpath(p, ROOT))
    try:
        models = g["find_models"](p)
    except Exception as e:
        print("ERR", e); continue
    for m in models:
        print(f"  {m['class']} defname={m['defname']} parent={m['parent']} "
              f"nprops={len(m['props'])}")
        print("   ", list(enumerate(n for _, n in m["props"])))
