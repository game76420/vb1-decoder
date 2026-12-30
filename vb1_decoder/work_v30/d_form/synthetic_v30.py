#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v30D 合成測試：Text 解析/無字形字型/邊框新子帶/z 子集不交/
幾何 Grid-HMeter-MhFileList/ff00 假 caption 抑制。只用 pkg_after
模組函數與合成串流，不執行樣本。"""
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
    c.update(kw)
    return c

def stream(cls_code, props):
    """props: list of (pid, bytes) 以 ff<pid> 串接 + ff00 尾段。"""
    out = bytes([cls_code])
    for pid, val in props:
        out += bytes([0xFF, pid]) + val
    return out + b"\xff\x00"

GEOM = struct.pack("<4h", 100, 200, 1500, 300)
# TextBox Text 已存
s = stream(0x02, [(4, GEOM), (11, b"\x05Hello")])
info = G._fp_parse_control_stream(s)
chk("textbox_text_stored", info["text"] == "Hello"
    and info["text_confidence"] == "證實")
chk("textbox_no_false_caption", info["caption"] is None)
# TextBox Text 缺存 = 空預設證實
s = stream(0x02, [(4, GEOM)])
info = G._fp_parse_control_stream(s)
chk("textbox_text_absent_empty", info["text"] == ""
    and info["text_confidence"] == "預設證實")
# ComboBox Text 已存空 / 缺存未定
s = stream(0x07, [(4, GEOM), (11, b"\x00")])
info = G._fp_parse_control_stream(s)
chk("combobox_text_empty_stored", info["text"] == ""
    and info["text_confidence"] == "證實")
s = stream(0x07, [(4, GEOM)])
info = G._fp_parse_control_stream(s)
chk("combobox_text_absent_ambiguous", info["text"] is None
    and info["text_confidence"] == "推定")
# ff00 假 caption 抑制（PictureBox 串流含 ff00 空字串形）
s = stream(0x00, [(5, GEOM), (0, b"\x00")])
info = G._fp_parse_control_stream(s)
chk("picturebox_no_ff00_caption", info["caption"] is None)
# font 無字形 Text 子帶 / 有字不計 / Combo 缺存不計
for name, c, want in [
        ("font_text_empty", ctl("TextBox", [0, 0, 1000, 300],
                                caption=None, text="",
                                text_confidence="預設證實"),
         "font_no_glyphs_text_empty_proven"),
        ("font_text_nonempty_excluded",
         ctl("TextBox", [0, 0, 1000, 300], caption=None,
             text="Hi", text_confidence="證實"),
         "font_default_or_parsed_inferred"),
        ("font_combo_absent_excluded",
         ctl("ComboBox", [0, 0, 1000, 300], caption=None,
             text=None, text_confidence="推定"),
         "font_default_or_parsed_inferred")]:
    G._fp_font_evidence([c])
    chk(name, c["font_evidence"]["basis_band"] == want)
# border 無 BorderStyle 槽 / parse 未走完不計 / CGroupBox
c = ctl("VBX:MhCardDeck", [0, 0, 1000, 1500],
        app={"parse_ok": True, "props": {}})
G._fp_render_evidence([c])
chk("border_no_border_model", c["border_evidence"]["basis_band"]
    == "border_no_border_property_fixed_proven")
c = ctl("VBX:MhCardDeck", [0, 0, 1000, 1500],
        app={"parse_ok": False, "props": {}})
G._fp_render_evidence([c])
chk("border_no_border_parsefail_excluded",
    c["border_evidence"]["confidence"] == "推定")
c = ctl("VBX:CGroupBox", [0, 0, 2000, 1000],
        app={"parse_ok": True, "props": {"17": 0, "18": 255}})
G._fp_render_evidence([c])
chk("border_cgroupbox_stored", c["border_evidence"]["basis_band"]
    == "border_cgroupbox_raised_shadow_stored_proven")
c = ctl("VBX:CGroupBox", [0, 0, 2000, 1000],
        app={"parse_ok": True, "props": {}})
G._fp_render_evidence([c])
chk("border_cgroupbox_absent_excluded",
    c["border_evidence"]["confidence"] == "推定")
# z Shape 透明框內子集不交 / 實心填色不計
shape_app = {"back_style": None, "back_style_default": 0,
             "fill_style": None, "border_width": 1,
             "confidence": {"visible": "預設證實",
                            "back_style": "預設證實"}}
inner = ctl("Label", [500, 500, 500, 300])
shape = ctl("Shape", [0, 0, 2000, 1500], caption=None,
            app=dict(shape_app))
G._fp_zorder_evidence([shape, inner])
chk("z_shape_interior_disjoint",
    inner["zorder_evidence"]["basis_band"]
    == "overlap_painted_subset_disjoint_z_irrelevant")
shape2 = ctl("Shape", [0, 0, 2000, 1500], caption=None,
             app=dict(shape_app, fill_style=0))
inner2 = ctl("Label", [500, 500, 500, 300])
G._fp_zorder_evidence([shape2, inner2])
chk("z_shape_solid_excluded",
    inner2["zorder_evidence"]["confidence"] == "推定")
# z Line 線段不交（對角線 bbox 重疊但線段遠離）/ 相交不計
line = ctl("Line", [0, 0, 2000, 2000], caption=None,
           line_points=[0, 0, 2000, 2000])
far = ctl("Label", [100, 1500, 300, 300])
G._fp_zorder_evidence([line, far])
chk("z_line_segment_miss",
    far["zorder_evidence"]["basis_band"]
    == "overlap_painted_subset_disjoint_z_irrelevant")
line2 = ctl("Line", [0, 0, 2000, 2000], caption=None,
            line_points=[0, 0, 2000, 2000])
near = ctl("Label", [900, 900, 300, 300])
G._fp_zorder_evidence([line2, near])
chk("z_line_segment_hit_excluded",
    near["zorder_evidence"]["confidence"] == "推定")
# 幾何：Grid prop2=BackColor 錨定證實（v30D 標）
def vbx_stream(name, props):
    out = b"\xff" + bytes([len(name)]) + name.encode()
    for pid, val in props:
        out += bytes([0xFF, pid]) + val
    return out + b"\xff\x00"
s = vbx_stream("Grid", [(2, struct.pack("<i", 0xFFFFFF)),
                        (4, GEOM)])
info = G._fp_parse_control_stream(s)
chk("grid_geom_proven_v30d",
    info["geometry"] == [100, 200, 1500, 300]
    and info["geometry_evidence"]["confidence"] == "證實"
    and "v30D" in info["geometry_evidence"]["basis"])
s = vbx_stream("HMeter", [(2, struct.pack("<i", 0xC0C0C0)),
                          (3, GEOM)])
info = G._fp_parse_control_stream(s)
chk("hmeter_geom_proven_v30d",
    info["geometry_evidence"]["confidence"] == "證實")
# ClfFld100 維持推定（prop2 語意未解）
s = vbx_stream("ClfFld100", [(2, struct.pack("<i", 0)), (3, GEOM)])
info = G._fp_parse_control_stream(s)
chk("clffld_geom_still_inferred",
    info["geometry_evidence"]["confidence"] == "推定")
# decoder/GUI 共用函數一致
chk("shared_font_evidence_same",
    D._fp_font_evidence.__code__.co_consts
    == G._fp_font_evidence.__code__.co_consts)
print(f"synthetic_v30: {PASS} PASS / {FAIL} FAIL")
sys.exit(1 if FAIL else 0)
