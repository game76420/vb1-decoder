#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v37D probe5: THREED/CMDIALOG MODEL 靜態解析 + SSPanel 底色普查。"""
import collections, os, pickle, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
src = open(os.path.join(ROOT, "work_v19/research_vbx_model.py")).read()
head = src.split("\ndef main()")[0]
head = head.replace('sys.path.insert(0, ROOT)',
                    'sys.path.insert(0, os.path.join(ROOT, "work_v37/d_form/pkg_before"))')
g = {"__name__": "rvm",
     "__file__": os.path.join(ROOT, "work_v19/research_vbx_model.py")}
exec(compile(head, "research_vbx_model_head", "exec"), g)
for rel in ["work_v6/samples/vb3/noisy-video-poker/THREED.VBX",
            "work_v6/samples/vb3/game-of-the-amazons/CMDIALOG.VBX",
            "work_v13/blind/samples/BENV232_ZIP/extracted/CMDIALOG.VBX"]:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        print("MISSING", rel); continue
    models = g["find_models"](p)
    print(f"\n== {rel} models={len(models)}")
    for m in models:
        print(f"  {m['class']} defname={m['defname']} parent={m['parent']} "
              f"nprops={len(m['props'])}")
        print("   ", list(enumerate(n for _, n in m["props"])))
        if m.get("propinfo"):
            print("    propinfo:", m["propinfo"])

rows = pickle.load(open(os.path.join(
    ROOT, "work_v36/d_form/rows_after.pkl"), "rb"))
for want in ("VBX:SSPanel", "VBX:SSCommand", "VBX:SSFrame",
             "VBX:SSRibbon", "VBX:Label3D"):
    cc = collections.Counter()
    for r in rows:
        for f in r["forms"]:
            for c in f["controls"]:
                if c.get("class_name") != want or not c.get("geometry"):
                    continue
                app = c.get("appearance") or {}
                conf = app.get("confidence") or {}
                cc[(app.get("back_color"), conf.get("back_color"),
                    app.get("back_color_default"),
                    bool(c.get("caption")))] += 1
    print("\n==", want, "back/backconf/backdef/caption_nonempty")
    for k, v in cc.most_common(15):
        print(v, k)
