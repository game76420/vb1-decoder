#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D probe2: rows_before 推定族群普查（同色字型候選/邊框/顏色/
picture icon/menu/幾何未解/form-level VBX 值）。只讀快取。"""
import collections, pickle, sys
rows = pickle.load(open(sys.argv[1] if len(sys.argv) > 1
                        else "rows_before.pkl", "rb"))
TEXT = {"Label", "CommandButton", "CheckBox", "OptionButton", "Frame",
        "VBX:SSCommand", "VBX:SSPanel", "VBX:SSFrame", "VBX:SSCheck",
        "VBX:SSOption", "VBX:MhThreed", "VBX:Label3D", "VBX:Mh3dButn",
        "VBX:CGroupBox", "TextBox", "ListBox", "ComboBox",
        "DriveListBox", "DirListBox", "FileListBox", "VBX:Grid",
        "VBX:GRAPH", "VBX:ClfFld100", "VBX:TxtWnd"}
same = collections.Counter(); same_ex = {}
border_inf = collections.Counter(); border_ex = {}
color_inf = collections.Counter()
icon = collections.Counter(); icon_ex = {}
menu_inf = []
geom_none = []; form_level = []
cap_amp = collections.Counter()
for r in rows:
    for f in r["forms"]:
        fapp = f.get("appearance") or {}
        for pic in f.get("pictures") or []:
            if pic.get("prop") == 0x23 and not pic.get("sentinel"):
                key = (pic.get("width"), pic.get("height"),
                       pic.get("decode_ok"), pic.get("decode_partial"),
                       fapp.get("control_box"),
                       (fapp.get("confidence") or {}).get("control_box"),
                       fapp.get("border_style"),
                       (fapp.get("confidence") or {}).get("border_style"))
                icon[key] += 1
                icon_ex.setdefault(key, (r["sample"], f.get("name")))
        for ctl in f["controls"]:
            cls = ctl.get("class_name"); app = ctl.get("appearance") or {}
            conf = app.get("confidence") or {}; geom = ctl.get("geometry")
            props = app.get("props") or {}
            if cls in ("VBX:vsInForm", "VBX:CSFORM", "VBX:CSPict",
                       "VBX:VBAScroll", "VBX:MsgBlaster",
                       "VBX:CGroupBox", "VBX:vsPrinter",
                       "VBX:MhTool", "VBX:MhInput", "VBX:VBMsg",
                       "VBX:MhSpread", "VBX:MHChart",
                       "VBX:VideoSoftAwk", "VBX:CurTimeCtl"):
                form_level.append((r["sample"], f.get("name"),
                                   f.get("geometry"), cls,
                                   ctl.get("name"), geom,
                                   ctl.get("geometry_abs"),
                                   app.get("parse_ok"),
                                   app.get("parse_error"),
                                   {k: props[k] for k in
                                    sorted(props, key=lambda x: (
                                        999 if x == "TAIL" else int(x)
                                        if x.isdigit() else 998))
                                    if k in ("1", "2", "3", "4", "5",
                                             "6", "15", "16", "17",
                                             "18", "19", "28")}))
            if geom is None and cls not in ("Menu", "Timer",
                                            "VBX:CommonDialog"):
                geom_none.append((r["sample"], f.get("name"), cls,
                                  ctl.get("name"), app.get("parse_ok"),
                                  app.get("parse_error"),
                                  sorted(props.keys())))
            if cls == "Menu":
                mev = ctl.get("menu_evidence") or {}
                if mev.get("confidence") != "證實":
                    menu_inf.append((r["sample"], f.get("name"),
                                     ctl.get("name"),
                                     ctl.get("menu_level"),
                                     ctl.get("caption"),
                                     ctl.get("caption_source"),
                                     ctl.get("menu"), mev))
                continue
            # 同色字型候選（無解析字型、有字）
            bc = app.get("back_color") or app.get("back_color_default")
            fc = app.get("fore_color") or app.get("fore_color_default")
            cap = (ctl.get("caption") or "")
            txt = (ctl.get("text") or "")
            if (cls in TEXT and geom and not app.get("font")
                    and (cap.strip() or txt.strip())
                    and bc and fc and bc == fc):
                key = (cls, conf.get("back_color"), conf.get("fore_color"),
                       app.get("back_style"),
                       app.get("back_style_default"),
                       conf.get("back_style"),
                       (ctl.get("font_evidence") or {}).get("basis_band"))
                same[key] += 1
                same_ex.setdefault(key, (r["sample"], f.get("name"),
                                         ctl.get("name"), cap[:30],
                                         txt[:30], bc))
            if cap and cap.replace("&", "").strip() == "":
                cap_amp[(cls, repr(cap))] += 1
            # 邊框推定近似（measure 口徑近似：非排除類、有幾何、
            # border_evidence 非證實且非 bevel/fixed/stored/default）
            if geom and cls not in ("CheckBox", "OptionButton",
                                    "VBX:SSCheck", "VBX:SSOption",
                                    "Menu", "Timer",
                                    "VBX:CommonDialog"):
                bev = ctl.get("border_evidence") or {}
                if bev.get("confidence") != "證實":
                    key = (cls, app.get("parse_ok"),
                           app.get("border_style"),
                           app.get("border_style_default"),
                           conf.get("border_style"),
                           app.get("fixed_chrome_proven"))
                    border_inf[key] += 1
                    border_ex.setdefault(key, (r["sample"],
                                               f.get("name"),
                                               ctl.get("name")))
print("== same-color font candidates")
for k, v in same.most_common():
    print(v, k, same_ex[k])
print("\n== caption only-&/ws")
for k, v in cap_amp.most_common(20):
    print(v, k)
print("\n== border_evidence not proven (raw, incl stored/default/fixed)")
for k, v in border_inf.most_common(40):
    print(v, k, border_ex[k])
print("\n== form icon pics")
for k, v in icon.most_common(30):
    print(v, k, icon_ex[k])
print("\n== menu inferred", len(menu_inf))
for x in menu_inf:
    print(x)
print("\n== geometry_none", len(geom_none))
for x in geom_none:
    print(x)
print("\n== form-level / parse-fail classes")
for x in form_level:
    print(x)
