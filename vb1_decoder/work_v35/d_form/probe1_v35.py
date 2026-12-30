#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v35D probe1: 殘項普查 (rows_before.pkl, 靜態快取)。"""
import collections, pickle, sys
rows = pickle.load(open(sys.argv[1], "rb"))
TEXT = {"Label","CommandButton","CheckBox","OptionButton","Frame",
 "VBX:SSCommand","VBX:SSPanel","VBX:SSFrame","VBX:SSCheck","VBX:SSOption",
 "VBX:MhThreed","VBX:Label3D","VBX:Mh3dButn","VBX:CGroupBox","TextBox",
 "ListBox","ComboBox","DriveListBox","DirListBox","FileListBox",
 "VBX:Grid","VBX:GRAPH","VBX:ClfFld100","VBX:TxtWnd"}
font_inf = collections.Counter(); font_ex = {}
color_inf = collections.Counter(); border_inf = collections.Counter()
coord_inf = collections.Counter(); coord_ex = {}
z_ovl0 = collections.Counter(); z_dup = collections.Counter()
form_color = collections.Counter(); icon = collections.Counter()
shape_flat = collections.Counter(); flat_ext = collections.Counter()
cap_amp = collections.Counter()
for r in rows:
    if r.get("error"): continue
    for f in r["forms"]:
        fapp = f.get("appearance") or {}
        if f.get("geometry"):
            if fapp.get("back_color") is not None:
                form_color[("stored",(fapp.get("confidence") or {}).get("back_color"))] += 1
            elif fapp.get("back_color_default") is not None:
                form_color[("default",)] += 1
            else:
                form_color[("approx", fapp.get("parse_ok"), fapp.get("color_classification"))] += 1
        for pic in f.get("pictures") or []:
            if pic.get("prop") == 0x23 and not pic.get("sentinel"):
                icon[("bs", fapp.get("border_style"),
                      (fapp.get("confidence") or {}).get("border_style"),
                      "cb", fapp.get("control_box"),
                      (fapp.get("confidence") or {}).get("control_box"),
                      "maxb", fapp.get("max_button"), "minb", fapp.get("min_button"),
                      "wh", pic.get("width"), pic.get("height"))] += 1
        ctls = f.get("controls") or []
        # duplicate identical drawn controls (same geom/class/caption)
        seen = {}
        for ctl in ctls:
            if ctl.get("geometry"):
                k = (ctl.get("class_name"), tuple(ctl["geometry"]),
                     ctl.get("caption"), ctl.get("parent_pos"))
                if k in seen: z_dup[(ctl.get("class_name"), ctl.get("caption")=="")] += 1
                seen[k] = ctl
        for ctl in ctls:
            cls = ctl.get("class_name") or ""
            app = ctl.get("appearance") or {}
            conf = app.get("confidence") or {}
            geom = ctl.get("geometry")
            miss = ctl.get("missing") or ""
            if "空名槽" in miss or "無控制項記錄" in miss: continue
            if cls in ("Menu","Timer","VBX:CommonDialog"): continue
            # coord
            gev = ctl.get("geometry_evidence") or {}
            if not geom or gev.get("confidence") != "證實":
                coord_inf[(cls, gev.get("confidence"), (gev.get("basis") or "")[:60])] += 1
                coord_ex.setdefault(cls, (r["sample"], f.get("name"), ctl.get("name"), geom, gev.get("basis")))
            # font inferred: text-bearing, geom, no font, not proven band
            fev = ctl.get("font_evidence") or {}
            if cls in TEXT and geom and not app.get("font") \
               and fev.get("confidence") != "證實":
                cap = ctl.get("caption"); txt = ctl.get("text")
                font_inf[(cls, "cap" if cap else "nocap", "txt" if txt else "notxt")] += 1
                if cap and cap.replace("&","").strip() == "":
                    cap_amp[(cls, repr(cap))] += 1
                font_ex.setdefault(cls, (r["sample"], ctl.get("name"), cap, txt, app.get("parse_ok")))
            # color approx classes
            if geom and cls != "CommandButton":
                used = [k for k in ("back_color","fore_color","border_color","fill_color")
                        if app.get(k) is not None or app.get(k+"_default") is not None]
                if not used:
                    color_inf[(cls, app.get("parse_ok"), app.get("color_classification"))] += 1
            # border approx: not border-excluded, no bs/bevel/fixed/evidence
            if geom and cls not in ("CheckBox","OptionButton","VBX:SSCheck","VBX:SSOption"):
                bev = ctl.get("border_evidence") or {}
                if bev.get("confidence") != "證實" and conf.get("border_style") not in ("證實","預設證實") \
                   and not app.get("fixed_chrome_proven"):
                    border_inf[(cls, app.get("border_style"), conf.get("border_style"),
                                app.get("parse_ok"))] += 1
            # z ovl0 inferred
            ze = ctl.get("zorder_evidence") or {}
            if geom and ze.get("confidence") == "推定" and not ze.get("overlap_clean_count"):
                z_ovl0[(cls, app.get("visible"), conf.get("visible"),
                        bool(ctl.get("outside_form_full")),
                        gev.get("confidence"))] += 1
            # Shape flat candidates
            if cls == "Shape" and geom:
                shape_flat[(app.get("shape"), app.get("fill_style"),
                            app.get("back_style"), app.get("border_style"),
                            conf.get("fill_color"), app.get("fill_color") is not None,
                            app.get("fill_color_default") is not None)] += 1
            # flat extension candidates: empty caption opaque classes
            if geom and ctl.get("caption") == "" and cls in (
                    "Frame","VBX:SSPanel","VBX:SSFrame","CheckBox","OptionButton",
                    "VBX:SSCheck","VBX:SSOption","CommandButton","VBX:SSCommand",
                    "VBX:CGroupBox","VBX:MhThreed","TextBox","ListBox"):
                flat_ext[(cls, app.get("border_style"), conf.get("border_style"),
                          app.get("back_style"), conf.get("back_color"),
                          bool(ctl.get("pictures")))] += 1
for name, c in [("font_inf",font_inf),("cap_amp",cap_amp),("color_nofield",color_inf),
                ("border_inf",border_inf),("coord_inf",coord_inf),("z_ovl0",z_ovl0),
                ("z_dup_same_geom_cap_parent",z_dup),("form_color",form_color),
                ("icon",icon),("shape",shape_flat),("flat_ext_emptycap",flat_ext)]:
    print(name, sum(c.values()))
    for k,v in c.most_common(40): print("  ",v,k)
print("font_ex", font_ex)
print("coord_ex", coord_ex)
