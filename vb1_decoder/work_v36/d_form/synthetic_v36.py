#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v36D 合成測試: 文法型別表 + z 新子帶 (decoder/gui 雙份)。
只靜態, 不執行樣本。用法 synthetic_v36.py [pkg_dir]"""
import os, sys
PKG = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "pkg_after")
sys.path.insert(0, PKG)
import vb1_decoder as D
import vb1_gui as G

fails = []
def chk(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)

for mod, tag in ((D, "decoder"), (G, "gui")):
    T = mod._FP_PROP_TYPES
    chk(f"{tag} MhTool geom3", T.get(("VBX:MhTool", 3)) == "geom8")
    chk(f"{tag} VBMsg geom2", T.get(("VBX:VBMsg", 2)) == "geom8")
    chk(f"{tag} IndexTab geom2",
        T.get(("VBX:VideoSoftIndexTab", 2)) == "geom8")
    chk(f"{tag} vsPrinter geom5",
        T.get(("VBX:vsPrinter", 5)) == "geom8")
    chk(f"{tag} Mh3dCalendar geom15",
        T.get(("VBX:Mh3dCalendar", 15)) == "geom8")
    chk(f"{tag} MhInvisible pid4=u16 pid5=geom8",
        T.get(("VBX:MhInvisible", 4)) == "u16"
        and T.get(("VBX:MhInvisible", 5)) == "geom8")
    chk(f"{tag} vsInForm 28=u16 29/30=color",
        T.get(("VBX:vsInForm", 28)) == "u16"
        and T.get(("VBX:vsInForm", 29)) == "color")
    chk(f"{tag} CSFORM 1/2=i32 Form32=bool",
        T.get(("VBX:CSFORM", 1)) == "i32"
        and T.get(("Form", 32)) == "bool")
    chk(f"{tag} GRAPH 36=color 51=u8(v34定案)",
        T.get(("VBX:GRAPH", 36)) == "color"
        and T.get(("VBX:GRAPH", 51)) == "u8")
    # z subset v36: 表單裁切
    a = {"class_name": "Label", "geometry": [0, 0, 1000, 300],
         "geometry_abs": [0, 0, 1000, 300], "parent_pos": None,
         "appearance": {}}
    b = {"class_name": "Label", "geometry": [9000, 0, 1000, 300],
         "geometry_abs": [9000, 0, 1000, 300], "parent_pos": None,
         "appearance": {}}
    inter_out = [9000, 0, 500, 300]
    chk(f"{tag} subset form-clip=4",
        mod._fp_painted_subset_disjoint(
            a, b, inter_out, [0, 0, 8000, 6000], [a, b]) == 4)
    chk(f"{tag} subset inside-form not 4",
        mod._fp_painted_subset_disjoint(
            a, b, [100, 0, 500, 300], [0, 0, 8000, 6000],
            [a, b]) != 4)
    # 透明 Label 對齊界: 左對齊短字, inter 在右側界外
    lab = {"class_name": "Label", "caption": "Hi",
           "geometry": [0, 0, 3000, 300],
           "geometry_abs": [0, 0, 3000, 300], "parent_pos": None,
           "appearance": {
               "back_style": 0, "border_style": 0,
               "word_wrap": False, "alignment": 0,
               "font": {"name": "MS Sans Serif", "size": 8.25},
               "confidence": {"back_style": "證實",
                              "border_style": "證實",
                              "word_wrap": "證實",
                              "alignment": "證實",
                              "font": "證實"}}}
    chk(f"{tag} subset align-bound=4",
        mod._fp_painted_subset_disjoint(
            lab, b, [2000, 0, 500, 300], None, [lab, b]) == 4)
    lab2 = dict(lab)
    lab2["appearance"] = dict(lab["appearance"])
    lab2["appearance"]["confidence"] = dict(
        lab["appearance"]["confidence"], font="推定")
    chk(f"{tag} subset align inferred-font excluded",
        mod._fp_painted_subset_disjoint(
            lab2, b, [2000, 0, 500, 300], None, [lab2, b]) != 4)
    # Shape 橢圓角
    shp = {"class_name": "Shape",
           "geometry": [0, 0, 2000, 2000],
           "geometry_abs": [0, 0, 2000, 2000], "parent_pos": None,
           "appearance": {"shape": 3, "back_style": 0,
                          "fill_style": 1,
                          "confidence": {"back_style": "證實"}}}
    chk(f"{tag} subset ellipse-corner=4",
        mod._fp_painted_subset_disjoint(
            shp, b, [0, 0, 200, 200], None, [shp, b]) == 4)
    chk(f"{tag} subset ellipse-center not 4",
        mod._fp_painted_subset_disjoint(
            shp, b, [900, 900, 200, 200], None, [shp, b]) != 4)
    # flat ext: 有字 Label 字形帶下方平塗
    flab = {"class_name": "Label", "caption": "Hello",
            "geometry": [0, 0, 2000, 1000],
            "geometry_abs": [0, 0, 2000, 1000],
            "appearance": {
                "parse_ok": True, "back_style": 1, "border_style": 0,
                "word_wrap": False, "back_color": "#c0c0c0",
                "font": {"name": "MS Sans Serif", "size": 8.25},
                "confidence": {"back_style": "證實",
                               "border_style": "證實",
                               "word_wrap": "證實",
                               "back_color": "證實",
                               "font": "證實"}}}
    chk(f"{tag} flat ext below-band",
        mod._fp_flat_paint_color_at(
            flab, [0, 600, 500, 300], True) == "#c0c0c0")
    chk(f"{tag} flat ext in-band None",
        mod._fp_flat_paint_color_at(
            flab, [0, 0, 500, 200], True) is None)
    chk(f"{tag} flat no-ext captioned None",
        mod._fp_flat_paint_color_at(
            flab, [0, 600, 500, 300]) is None)

print(f"\n{len(fails)} FAIL" if fails else "\nALL PASS")
sys.exit(1 if fails else 0)
