#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v36D 普查1: 用 v35 rows_after 盤點各維度推定/未解組成。只讀快取。"""
import collections, pickle, sys
rows = pickle.load(open(sys.argv[1] if len(sys.argv) > 1 else
                        "../../work_v35/d_form/rows_after.pkl", "rb"))
print("samples", len(rows), "errors", sum(1 for r in rows if r.get("error")))
# 控制項欄位總覽
keys = collections.Counter()
cls = collections.Counter()
for r in rows:
    for f in r["forms"]:
        for c in f["controls"]:
            keys.update(c.keys()); cls[c.get("class_name")] += 1
print("ctl keys", keys.most_common())
print("classes", cls.most_common(60))
# form keys
fk = collections.Counter()
for r in rows:
    for f in r["forms"]:
        fk.update(f.keys())
print("form keys", fk.most_common())
# 範例控制項
for r in rows:
    for f in r["forms"]:
        for c in f["controls"]:
            if c.get("class_name") == "CommandButton":
                print("CB ex", r["sample"], f["name"], {k: c.get(k) for k in
                      ("name","geometry","caption","appearance","zorder_evidence") if k in c})
                raise SystemExit
