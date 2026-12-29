#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v25 C: 用 v24 rows_after.pkl (166) 分解 all92 九維推定桶逐類。
all92 = 166 扣 v20blind34/v22blind21/v23blind19 (同 analyze_v24)。
只靜態讀快取，不執行樣本。"""
import pickle, collections, sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
rows = pickle.load(open(os.path.join(ROOT, "work_v24/c_form/rows_after.pkl"), "rb"))
rows92 = [r for r in rows if r["group"] not in ("v20blind34", "v22blind21", "v23blind19")]
print("samples92", len(rows92), collections.Counter(r["group"] for r in rows92))

CAPTION_BEARING = {"Label","CommandButton","CheckBox","OptionButton","Frame",
 "VBX:SSCommand","VBX:SSPanel","VBX:SSFrame","VBX:SSCheck","VBX:SSOption",
 "VBX:MhThreed","VBX:Label3D","VBX:Mh3dButn","VBX:CGroupBox"}
TEXT_BEARING = CAPTION_BEARING | {"TextBox","ListBox","ComboBox","DriveListBox",
 "DirListBox","FileListBox","VBX:Grid","VBX:GRAPH","VBX:ClfFld100","VBX:TxtWnd"}
NONVISUAL = {"Menu","Timer","VBX:CommonDialog"}
BORDER_EXCLUDE = {"CheckBox","OptionButton","VBX:SSCheck","VBX:SSOption"}
COLOR_USED = {
 "Label":("back_color","fore_color"),"CommandButton":("back_color","fore_color"),
 "Frame":("back_color","fore_color"),"CheckBox":("back_color","fore_color"),
 "OptionButton":("back_color","fore_color"),"TextBox":("back_color","fore_color"),
 "ListBox":("back_color","fore_color"),"ComboBox":("back_color","fore_color"),
 "DriveListBox":("back_color","fore_color"),"DirListBox":("back_color","fore_color"),
 "FileListBox":("back_color","fore_color"),"PictureBox":("back_color",),
 "Image":("back_color",),"Shape":("border_color","fill_color"),"Line":("border_color",),
 "VBX:SSPanel":("back_color","fore_color"),"VBX:SSFrame":("back_color","fore_color"),
 "VBX:MhThreed":("back_color","fore_color"),"VBX:SSCommand":("back_color","fore_color"),
 "VBX:SSCheck":("fore_color",),"VBX:SSOption":("fore_color",)}
COLOR_FIELDS = ("back_color","fore_color","border_color","fill_color")

def is_ph(c):
    m = c.get("missing") or ""
    return "空名槽" in m or "無控制項記錄" in m

cap_src_cls = collections.Counter(); cap_absent_parseok = collections.Counter()
cap_eq_name_stored = collections.Counter(); cap_stored_total = collections.Counter()
border_inf_cls = collections.Counter(); border_all_cls = collections.Counter()
color_band_cls = collections.Counter(); color_app_detail = collections.Counter()
font_cls = collections.Counter(); font_names = collections.Counter()
font_absent_parseok = collections.Counter()
geom_inf_cls = collections.Counter(); geom_inf_sample = collections.Counter()
menu_detail = collections.Counter()
pic_owner = collections.Counter()
align_detail = collections.Counter()
ev_detail = collections.Counter()
backstyle_detail = collections.Counter()
caption_absent_examples = []

for r in rows92:
    for f in r["forms"]:
        for ctl in f["controls"]:
            if is_ph(ctl): continue
            cls = ctl.get("class_name") or ""
            geom = ctl.get("geometry")
            app = ctl.get("appearance") or {}
            conf = app.get("confidence") or {}
            if cls == "Menu":
                m = ctl.get("menu") or {}
                menu_detail[("level", ctl.get("menu_level"))] += 1
                menu_detail[("caption_src", ctl.get("caption_source"))] += 1
                menu_detail[("checked", bool(m.get("checked")))] += 1
                menu_detail[("shortcut", bool(m.get("shortcut")))] += 1
                menu_detail[("visible_raw", m.get("prop02_raw"))] += 1
                menu_detail[("enabled_raw", m.get("prop05_raw"))] += 1
                continue
            if cls in NONVISUAL: continue
            # caption
            if cls in CAPTION_BEARING:
                src = ctl.get("caption_source")
                cap_src_cls[(src, cls)] += 1
                if src and ("absent" in src):
                    cap_absent_parseok[(cls, app.get("parse_ok"), ctl.get("caption") == ctl.get("name"), ctl.get("caption") == "")] += 1
                    if len(caption_absent_examples) < 15:
                        caption_absent_examples.append((r["sample"], f.get("name"), cls, ctl.get("name"), repr(ctl.get("caption")), src, app.get("parse_ok")))
                if src in ("ff00-seq","vbx-prop11-seq","vbx-prop15-seq","vbx-prop22-seq","vbx-prop33-seq"):
                    cap_stored_total[cls] += 1
                    if ctl.get("caption") == ctl.get("name"):
                        cap_eq_name_stored[cls] += 1
            # border
            if cls not in BORDER_EXCLUDE:
                border_all_cls[cls] += 1
                bconf = conf.get("border_style")
                if not (geom and cls in ("Label","TextBox","PictureBox","Image","Shape","Line") and bconf in ("證實","預設證實")):
                    if geom:
                        border_inf_cls[(cls, bconf, app.get("border_style"), app.get("parse_ok"))] += 1
            # color render band replicate
            present = [x for x in COLOR_FIELDS if app.get(x) is not None]
            defaults = [x for x in COLOR_FIELDS if app.get(x+"_default") is not None]
            used = COLOR_USED.get(cls, ())
            if cls == "Shape": used = ("back_color","border_color","fill_color")
            if any(app.get(x) is not None and conf.get(x)=="證實" for x in used):
                band="stored_proven"
            elif any(x in defaults and not (x=="back_color" and cls in ("CommandButton","Label","Frame","CheckBox","OptionButton","Image")) for x in used):
                band="default_proven"
            elif any(app.get(x) is not None for x in used):
                band="stored_inferred"
            elif defaults:
                band="default_paint_inferred"
            else:
                band="approx_palette"
            if geom:
                color_band_cls[(band, cls)] += 1
                if band in ("default_paint_inferred","approx_palette"):
                    color_app_detail[(band, cls, tuple(sorted((x, app.get(x+"_source"), conf.get(x)) for x in COLOR_FIELDS if app.get(x+"_source")!="none")), app.get("color_classification"), app.get("parse_ok"))] += 1
            # font
            if cls in TEXT_BEARING:
                fd = app.get("font") or ctl.get("font_detail")
                if fd:
                    font_cls[(cls,"parsed")] += 1
                    font_names[(fd.get("name"), fd.get("size"))] += 1
                else:
                    font_cls[(cls,"none")] += 1
                    font_absent_parseok[(cls, app.get("parse_ok"))] += 1
            # geom inferred
            ev = ctl.get("geometry_evidence") or {}
            if geom and ev.get("confidence") != "證實":
                geom_inf_cls[(cls, ev.get("confidence"), ctl.get("geometry_source"))] += 1
                geom_inf_sample[r["sample"]] += 1
            if cls in ("Label","TextBox"):
                align_detail[(cls, app.get("alignment"), app.get("parse_ok"))] += 1
            for fld in ("visible","enabled"):
                ev_detail[(fld, cls, conf.get(fld), app.get(fld))] += 1
            if cls in ("Label","Shape"):
                backstyle_detail[(cls, app.get("back_style"), app.get("parse_ok"))] += 1
            for p in ctl.get("pictures") or []:
                if not p.get("sentinel"):
                    pic_owner[(cls, p.get("prop"), (ctl.get("picture_mode") or {}).get("mode") if isinstance(ctl.get("picture_mode"),dict) else ctl.get("picture_mode"))] += 1
        for p in f.get("pictures") or []:
            if not p.get("sentinel"):
                pic_owner[("FORM", p.get("prop"), None)] += 1

def show(title, counter, top=60):
    print(f"\n== {title} ==")
    for k,v in counter.most_common(top):
        print(f"{v:6d} {k}")

show("caption src x cls (inferred only)", collections.Counter({k:v for k,v in cap_src_cls.items() if k[0] and not k[0].endswith("-seq") and k[0]!="ff00-seq"}))
show("caption absent parse_ok/eq_name/empty", cap_absent_parseok)
print("caption absent examples", caption_absent_examples)
show("caption stored eq name / total", cap_eq_name_stored); show("caption stored total", cap_stored_total)
show("border inferred cls", collections.Counter({k[0]:sum(v for kk,v in border_inf_cls.items() if kk[0]==k[0]) for k in border_inf_cls}))
show("border inferred detail", border_inf_cls)
show("color band x cls inferred", collections.Counter({k:v for k,v in color_band_cls.items() if k[0] in ("default_paint_inferred","approx_palette","stored_inferred")}))
show("color app detail inferred", color_app_detail, 40)
show("font cls none", collections.Counter({k:v for k,v in font_cls.items() if k[1]=="none"}))
show("font absent parse_ok", font_absent_parseok)
show("font names top", font_names, 30)
show("geom inferred", geom_inf_cls, 40); show("geom inferred sample", geom_inf_sample, 20)
show("menu detail", menu_detail, 40)
show("pic owner", pic_owner, 40)
show("align", align_detail, 20)
show("backstyle", backstyle_detail, 20)
# ev summary aggregated by conf
evagg = collections.Counter()
for (fld,cls,c,val),v in ev_detail.items(): evagg[(fld,c,val)] += v
show("ev agg", evagg, 30)
