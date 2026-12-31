#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v36D 普查2: 推定組成細分 (font fore=back / z 重疊對象類別 /
picture icon 尺寸 / coord 長尾 / color approx / menu / border)。
讀 v35 rows_after 快取, 只靜態。"""
import collections, pickle, sys
rows = pickle.load(open("../../work_v35/d_form/rows_after.pkl", "rb"))
TEXT = {"Label","CommandButton","CheckBox","OptionButton","Frame",
        "VBX:SSCommand","VBX:SSPanel","VBX:SSFrame","VBX:SSCheck",
        "VBX:SSOption","VBX:MhThreed","VBX:Label3D","VBX:Mh3dButn",
        "VBX:CGroupBox","TextBox","ListBox","ComboBox","DriveListBox",
        "DirListBox","FileListBox","VBX:Grid","VBX:GRAPH",
        "VBX:ClfFld100","VBX:TxtWnd"}
font_fore_back = collections.Counter(); font_cls = collections.Counter()
font_formfont = collections.Counter(); font_height = collections.Counter()
z_pair = collections.Counter(); z_self = collections.Counter()
z_blockers = collections.Counter()
coord_tail = []; color_approx = collections.Counter()
border_inf = collections.Counter(); menu_inf = []
icon_sizes = collections.Counter(); cb_back = collections.Counter()
for r in rows:
    for f in r["forms"]:
        ctls = [c for c in f["controls"]
                if "空名槽" not in (c.get("missing") or "")
                and "無控制項記錄" not in (c.get("missing") or "")]
        fapp = f.get("appearance") or {}
        ffont = fapp.get("font")
        # z blockers: clean overlap others for inferred-z controls
        def clean(c):
            a = c.get("appearance") or {}
            return bool(c.get("geometry") and a.get("visible") is not False
                        and not c.get("outside_form_full")
                        and c.get("class_name") not in
                        ("Menu", "Timer", "VBX:CommonDialog"))
        clean_ctls = [c for c in ctls if clean(c)]
        anc = []
        for c in ctls:
            s = set(); p = c.get("parent_pos"); seen = 0
            while p is not None and 0 <= p < len(ctls) and seen < 64:
                s.add(p); p = ctls[p].get("parent_pos"); seen += 1
            anc.append(s)
        pos_of = {id(c): i for i, c in enumerate(ctls)}
        for i, c in enumerate(ctls):
            cls = c.get("class_name") or ""
            app = c.get("appearance") or {}
            conf = app.get("confidence") or {}
            geom = c.get("geometry")
            if cls == "CommandButton" and geom:
                cb_back[(app.get("back_color"), app.get("back_color_source"),
                         conf.get("back_color"))] += 1
            if cls in TEXT and geom and not app.get("font") \
                    and (c.get("font_evidence") or {}).get(
                        "confidence") != "證實":
                font_cls[cls] += 1
                fore = app.get("fore_color") or app.get("fore_color_default")
                back = app.get("back_color") or app.get("back_color_default")
                font_fore_back[(cls, fore, back,
                                conf.get("fore_color"),
                                conf.get("back_color"))] += 1
                font_formfont[(bool(ffont),
                               (ffont or {}).get("name"),
                               (ffont or {}).get("size"))] += 1
                if geom[3]:
                    font_height[geom[3]] += 1
            zev = c.get("zorder_evidence") or {}
            if geom and cls not in ("Menu", "Timer", "VBX:CommonDialog") \
                    and zev.get("confidence") != "證實":
                z_self[cls] += 1
                g = c.get("geometry_abs") or geom
                blockers = []
                for o in clean_ctls:
                    if o is c:
                        continue
                    og = o.get("geometry_abs") or o["geometry"]
                    if min(g[0]+g[2], og[0]+og[2]) > max(g[0], og[0]) \
                            and min(g[1]+g[3], og[1]+og[3]) > \
                            max(g[1], og[1]):
                        oi = pos_of[id(o)]
                        if oi in anc[i] or i in anc[oi]:
                            continue
                        blockers.append(o.get("class_name"))
                        z_pair[(cls, o.get("class_name"))] += 1
                z_blockers[tuple(sorted(collections.Counter(
                    blockers).items()))] += 1
            gev = c.get("geometry_evidence") or {}
            if cls not in ("Menu", "Timer", "VBX:CommonDialog") \
                    and gev.get("confidence") != "證實":
                coord_tail.append((r["sample"], f["name"], cls,
                                   c.get("name"), geom,
                                   gev.get("confidence"),
                                   gev.get("basis"), app.get("parse_ok"),
                                   app.get("parse_error"),
                                   sorted((app.get("props") or {}).keys())))
            if cls == "Menu":
                mev = c.get("menu_evidence") or {}
                if mev.get("confidence") not in ("證實", "預設證實"):
                    menu_inf.append((r["sample"], f["name"], c.get("name"),
                                     c.get("caption"), c.get("menu_level"),
                                     mev))
        for pic in f.get("pictures") or []:
            icon_sizes[(pic.get("kind"), pic.get("width"),
                        pic.get("height"), pic.get("mode"),
                        pic.get("payload_present"))] += 1
print("font_cls", font_cls.most_common())
print("font fore==back proven-ish:")
for k, v in font_fore_back.most_common():
    if k[1] and k[1] == k[2]:
        print("  ", v, k)
print("font_formfont top", font_formfont.most_common(15))
print("font_height top", font_height.most_common(15))
print("cb_back top", cb_back.most_common(15))
print("z_self", z_self.most_common())
print("z_pair top", z_pair.most_common(40))
print("z_blockers top")
for k, v in z_blockers.most_common(25):
    print("  ", v, k)
print("coord_tail", len(coord_tail))
for t in coord_tail:
    print("  ", t)
print("menu_inf", menu_inf)
print("form pictures", icon_sizes.most_common(30))
