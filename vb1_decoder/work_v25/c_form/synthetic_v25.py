#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v25 C 合成串流檢查（只測副本解析分級，不執行樣本/runtime/VBX）。"""
import os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "pkg_after"))
import vb1_decoder as D

def vbx(*items):
    b = bytearray(b"\xff\x00")
    for pid, fmt, val in items:
        b.append(pid); b += struct.pack(fmt, val)
    b += b"\xff\x00"
    return bytes(b)

def plain(*items):
    b = bytearray(b"\x00")
    for pid, fmt, val in items:
        b.append(pid); b += struct.pack(fmt, val)
    b += b"\xff\x00"
    return bytes(b)

checks = []
def chk(name, cond, detail=""):
    checks.append((name, bool(cond), detail))
    print(("PASS " if cond else "FAIL ") + name, detail)

a = D._fp_appearance(vbx(), "VBX:SSCommand")
chk("SSCommand fore default", a["parse_ok"] and a["fore_color_default"] == "#000000"
    and a["confidence"]["fore_color"] == "預設證實", str(a.get("fore_color_default")))
chk("SSCommand bevel/outline default", a["bevel_width_default"] == 2
    and a["outline_default"] == 1
    and a["confidence"]["bevel_width"] == "預設證實")

for val in (0, 1, 2):
    a = D._fp_appearance(vbx((25, "<B", val)), "VBX:SSPanel")
    chk(f"SSPanel bevel_outer stored {val}", a["parse_ok"]
        and a["bevel_outer"] == val
        and a["confidence"]["bevel_outer"] == "證實", str(a["props"]))
a = D._fp_appearance(vbx(), "VBX:SSPanel")
chk("SSPanel defaults", a["bevel_outer_default"] == 2
    and a["bevel_inner_default"] == 0 and a["alignment_default"] == 7
    and a["fore_color_default"] == "#000000"
    and a["back_color_default"] is None)

a = D._fp_appearance(vbx((3, "<i", 0xC0C0C0), (25, "<B", 1),
                         (26, "<H", 2)), "VBX:Label3D")
chk("Label3D back/border stored", a["parse_ok"]
    and a["back_color"] == "#c0c0c0" and a["border_state"] == 1
    and a["border_thickness"] == 2
    and a["confidence"]["back_color"] == "證實"
    and a["fore_color_default"] == "#000000", str(a["props"]))

a = D._fp_appearance(vbx(), "VBX:Grid")
chk("Grid defaults", a["parse_ok"] and a["back_color_default"] == "#ffffff"
    and a["fore_color_default"] == "#000000"
    and a["border_style_default"] == 1
    and a["confidence"]["border_style"] == "預設證實")
a = D._fp_appearance(vbx((41, "<B", 0)), "VBX:Grid")
chk("Grid border stored 0", a["parse_ok"] and a["border_style"] == 0
    and a["confidence"]["border_style"] == "證實", str(a["props"]))

a = D._fp_appearance(vbx(), "VBX:VideoSoftElastic")
chk("Elastic custom defaults", a["parse_ok"]
    and a["back_color_default"] == "#c0c0c0"
    and a["fore_color_default"] == "#000000"
    and a["bevel_outer_default"] == 2 and a["bevel_inner_default"] == 3)

a = D._fp_appearance(vbx((18, "<i", 0x008000)), "VBX:MhCardDeck")
chk("MhCardDeck back stored proven", a["parse_ok"]
    and a["back_color"] == "#008000"
    and a["confidence"]["back_color"] == "證實", str(a["props"]))
a = D._fp_appearance(vbx(), "VBX:MhCardDeck")
chk("MhCardDeck back default", a["back_color_default"] == "#ffffff"
    and a["confidence"]["back_color"] == "預設證實")

a = D._fp_appearance(plain(), "Label")
chk("Label defaults", a["parse_ok"] and a["alignment_default"] == 0
    and a["back_style_default"] == 1 and a["word_wrap"] is False
    and a["confidence"]["word_wrap"] == "預設證實"
    and a["visible"] is True
    and a["confidence"]["visible"] == "預設證實"
    and a["enabled"] is True
    and a["confidence"]["enabled"] == "預設證實", str(a["props"]))
a = D._fp_appearance(plain(), "Shape")
chk("Shape back_style default", a["parse_ok"]
    and a["back_style_default"] == 0
    and a["confidence"]["back_style"] == "預設證實")
a = D._fp_appearance(plain((36, "<B", 2)), "TextBox")
chk("TextBox alignment stored proven", a["parse_ok"]
    and a["alignment"] == 2
    and a["confidence"]["alignment"] == "證實", str(a["props"]))

# Menu 預設證實（空串流走完）
m = D._fp_parse_menu_stream(b"\x13\xff\x03\x04File")
chk("Menu defaults", m is not None
    and m.get("visible_confidence") == "預設證實"
    and m.get("enabled_confidence") == "預設證實", str(m))

fails = [c for c in checks if not c[1]]
print(f"TOTAL {len(checks)} PASS {len(checks)-len(fails)} FAIL {len(fails)}")
sys.exit(1 if fails else 0)
