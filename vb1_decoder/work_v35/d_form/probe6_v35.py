#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v35D probe6: 錨定負座標/form parse_fail/menu/color/border 殘項。"""
import collections, pickle, sys
rows = pickle.load(open(sys.argv[1], "rb"))
anch_neg = collections.Counter(); form_pf = collections.Counter()
menu_inf = []; color_approx = collections.Counter()
border_approx = collections.Counter(); font_unres = []
for r in rows:
    if r.get("error"):
        continue
    for f in r["forms"]:
        fapp = f.get("appearance") or {}
        if f.get("geometry") and fapp.get("back_color") is None \
                and fapp.get("back_color_default") is None:
            form_pf[(r["sample"], fapp.get("parse_ok"),
                     fapp.get("color_classification"))] += 1
        for ctl in f.get("controls") or []:
            cls = ctl.get("class_name") or ""
            app = ctl.get("appearance") or {}
            gev = ctl.get("geometry_evidence") or {}
            anch = gev.get("anchored") or {}
            vals = anch.get("vals")
            if vals and (vals[0] < -3000 or vals[1] < -3000):
                anch_neg[(cls, ctl.get("geometry") is None,
                          anch.get("parse_ok"),
                          anch.get("unique_pid_table"))] += 1
                print("ANCHNEG", r["sample"], f.get("name"), cls,
                      ctl.get("name"), vals, "geom", ctl.get("geometry"))
            if cls == "Menu":
                mev = ctl.get("menu_evidence") or {}
                if mev.get("confidence") != "證實":
                    menu_inf.append((r["sample"], f.get("name"),
                                     ctl.get("name"), ctl.get("caption"),
                                     ctl.get("menu_level"), ctl.get("menu")))
            if ctl.get("geometry") and cls not in ("Menu", "Timer"):
                cev = ctl.get("color_evidence") or {}
                conf = app.get("confidence") or {}
                used = [k for k in ("back_color", "fore_color",
                                    "border_color", "fill_color")
                        if app.get(k) is not None
                        or app.get(k + "_default") is not None]
                if cev.get("confidence") != "證實" and not used \
                        and cls != "Image":
                    color_approx[(cls, app.get("parse_ok"),
                                  app.get("visible"),
                                  conf.get("visible"))] += 1
                bev = ctl.get("border_evidence") or {}
                if cls not in ("CheckBox", "OptionButton", "VBX:SSCheck",
                               "VBX:SSOption") \
                        and bev.get("confidence") != "證實" \
                        and conf.get("border_style") not in ("證實", "預設證實") \
                        and not app.get("fixed_chrome_proven") \
                        and not any(app.get(k) is not None for k in
                                    ("bevel_outer", "bevel_inner",
                                     "bevel_width", "shadow_style")):
                    border_approx[(cls, app.get("parse_ok"))] += 1
            fev = ctl.get("font_evidence") or {}
            if cls in ("Frame", "Label", "TextBox") and not ctl.get("geometry"):
                font_unres.append((r["sample"], cls, ctl.get("name"),
                                   ctl.get("caption")))
print("anch_neg", anch_neg)
print("form_color_approx", sum(form_pf.values()), form_pf.most_common(15))
print("menu_inf", len(menu_inf))
for m in menu_inf:
    print(" ", m)
print("color_approx_nofield", sum(color_approx.values()),
      color_approx.most_common(20))
print("border_approx", sum(border_approx.values()),
      border_approx.most_common(20))
print("font_unres_cand", font_unres)
