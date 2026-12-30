#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v30 D probe5: coord inferred anchored 細節 + button stored back。"""
import collections, pickle, sys
rows = pickle.load(open(sys.argv[1], "rb"))
btn = collections.Counter()
for r in rows:
    if r.get("error"): continue
    for f in r["forms"]:
        for c in f["controls"]:
            cls = c.get("class_name") or ""; app = c.get("appearance") or {}
            if cls == "CommandButton" and c.get("geometry"):
                btn[(app.get("back_color"), app.get("back_color_default"),
                     (app.get("confidence") or {}).get("back_color"))] += 1
            ge = c.get("geometry_evidence") or {}
            if ge.get("confidence") == "推定" and c.get("geometry"):
                a = ge.get("anchored") or {}
                print(r["sample"], cls, c.get("name"), c["geometry"],
                      "| basis:", ge.get("basis"),
                      "| anchored pid", a.get("pid"), "vals", a.get("vals"),
                      "parse_ok", a.get("parse_ok"), "uniq", a.get("unique_pid_table"),
                      "occ", a.get("occurrences"), "ext", a.get("extension_class"),
                      "err", a.get("parse_error"), "fail_after", a.get("fail_after_geometry"))
print("button back", btn.most_common(15))
