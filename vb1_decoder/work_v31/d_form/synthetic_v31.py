#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v31D 合成測試: ComboBox Text 缺存分級/選單 caption 缺存/
SSRibbon tail AutoSize/顏色邊框新子帶/z Image-Label 子集/
未知 prop 型別。只用 pkg_after 函數與合成串流, 不執行樣本。"""
import os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "pkg_after"))
import vb1_gui as G  # noqa: E402
import vb1_decoder as D  # noqa: E402
PASS = FAIL = 0
def chk(name, cond):
    global PASS, FAIL
    if cond: PASS += 1; print("PASS", name)
    else: FAIL += 1; print("FAIL", name)
def ctl(cls, geom, caption="x", **kw):
    app = {"visible": True, "confidence": {"visible": "預設證實"}}
    app.update(kw.pop("app", {}))
    c = {"class_name": cls, "geometry": geom, "geometry_abs": geom,
         "appearance": app, "parent_pos": kw.pop("parent", None),
         "caption": caption, "name": cls + "1",
         "geometry_evidence": {"confidence": "證實"}}
    c.update(kw); return c
def stream(code, props):
    out = bytes([code])
    for pid, val in props:
        out += bytes([0xFF, pid]) + val
    return out + b"\xff\x00"
GEOM = struct.pack("<4h", 100, 200, 1500, 300)
# ComboBox: Style 缺存缺 Text = 空證實; Style2 缺存維持推定
info = G._fp_parse_control_stream(stream(0x07, [(4, GEOM)]))
chk("combo_style_absent_text_empty", info["text"] == ""
    and info["text_confidence"] == "預設證實")
info = G._fp_parse_control_stream(
    stream(0x07, [(4, GEOM), (31, b"\x02")]))
chk("combo_style2_text_absent_inferred", info["text"] is None
    and info["text_confidence"] == "推定")
info = G._fp_parse_control_stream(
    stream(0x07, [(4, GEOM), (31, b"\x01")]))
chk("combo_style1_text_empty", info["text"] == ""
    and info["text_confidence"] == "預設證實")
# 未知 prop 型別: TextBox42 DataField str / VScrollBar19 Tag /
# MMControl19 u8 (appearance parse_ok)
for name, cls, s in [

        ("vscroll19_parse_ok", "VScrollBar",
         stream(0x0A, [(2, GEOM), (19, b"\x03tag")]))]:
    info = G._fp_parse_control_stream(s)
    chk(name, (info.get("appearance") or {}).get("parse_ok") is True)
app = G._fp_appearance(
    b"\xff\x04Name" + bytes([0xFF, 19, 0xFF]) + b"\xff\x00",
    "VBX:MMControl")
chk("mmcontrol19_parse_ok", app.get("parse_ok") is True)
# 選單 caption 缺存走完證實 / 未走完推定
def menu_ctl(absent, unknown):
    return {"class_name": "Menu", "caption": "", "menu_level": 3,
            "menu": {"caption_absent": absent, "unknown_tail": unknown,
                     "visible": True, "separator": False,
                     "visible_confidence": "預設證實",
                     "enabled_confidence": "預設證實",
                     "checked_confidence": "預設證實",
                     "shortcut_confidence": "證實"}}
c = menu_ctl(True, None); G._fp_menu_evidence([c])
chk("menu_caption_absent_proven",
    c["menu_evidence"]["basis_band"]
    == "menu_dropdown_caption_absent_empty_proven")
c = menu_ctl(True, "ffff00"); G._fp_menu_evidence([c])
chk("menu_caption_absent_unknown_inferred",
    c["menu_evidence"]["confidence"] == "推定")
# SSRibbon tail: Tag/Value/GroupAllowAllUp 在 AutoSize 前
tail = (bytes([13, 5]) + b"click" + bytes([14, 0, 15, 1, 0, 16, 0])
        + bytes([17]) + struct.pack("<i", 0)
        + bytes([19, 1, 20, 2, 21, 255, 24, 2, 0, 25, 255]))
# _fp_tail_after_geometry 需要幾何標記; 直接組串流: geom prop4
s = bytes([0xFF, 4]) + GEOM + tail
pm = G._fp_picture_mode(s, "VBX:SSRibbon", [100, 200, 1500, 300], [])
chk("ssribbon_autosize_after_tag", pm["autosize"] == 2
    and pm["autosize_v31d"] is True)
# 顏色/邊框新子帶
for name, c, field, want in [
        ("color_scrollbar_fixed",
         ctl("VScrollBar", [0, 0, 300, 1500],
             app={"parse_ok": True, "props": {}}),
         "color_evidence", "color_fixed_chrome_system_proven"),
        ("color_pictureclip_no_prop",
         ctl("VBX:PictureClip", [0, 0, 1000, 1000],
             app={"parse_ok": True, "props": {}}),
         "color_evidence", "color_no_color_property_fixed_proven"),
        ("color_scrollbar_parse_fail_excluded",
         ctl("VScrollBar", [0, 0, 300, 1500],
             app={"parse_ok": False, "props": {}}),
         "color_evidence", "color_render_as_classified"),
        ("border_mhinvisible_no_prop",
         ctl("VBX:MhInvisible", [0, 0, 1000, 1000],
             app={"parse_ok": True, "props": {}}),
         "border_evidence", "border_no_border_property_fixed_proven"),
        ("border_mh3dbutn_bevel_colors",
         ctl("VBX:Mh3dButn", [0, 0, 1000, 400],
             app={"parse_ok": True,
                  "props": {"44": 16777215, "45": 12632256,
                            "46": 8421504}}),
         "border_evidence", "border_bevel_colors_stored_proven"),
        ("border_mh3dbutn_missing_color_excluded",
         ctl("VBX:Mh3dButn", [0, 0, 1000, 400],
             app={"parse_ok": True, "props": {"44": 16777215}}),
         "border_evidence", "border_render_as_classified")]:
    G._fp_render_evidence([c])
    chk(name, c[field]["basis_band"] == want)
# 顏色槽解析: MhCommand Back3 stored / StatusBar Back2 stored
app = G._fp_appearance(
    b"\xff\x04Name" + bytes([0xFF, 3])
    + struct.pack("<i", 16777215) + b"\xff\x00", "VBX:MhCommand")
chk("mhcommand_backcolor_stored", app["back_color"] == "#ffffff"
    and app["confidence"]["back_color"] == "證實")
app = G._fp_appearance(
    b"\xff\x04Name" + bytes([0xFF, 2])
    + struct.pack("<i", 12632256) + b"\xff\x00", "VBX:StatusBar")
chk("statusbar_backcolor_stored", app["back_color"] == "#c0c0c0")
# z 子集: Image crop 不交 / 相交排除 / 透明 Label 字形帶下
img = ctl("Image", [0, 0, 2000, 2000], caption=None,
          pictures=[{"payload": b"x", "width": 20, "height": 20}],
          picture_mode={"stretch": False})
other = ctl("Label", [1000, 1000, 500, 300])
chk("z_image_subset_disjoint",
    G._fp_painted_subset_disjoint(other, img,
                                  (1000, 1000, 500, 300)) == 2)
chk("z_image_subset_intersect_excluded",
    not G._fp_painted_subset_disjoint(other, img, (100, 100, 500, 300)))
lab = ctl("Label", [0, 0, 2000, 1000], caption="Hi",
          app={"back_style": 0, "border_style": 0,
               "font": {"name": "MS Sans Serif", "size": 8.25},
               "confidence": {"visible": "預設證實",
                              "back_style": "證實",
                              "border_style": "預設證實",
                              "font": "證實"}})
chk("z_label_transp_below_glyphs",
    G._fp_painted_subset_disjoint(other, lab,
                                  (0, 300, 500, 300)) == 2)
chk("z_label_transp_glyph_band_excluded",
    not G._fp_painted_subset_disjoint(other, lab, (0, 100, 500, 300)))
lab2 = ctl("Label", [0, 0, 2000, 1000], caption="Hi\nYo",
           app=lab["appearance"])
chk("z_label_multiline_excluded",
    not G._fp_painted_subset_disjoint(other, lab2, (0, 300, 500, 300)))
# decoder/gui 共用函數一致
chk("decoder_gui_shared", D._fp_painted_subset_disjoint(
    other, img, (1000, 1000, 500, 300)) == 2)
print(f"synthetic {PASS} PASS / {FAIL} FAIL")
sys.exit(1 if FAIL else 0)
