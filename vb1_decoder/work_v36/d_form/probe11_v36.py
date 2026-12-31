#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v36D probe11: MHIV200 MODEL + color/border approx 明細 + menu4 明細。"""
import collections, os, pickle, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, "pkg_before")
src = open(os.path.join(ROOT, "work_v19/research_vbx_model.py")).read()
head = src.split("\ndef main()")[0].replace(
    'sys.path.insert(0, ROOT)',
    'sys.path.insert(0, os.path.join(ROOT, "work_v36/d_form/pkg_before"))')
g = {"__name__": "rvm",
     "__file__": os.path.join(ROOT, "work_v19/research_vbx_model.py")}
exec(compile(head, "rvm_head", "exec"), g)
for rel in ("work_v6/samples/vb2/icicle-solitaire/MHIV200.VBX",):
    for m in g["find_models"](os.path.join(ROOT, rel)):
        print(rel, m["class"], m["defname"], [n for _, n in m["props"]])

rows = pickle.load(open("rows_before.pkl", "rb"))
for r in rows:
    for f in r["forms"]:
        fapp = f.get("appearance") or {}
        if f.get("geometry") and fapp.get("back_color") is None \
                and fapp.get("back_color_default") is None:
            print("form approx", r["sample"], f["name"],
                  fapp.get("parse_ok"), fapp.get("parse_error"),
                  sorted((fapp.get("props") or {}).keys()))
        for c in f["controls"]:
            cls = c.get("class_name") or ""
            app = c.get("appearance") or {}
            if cls == "Menu" and (c.get("menu_evidence") or {}).get(
                    "confidence") not in ("證實", "預設證實"):
                print("menu inf", r["sample"], f["name"], c.get("name"),
                      "cap=", c.get("caption"), c.get("caption_source"),
                      c.get("caption_confidence"), "level",
                      c.get("menu_level"), "menu=", c.get("menu"),
                      "props", app.get("props"), app.get("parse_ok"),
                      app.get("parse_error"))
            if not c.get("geometry") or cls in ("Menu", "Timer",
                                                "VBX:CommonDialog"):
                continue
            cev = c.get("color_evidence") or {}
            # approx palette 類: 無 stored/default 顏色且非證實子帶
            conf = app.get("confidence") or {}
            has_col = any(app.get(k) is not None or
                          app.get(k + "_default") is not None
                          for k in ("back_color", "fore_color",
                                    "border_color", "fill_color"))
            if not has_col and cev.get("confidence") != "證實":
                print("color approx", r["sample"], f["name"], cls,
                      c.get("name"), app.get("parse_ok"),
                      app.get("parse_error"),
                      sorted((app.get("props") or {}).keys()),
                      app.get("color_classification"))
            bev = c.get("border_evidence") or {}
            if cls not in ("CheckBox", "OptionButton", "VBX:SSCheck",
                           "VBX:SSOption") \
                    and bev.get("confidence") != "證實" \
                    and conf.get("border_style") not in ("證實", "預設證實"):
                # 只列 measure 會計 inferred 者近似: 無 bevel 證實
                print("border inf?", r["sample"], f["name"], cls,
                      c.get("name"), app.get("parse_ok"),
                      app.get("parse_error"),
                      sorted((app.get("props") or {}).keys()))
