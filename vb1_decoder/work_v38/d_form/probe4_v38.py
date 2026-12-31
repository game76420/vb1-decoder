#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D probe4: 基線 vs v37 rows 差異定位 + 單一樣本控制項明細。"""
import pickle, sys
def find(rows, sample, name):
    for r in rows:
        if r["sample"] != sample:
            continue
        for f in r["forms"]:
            for c in f["controls"]:
                if c.get("name") == name:
                    print(sample, f.get("name"), c.get("class_name"),
                          c.get("geometry"), c.get("caption"),
                          c.get("text"))
                    app = c.get("appearance") or {}
                    print(" parse", app.get("parse_ok"),
                          app.get("parse_error"))
                    print(" props", app.get("props"))
                    print(" conf", app.get("confidence"))
                    for k in ("geometry_evidence", "color_evidence",
                              "font_evidence", "border_evidence",
                              "zorder_evidence"):
                        print(" ", k, c.get(k))
for path in ("rows_before.pkl",
             "../../work_v37/d_form/rows_after.pkl"):
    print("===", path)
    rows = pickle.load(open(path, "rb"))
    find(rows, "SimpleLauncher", "Text2")
    del rows
