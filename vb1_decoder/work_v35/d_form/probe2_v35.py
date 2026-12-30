#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v35D probe2: 座標異常/顏色邊框 approx 明細 (靜態快取)。"""
import collections, pickle, sys
rows = pickle.load(open(sys.argv[1], "rb"))
for r in rows:
    if r.get("error"): continue
    for f in r["forms"]:
        for ctl in f.get("controls") or []:
            cls = ctl.get("class_name") or ""
            gev = ctl.get("geometry_evidence") or {}
            app = ctl.get("appearance") or {}
            if gev.get("confidence") in ("推定", "未解") and cls not in ("Menu",):
                print("COORD", r["sample"], f.get("name"), cls, ctl.get("name"),
                      "geom", ctl.get("geometry"), "abs", ctl.get("geometry_abs"),
                      "linepts", ctl.get("line_points"),
                      "src", ctl.get("geometry_source"),
                      "anch", gev.get("anchored"), "basis", gev.get("basis"),
                      "parse_ok", app.get("parse_ok"), "props", app.get("props"),
                      "missing", ctl.get("missing"), "vis", app.get("visible"),
                      (app.get("confidence") or {}).get("visible"))
            if cls in ("VBX:MMControl", "VBX:GRAPH", "VBX:PictureClip") and ctl.get("geometry"):
                print("CLS", r["sample"], cls, ctl.get("name"),
                      "parse_ok", app.get("parse_ok"),
                      "colorcls", app.get("color_classification"),
                      "props_keys", sorted((app.get("props") or {}).keys()),
                      "vis", app.get("visible"),
                      (app.get("confidence") or {}).get("visible"),
                      "pm", ctl.get("picture_mode"),
                      "cev", ctl.get("color_evidence"))
