#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v31 D 普查: 以 v30 rows_after 做未證池分解 (最終量測另以本輪 collect)。"""
import collections, pickle, sys
rows = pickle.load(open(sys.argv[1], "rb"))
TEXT = {"Label","CommandButton","CheckBox","OptionButton","Frame",
 "VBX:SSCommand","VBX:SSPanel","VBX:SSFrame","VBX:SSCheck","VBX:SSOption",
 "VBX:MhThreed","VBX:Label3D","VBX:Mh3dButn","VBX:CGroupBox",
 "TextBox","ListBox","ComboBox","DriveListBox","DirListBox","FileListBox",
 "VBX:Grid","VBX:GRAPH","VBX:ClfFld100","VBX:TxtWnd"}
font_inf = collections.Counter(); font_form = collections.Counter()
stored_eq_form = collections.Counter(); heights = collections.defaultdict(collections.Counter)
color_inf = collections.Counter(); cmd_back = collections.Counter()
border_inf = collections.Counter(); coord_inf = collections.Counter()
menu_inf = []; z_inf_cls = collections.Counter()
form_font_dist = collections.Counter()
for r in rows:
    if r.get("error"): continue
    for form in r["forms"]:
        fapp = form.get("appearance") or {}
        ffont = fapp.get("font")
        form_font_dist[(ffont["name"], ffont["size"], ffont["flag"] & 15) if ffont else None] += 1
        for ctl in form.get("controls") or []:
            miss = ctl.get("missing") or ""
            if "空名槽" in miss or "無控制項記錄" in miss: continue
            cls = ctl.get("class_name") or ""
            app = ctl.get("appearance") or {}
            geom = ctl.get("geometry")
            if cls == "Menu":
                mev = ctl.get("menu_evidence") or {}
                if mev.get("confidence") not in ("證實","預設證實"):
                    menu_inf.append((r["sample"], form.get("name"), ctl.get("name"),
                                     ctl.get("caption"), ctl.get("caption_source"),
                                     ctl.get("menu_level"), mev))
                continue
            if cls in ("Timer","VBX:CommonDialog"): continue
            # font
            if cls in TEXT and geom:
                fev = ctl.get("font_evidence") or {}
                if not app.get("font") and fev.get("confidence") != "證實":
                    font_inf[cls] += 1
                    font_form[(cls, bool(ffont))] += 1
                    if geom: heights[cls][geom[3]] += 1
                if app.get("font") and ffont:
                    eq = (app["font"]["name"]==ffont["name"] and
                          app["font"]["size"]==ffont["size"] and
                          (app["font"]["flag"]&15)==(ffont["flag"]&15))
                    stored_eq_form[(cls, eq)] += 1
                elif app.get("font"):
                    stored_eq_form[(cls, "form_missing")] += 1
            # color approx: replicate roughly
            if geom:
                cev = ctl.get("color_evidence") or {}
                if cev.get("basis_band") != "color_not_drawn_irrelevant":
                    # default_property_paint_inferred pool: back default excluded classes
                    if cls == "CommandButton":
                        cmd_back[(app.get("back_color"), app.get("back_color_default"),
                                  (app.get("confidence") or {}).get("back_color"))] += 1
            # border
            if geom and cls not in ("CheckBox","OptionButton","VBX:SSCheck","VBX:SSOption"):
                bev = ctl.get("border_evidence") or {}
                if bev.get("confidence") != "證實":
                    # may still be proven via border_style/bevel/fixed chrome in measure
                    border_inf[(cls, app.get("border_style"),
                                app.get("border_style_default"),
                                (app.get("confidence") or {}).get("border_style"),
                                bool(app.get("fixed_chrome_proven")),
                                app.get("parse_ok"))] += 1
            # coord
            gev = ctl.get("geometry_evidence") or {}
            if gev.get("confidence") != "證實":
                coord_inf[(cls, gev.get("confidence"), (gev.get("basis") or "")[:60],
                           bool(geom))] += 1
            # z
            if geom:
                zev = ctl.get("zorder_evidence") or {}
                if zev.get("confidence") != "證實":
                    z_inf_cls[cls] += 1
print("FORM_FONT", form_font_dist.most_common(15))
print("FONT_INF total", sum(font_inf.values()), font_inf.most_common())
print("FONT_INF formfont?", font_form.most_common())
print("STORED_EQ_FORM", stored_eq_form.most_common(30))
for cls in ("Label","CommandButton","CheckBox","TextBox","Frame"):
    print("HEIGHT", cls, heights[cls].most_common(8))
print("CMD_BACK", cmd_back.most_common(15))
print("BORDER_NONPROV_EVIDENCE", sum(border_inf.values()))
for k,v in border_inf.most_common(40): print("  ",v,k)
print("COORD_NONPROV")
for k,v in coord_inf.most_common(40): print("  ",v,k)
print("MENU_INF", len(menu_inf))
for m in menu_inf: print("  ",m)
print("Z_INF total", sum(z_inf_cls.values()), z_inf_cls.most_common(25))
