#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v37D 合成測試: 文法誤型修正 + z/font/border 新子帶 (雙份)。
只靜態, 不執行樣本。用法 synthetic_v37.py [pkg_dir]"""
import os, struct, sys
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
    chk(f"{tag} MhInput geom15/PassChar23=str",
        T.get(("VBX:MhInput", 15)) == "geom8"
        and T.get(("VBX:MhInput", 23)) == "str")
    chk(f"{tag} Mh3dCalendar 37=u16 35=pic",
        T.get(("VBX:Mh3dCalendar", 37)) == "u16"
        and T.get(("VBX:Mh3dCalendar", 35)) == "pic")
    chk(f"{tag} IndexTab 47=u16 52=bool 46=color",
        T.get(("VBX:VideoSoftIndexTab", 47)) == "u16"
        and T.get(("VBX:VideoSoftIndexTab", 52)) == "bool"
        and T.get(("VBX:VideoSoftIndexTab", 46)) == "color")
    chk(f"{tag} vsPrinter 18=bool 67=str 89=vsblob11 71=u16",
        T.get(("VBX:vsPrinter", 18)) == "bool"
        and T.get(("VBX:vsPrinter", 67)) == "str"
        and T.get(("VBX:vsPrinter", 89)) == "vsblob11"
        and T.get(("VBX:vsPrinter", 71)) == "u16")
    chk(f"{tag} vsInForm 45/46=u8 54=bool",
        T.get(("VBX:vsInForm", 45)) == "u8"
        and T.get(("VBX:vsInForm", 46)) == "u8"
        and T.get(("VBX:vsInForm", 54)) == "bool")
    chk(f"{tag} variant TextBox42/Timer5",
        mod._FP_PROP_VARIANTS.get("TextBox") == [{42: "str"}]
        and {5: "u8"} in mod._FP_PROP_VARIANTS.get("Timer", []))
    # 零填充尾段: VBMsg 串流 prop2 geom8 + 零填充
    stream = b"\xff\x00" + bytes([2]) + struct.pack(
        "<4h", 0, 0, 336, 336) + b"\x00" * 10
    props, ok, err = mod._fp_parse_props(stream, "VBX:VBMsg")
    chk(f"{tag} zero-tail parse_ok", ok and props.get(2) == [0, 0, 336, 336])
    stream2 = b"\xff\x00" + bytes([2]) + struct.pack(
        "<4h", 0, 0, 336, 336) + b"\x00\x01"
    chk(f"{tag} nonzero-tail not ok",
        not mod._fp_parse_props(stream2, "VBX:VBMsg")[1])
    # flat v37: Label 字形矩形右側平塗 (左對齊短字)
    lab = {"class_name": "Label", "caption": "Hi",
           "geometry": [0, 0, 3000, 300],
           "geometry_abs": [0, 0, 3000, 300],
           "appearance": {
               "parse_ok": True, "back_style": 1, "border_style": 0,
               "word_wrap": False, "alignment": 0,
               "back_color": "#c0c0c0",
               "font": {"name": "MS Sans Serif", "size": 8.25},
               "confidence": {"back_style": "證實",
                              "border_style": "證實",
                              "word_wrap": "證實",
                              "alignment": "證實",
                              "back_color": "證實", "font": "證實"}}}
    chk(f"{tag} flat37 label right-of-glyph",
        mod._fp_flat_paint_color_at_v37(
            lab, [2000, 0, 500, 300]) == "#c0c0c0")
    chk(f"{tag} flat37 label in-glyph None",
        mod._fp_flat_paint_color_at_v37(
            lab, [0, 0, 300, 200]) is None)
    lab_i = dict(lab)
    lab_i["appearance"] = dict(lab["appearance"])
    lab_i["appearance"]["confidence"] = dict(
        lab["appearance"]["confidence"], alignment="推定")
    chk(f"{tag} flat37 label inferred-align excluded",
        mod._fp_flat_paint_color_at_v37(
            lab_i, [2000, 0, 500, 300]) is None)
    # PictureBox 圖外平塗
    pb = {"class_name": "PictureBox",
          "geometry": [0, 0, 3000, 3000],
          "geometry_abs": [0, 0, 3000, 3000],
          "pictures": [{"payload": b"x", "width": 32, "height": 32}],
          "picture_mode": {"mode": "crop-top-left"},
          "appearance": {
              "parse_ok": True, "border_style": 0,
              "back_color": "#ffffff",
              "confidence": {"border_style": "證實",
                             "back_color": "證實"}}}
    chk(f"{tag} flat37 picturebox outside-pic",
        mod._fp_flat_paint_color_at_v37(
            pb, [1000, 0, 500, 500]) == "#ffffff")
    chk(f"{tag} flat37 picturebox inside-pic None",
        mod._fp_flat_paint_color_at_v37(
            pb, [0, 0, 400, 400]) is None)
    # SSCommand 面色
    ss = {"class_name": "VBX:SSCommand", "caption": "",
          "geometry": [0, 0, 1000, 400],
          "geometry_abs": [0, 0, 1000, 400], "pictures": [],
          "appearance": {"parse_ok": True, "confidence": {}}}
    chk(f"{tag} flat37 sscommand face",
        mod._fp_flat_paint_color_at_v37(
            ss, [100, 100, 500, 200]) == "#c0c0c0")
    chk(f"{tag} flat37 sscommand edge None",
        mod._fp_flat_paint_color_at_v37(
            ss, [0, 0, 500, 200]) is None)
    # subset v37: SSCheck 字形下方 / SSFrame 內部
    chk_ctl = {"class_name": "VBX:SSCheck", "caption": "Hi",
               "geometry": [0, 0, 2000, 1000],
               "geometry_abs": [0, 0, 2000, 1000],
               "appearance": {
                   "parse_ok": True, "alignment": 0,
                   "font": {"name": "MS Sans Serif", "size": 8.25},
                   "confidence": {"font": "證實",
                                  "alignment": "證實"}}}
    other = {"class_name": "Label", "geometry": [0, 800, 500, 200],
             "geometry_abs": [0, 800, 500, 200], "appearance": {}}
    chk(f"{tag} subset37 sscheck below-glyph",
        mod._fp_painted_subset_disjoint_v37(
            chk_ctl, other, [0, 800, 500, 200]))
    chk(f"{tag} subset37 sscheck in-glyph False",
        not mod._fp_painted_subset_disjoint_v37(
            chk_ctl, other, [300, 400, 500, 200]))
    frm = {"class_name": "VBX:SSFrame", "caption": "F",
           "geometry": [0, 0, 3000, 3000],
           "geometry_abs": [0, 0, 3000, 3000],
           "appearance": {"parse_ok": True, "confidence": {}}}
    chk(f"{tag} subset37 ssframe interior",
        mod._fp_painted_subset_disjoint_v37(
            frm, other, [1000, 1000, 500, 500]))
    chk(f"{tag} subset37 ssframe edge False",
        not mod._fp_painted_subset_disjoint_v37(
            frm, other, [0, 1000, 500, 500]))
    # font 同色不可見 / 透明反例
    def mk_lab(back_style):
        return {"class_name": "Label", "caption": "Hello",
                "geometry": [0, 0, 1000, 300],
                "appearance": {
                    "back_style": back_style,
                    "back_color": "#ffffff", "fore_color": "#ffffff",
                    "confidence": {"back_style": "證實",
                                   "back_color": "證實",
                                   "fore_color": "證實"}}}
    ctls = [mk_lab(1)]
    mod._fp_font_evidence(ctls)
    chk(f"{tag} font same-color opaque proven",
        ctls[0]["font_evidence"]["basis_band"]
        == "font_same_color_invisible_proven")
    ctls = [mk_lab(0)]
    mod._fp_font_evidence(ctls)
    chk(f"{tag} font same-color transparent excluded",
        ctls[0]["font_evidence"]["basis_band"]
        != "font_same_color_invisible_proven")
    # vsInForm 邊框
    ctls = [{"class_name": "VBX:vsInForm",
             "geometry": [0, 0, 1000, 300],
             "appearance": {"parse_ok": True,
                            "props": {"28": 12, "29": 12632256},
                            "confidence": {}}}]
    mod._fp_render_evidence(ctls)
    chk(f"{tag} border vsinform frame proven",
        ctls[0]["border_evidence"]["basis_band"]
        == "border_vsinform_frame_stored_proven")
    ctls[0]["appearance"]["parse_ok"] = False
    mod._fp_render_evidence(ctls)
    chk(f"{tag} border vsinform parse-fail excluded",
        ctls[0]["border_evidence"]["basis_band"]
        != "border_vsinform_frame_stored_proven")

print(f"\n{len(fails)} FAIL" if fails else "\nALL PASS")
sys.exit(1 if fails else 0)
