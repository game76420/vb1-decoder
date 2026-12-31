#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v36D probe7: 已存字型分布 + 缺存 vs 表單字型 + 同色字型細查。讀 v35 rows。"""
import collections, pickle
rows = pickle.load(open("../../work_v35/d_form/rows_after.pkl", "rb"))
stored = collections.Counter(); stored_cls = collections.Counter()
missing_ver = collections.Counter(); stored_ver = collections.Counter()
same_color = []
for r in rows:
    for f in r["forms"]:
        for c in f["controls"]:
            if "空名槽" in (c.get("missing") or ""):
                continue
            app = c.get("appearance") or {}
            font = app.get("font")
            if font:
                stored[(font.get("name"), font.get("size"),
                        font.get("style_bits"))] += 1
                stored_ver[r["ver"]] += 1
            elif app.get("font_default"):
                missing_ver[(r["ver"], c.get("class_name"))] += 1
            conf = app.get("confidence") or {}
            fore = app.get("fore_color") or app.get("fore_color_default")
            back = app.get("back_color") or app.get("back_color_default")
            if fore and fore == back and not font and c.get("geometry") \
                    and (c.get("font_evidence") or {}).get(
                        "confidence") != "證實":
                same_color.append((r["sample"], r["ver"], f["name"],
                                   c.get("class_name"), c.get("name"),
                                   c.get("caption"), c.get("text"),
                                   fore, conf.get("fore_color"),
                                   conf.get("back_color"),
                                   app.get("back_style"),
                                   app.get("back_style_default"),
                                   conf.get("back_style"),
                                   (f.get("appearance") or {}).get(
                                       "back_color"),
                                   (f.get("appearance") or {}).get(
                                       "back_color_default")))
print("stored top", stored.most_common(25))
print("stored_ver", stored_ver)
print("missing_ver cls top", missing_ver.most_common(10))
print("same_color", len(same_color))
for s in same_color:
    print(" ", s)
