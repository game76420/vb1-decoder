#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D probe8: form 顏色/parse 明細。"""
import pickle
rows = pickle.load(open("rows_before.pkl", "rb"))
for r in rows:
    for f in r["forms"]:
        a = f.get("appearance") or {}
        if not f.get("geometry"):
            continue
        if a.get("back_color") is not None and \
                (a.get("confidence") or {}).get("back_color") != "證實":
            print("FORM-STORED-INF", r["sample"], f.get("name"),
                  a.get("back_color"), a.get("parse_ok"),
                  a.get("parse_error"), sorted((a.get("props") or {}).keys()))
        if a.get("back_color") is None and a.get("back_color_default") is None:
            print("FORM-NONE", r["sample"], f.get("name"),
                  a.get("parse_ok"), a.get("parse_error"),
                  sorted((a.get("props") or {}).keys()),
                  (a.get("props") or {}))
