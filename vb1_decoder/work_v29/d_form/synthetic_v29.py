#!/usr/bin/env python3
"""v29D 合成測試：not-drawn 證據/z nothing/SSRibbon 解析/center。
只用 pkg_after 模組函數，不執行樣本。"""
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

def ctl(cls, geom, visible=True, visconf="預設證實", parent=None,
        caption="x", **appkw):
    app = {"visible": visible, "confidence": {"visible": visconf}}
    app.update(appkw)
    return {"class_name": cls, "geometry": geom, "geometry_abs": geom,
            "appearance": app, "parent_pos": parent,
            "caption": caption, "name": cls + "1",
            "geometry_evidence": {"confidence": "證實"}}

# font/color/border not-drawn: own invisible proven
ctls = [ctl("TextBox", [0, 0, 1000, 300], visible=False,
            visconf="證實", caption=None)]
G._fp_font_evidence(ctls); G._fp_render_evidence(ctls)
chk("font_not_drawn_own", ctls[0]["font_evidence"]["basis_band"]
    == "font_not_drawn_irrelevant")
chk("color_not_drawn_own", ctls[0]["color_evidence"]["basis_band"]
    == "color_not_drawn_irrelevant")
chk("border_not_drawn_own", ctls[0]["border_evidence"]["basis_band"]
    == "border_not_drawn_irrelevant")
# visible inferred invisible NOT counted
ctls = [ctl("TextBox", [0, 0, 1000, 300], visible=False,
            visconf="推定", caption=None)]
G._fp_font_evidence(ctls); G._fp_render_evidence(ctls)
chk("font_inv_inferred_excluded",
    ctls[0]["font_evidence"]["confidence"] == "推定")
chk("color_inv_inferred_excluded",
    ctls[0]["color_evidence"]["confidence"] == "推定")
# ancestor hidden proven
parent = ctl("Frame", [0, 0, 3000, 3000], visible=False, visconf="證實")
child = ctl("Label", [100, 100, 1000, 300], parent=0)
ctls = [parent, child]
G._fp_font_evidence(ctls); G._fp_render_evidence(ctls)
chk("font_not_drawn_anc", child["font_evidence"]["not_drawn_kind"]
    == "anc")
chk("border_not_drawn_anc",
    child["border_evidence"]["basis_band"]
    == "border_not_drawn_irrelevant")
# outside proven / geometry inferred excluded
c = ctl("Label", [9000, 0, 1000, 300]); c["outside_form_full"] = True
G._fp_render_evidence([c])
chk("color_not_drawn_outside",
    c["color_evidence"]["not_drawn_kind"] == "outside")
c = ctl("Label", [9000, 0, 1000, 300]); c["outside_form_full"] = True
c["geometry_evidence"] = {"confidence": "推定"}
G._fp_render_evidence([c])
chk("color_outside_geom_inferred_excluded",
    c["color_evidence"]["confidence"] == "推定")
# drawn control not upgraded
c = ctl("CommandButton", [0, 0, 1000, 300])
G._fp_render_evidence([c])
chk("color_drawn_not_upgraded",
    c["color_evidence"]["confidence"] == "推定")
# decoder sync
chk("decoder_has_render_evidence",
    hasattr(D, "_fp_render_evidence")
    and hasattr(D, "_fp_not_drawn_kinds")
    and hasattr(D, "_fp_draws_nothing_proven"))
# z nothing-partner: Label overlapped only by transparent empty Label
a = ctl("Label", [0, 0, 2000, 300], caption="hello")
b = ctl("Label", [0, 0, 2000, 300], caption="",
        back_style=0, border_style=None, border_style_default=0)
b["appearance"]["confidence"].update(
    {"back_style": "證實", "border_style": "預設證實"})
b["caption_source"] = "ff00-seq"
ctls = [a, b]
G._fp_zorder_evidence(ctls)
chk("z_overlap_nothing", a["zorder_evidence"]["basis_band"]
    == "overlap_nothing_z_irrelevant")
# partner with caption text -> still inferred
b2 = ctl("Label", [0, 0, 2000, 300], caption="text",
         back_style=0, border_style=None, border_style_default=0)
b2["appearance"]["confidence"].update(
    {"back_style": "證實", "border_style": "預設證實"})
ctls = [ctl("Label", [0, 0, 2000, 300], caption="hello"), b2]
G._fp_zorder_evidence(ctls)
chk("z_overlap_text_partner_inferred",
    ctls[0]["zorder_evidence"]["confidence"] == "推定")
# Line border 0 proven draws nothing; inferred conf excluded
ln = ctl("Line", [0, 0, 2000, 300], border_style=0)
ln["appearance"]["confidence"]["border_style"] = "證實"
chk("line_bs0_nothing", G._fp_draws_nothing_proven(ln))
ln["appearance"]["confidence"]["border_style"] = "推定"
chk("line_bs0_inferred_excluded",
    not G._fp_draws_nothing_proven(ln))
# SSRibbon tail: PictureUp/Dn payloads then AutoSize=0
def pic_prop(pid, payload):
    return bytes([pid]) + struct.pack("<i", len(payload)) + payload
geom = [20, 20, 500, 500]
stream = (bytes([4]) + struct.pack("<4h", *geom)
          + bytes([0x0F, 6, 0])
          + pic_prop(0x11, b"U" * 230)
          + pic_prop(0x12, b"D" * 246)
          + bytes([0x14, 0, 0x15, 0]))
pm = G._fp_picture_mode(stream, "VBX:SSRibbon", geom,
                        [{"width": 12, "height": 14}])
chk("ssribbon_autosize0_parsed", pm["autosize"] == 0
    and pm["props"].get("0x12") == 246)
stream1 = (bytes([4]) + struct.pack("<4h", *geom)
           + pic_prop(0x11, b"U" * 10) + bytes([0x14, 1]))
pm1 = G._fp_picture_mode(stream1, "VBX:SSRibbon", geom,
                         [{"width": 12, "height": 14}])
chk("ssribbon_autosize1_stretch", pm1["autosize"] == 1
    and pm1["mode"] == "stretch")
# center png: 2x2 red in 6x6 -> center pixel red, corner transparent
rgba = bytes([255, 0, 0, 255] * 4)
png = G._fp_picture_png(rgba, 2, 2, 6, 6, "center")
chk("center_png_valid", png[:8] == b"\x89PNG\r\n\x1a\n")
import zlib
# parse IDAT
pos = 8; raw = b""
while pos < len(png):
    ln = struct.unpack_from(">I", png, pos)[0]
    typ = png[pos + 4:pos + 8]
    if typ == b"IDAT":
        raw += png[pos + 8:pos + 8 + ln]
    pos += 12 + ln
data = zlib.decompress(raw)
stride = 1 + 6 * 4
chk("center_pixel_red",
    data[2 * stride + 1 + 2 * 4] == 255
    and data[1 + 3] == 0)
print(f"synthetic: {PASS} PASS / {FAIL} FAIL")
sys.exit(1 if FAIL else 0)
