#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v30 D probe4: Text==name? / border+color approx census / coord inferred props / form approx."""
import collections, pickle, sys
rows = pickle.load(open(sys.argv[1], "rb"))
sys.path.insert(0, "pkg_before")
import vb1_gui as gui
print("COLOR_DEFAULTS", gui._FP_COLOR_DEFAULTS)
print("COLOR_DEFAULT_CUSTOM", getattr(gui, "_FP_COLOR_DEFAULT_CUSTOM", None))
print("COLOR_MAP", gui._FP_COLOR_MAP)
text_name = collections.Counter(); border_approx = collections.Counter()
color_approx = collections.Counter(); coord_inf = []
form_approx = []
# measure logic replication for border/color approx: import measure
sys.path.insert(0, ".")
import measure_v30 as M
for r in rows:
    if r.get("error"): continue
    for f in r["forms"]:
        fa = f.get("appearance") or {}
        if f.get("geometry") and fa.get("back_color") is None and fa.get("back_color_default") is None:
            form_approx.append((r["sample"], f.get("name"), fa.get("parse_ok"),
                                fa.get("color_classification"), sorted((fa.get("props") or {}).keys())))
        for c in f["controls"]:
            cls = c.get("class_name") or ""; app = c.get("appearance") or {}
            props = app.get("props") or {}; geom = c.get("geometry")
            if cls in ("TextBox","ComboBox") and geom:
                t = props.get("11")
                text_name[(cls, "absent" if t is None else "empty" if t=="" else
                           "eq_name" if t == c.get("name") else "other")] += 1
            if not geom or cls in ("Menu","Timer","VBX:CommonDialog"): continue
            # color render tier via measure color_tiers + not_drawn override
            _pt,_pb,_rt,_rb = M.color_tiers(app, cls)
            cev = (c.get("color_evidence") or {}).get("basis_band")
            if _rt == "inferred" and cev != "color_not_drawn_irrelevant":
                color_approx[(cls,_rb,app.get("color_classification"),
                              tuple(sorted(k for k in props if k in ("2","3","18","31"))))] += 1
            # border approx replication
            if cls not in M.BORDER_EXCLUDE:
                conf = app.get("confidence") or {}
                bev_fields = M.BEVEL_FIELDS.get(cls, ())
                bev_proven = bool(bev_fields) and all(conf.get(x) in ("證實","預設證實") for x in bev_fields)
                bs = app.get("border_style"); bconf = conf.get("border_style")
                proven = (cls in M.BORDER_STYLE_CLASSES and bconf in ("證實","預設證實")) or bev_proven or (cls in M.FIXED_CHROME and app.get("fixed_chrome_proven")) or (c.get("border_evidence") or {}).get("basis_band")=="border_not_drawn_irrelevant"
                if not proven:
                    border_approx[(cls, bs, app.get("border_style_default"), bconf,
                                   tuple((x, app.get(x), app.get(x+"_default"), conf.get(x)) for x in bev_fields),
                                   app.get("parse_ok"))] += 1
            gc = (c.get("geometry_evidence") or {}).get("confidence")
            if gc == "推定":
                coord_inf.append((r["sample"], cls, c.get("name"), geom,
                                  c.get("geometry_source"), app.get("parse_ok"),
                                  {k:props[k] for k in sorted(props) if k in ("2","3","4","5","6","7","8","9","10","11","12")}))
print("text_name", text_name)
print("\ncolor approx total", sum(color_approx.values()))
for k,v in color_approx.most_common(30): print(v,k)
print("\nborder approx total", sum(border_approx.values()))
for k,v in border_approx.most_common(30): print(v,k)
print("\nform approx", form_approx)
print("\ncoord inferred", len(coord_inf))
for e in coord_inf: print(e)
