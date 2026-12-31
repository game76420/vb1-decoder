#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D probe7: 不可見/圖示類幾何尺寸分布 + 同色透明 Label 背景 +
邊框/顏色推定明細 + z 重疊對象類別。只讀 rows_before。"""
import collections, pickle
rows = pickle.load(open("rows_before.pkl", "rb"))
size = collections.Counter(); ex = {}
border12 = []; color_inf = collections.Counter(); color_ex = {}
for r in rows:
    for f in r["forms"]:
        for c in f["controls"]:
            cls = c.get("class_name"); g = c.get("geometry")
            app = c.get("appearance") or {}
            if cls in ("Timer", "VBX:PictureClip", "VBX:ctTIPS",
                       "VBX:CommonDialog", "VBX:MhInvisible",
                       "VBX:Init", "VBX:VBMailslots", "VBX:SSMenu",
                       "VBX:MsgBlaster", "VBX:VBMsg", "VBX:CSFORM",
                       "VBX:CSPict", "VBX:vsInForm", "VBX:VBAScroll",
                       "VBX:VideoSoftAwk") and g:
                size[(cls, g[2], g[3])] += 1
                ex.setdefault((cls, g[2], g[3]),
                              (r["sample"], f.get("name"), c.get("name"), g))
print("== icon-ish sizes")
for k, v in size.most_common(40):
    print(v, k, ex[k])
# border inferred 12 明細（measure 近似重算）
import measure_v38 as M
for r in rows:
    for f in r["forms"]:
        for c in f["controls"]:
            cls = c.get("class_name"); g = c.get("geometry")
            app = c.get("appearance") or {}; conf = app.get("confidence") or {}
            if not g or cls in M.BORDER_EXCLUDE or cls in ("Menu", "Timer", "VBX:CommonDialog"):
                continue
            bev = c.get("border_evidence") or {}
            bconf = conf.get("border_style")
            bevel = M.BEVEL_FIELDS.get(cls, ())
            bevel_proven = bool(bevel) and all(
                conf.get(x) in ("證實", "預設證實") for x in bevel)
            proven = (
                (cls in M.BORDER_STYLE_CLASSES and bconf in ("證實", "預設證實"))
                or bevel_proven
                or (cls in M.FIXED_CHROME and app.get("fixed_chrome_proven"))
                or bev.get("basis_band") in (M.NEW_BANDS_V29 | M.NEW_BANDS_V30 | M.NEW_BANDS_V31 | M.NEW_BANDS_V37))
            if not proven:
                border12.append((r["sample"], f.get("name"), cls,
                                 c.get("name"), g, app.get("parse_ok"),
                                 app.get("parse_error"),
                                 app.get("border_style"),
                                 app.get("border_style_default"), bconf,
                                 bev.get("basis_band"),
                                 sorted((app.get("props") or {}).keys())))
print("\n== border inferred", len(border12))
for x in border12:
    print(x)
# color inferred 明細類別
for r in rows:
    for f in r["forms"]:
        fapp = f.get("appearance") or {}
        if f.get("geometry") and fapp.get("back_color") is None \
                and fapp.get("back_color_default") is None:
            color_inf[("FORM", fapp.get("parse_ok"),
                       fapp.get("parse_error"))] += 1
            color_ex.setdefault(("FORM", fapp.get("parse_ok"),
                                 fapp.get("parse_error")),
                                (r["sample"], f.get("name")))
        if f.get("geometry") and fapp.get("back_color") is not None \
                and (fapp.get("confidence") or {}).get("back_color") != "證實":
            color_inf[("FORM-stored-inferred",)] += 1
            color_ex.setdefault(("FORM-stored-inferred",),
                                (r["sample"], f.get("name"),
                                 fapp.get("back_color")))
        for c in f["controls"]:
            cls = c.get("class_name"); g = c.get("geometry")
            if not g or cls in ("Menu", "Timer", "VBX:CommonDialog"):
                continue
            app = c.get("appearance") or {}
            _pt, _pb, rt, rb = M.color_tiers(app, cls)
            cev = c.get("color_evidence") or {}
            if rt == "inferred" and cev.get("basis_band") not in (
                    M.NEW_BANDS_V29 | M.NEW_BANDS_V31):
                key = (cls, rb, app.get("parse_ok"))
                color_inf[key] += 1
                color_ex.setdefault(key, (r["sample"], f.get("name"),
                                          c.get("name")))
print("\n== color inferred by class/band")
for k, v in color_inf.most_common(40):
    print(v, k, color_ex[k])
