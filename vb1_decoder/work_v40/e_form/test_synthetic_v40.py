#!/usr/bin/env python3
# v40E synthetic: VB4 appearance 衍生/Line 正規化/font_default
# 擴充/Mh3dCalendar TextColor/GRAPH palette/CSPict BorderEffect
import os, sys
sys.path.insert(0, os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "pkg_after"))
import vb1_decoder as D, vb1_gui as G
fails = []
def chk(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)

# VB4 appearance: Label back3/fore4/geom5/visible10/font37
props = {0: "Hi", 3: 12632256, 4: 255, 5: [0, 0, 1000, 300],
         10: 0, 18: 1, 37: {"name": "Arial", "size": 12.0,
                             "weight": 700, "bold": True}}
app = D._fp_appearance_from_props(
    props, "Label", True, None,
    font_override=props[37], tier_cap="推定")
chk("vb4 label back stored inferred",
    app["back_color"] == "#c0c0c0"
    and app["confidence"]["back_color"] == "推定")
chk("vb4 label fore stored", app["fore_color"] == "#ff0000")
chk("vb4 label visible false", app["visible"] is False
    and app["confidence"]["visible"] == "推定")
chk("vb4 font proven", app["font"]["name"] == "Arial"
    and app["confidence"]["font"] == "證實"
    and app["font"]["bold"] is True)
# 缺存預設降級
app2 = D._fp_appearance_from_props(
    {0: "x", 5: [0, 0, 10, 10]}, "Label", True, None,
    tier_cap="推定")
chk("vb4 default downgraded",
    app2["back_color_default"] == "#ffffff"
    and app2["confidence"]["back_color"] == "預設推定")
chk("vb4 font_default inferred",
    app2["font_default"] is not None
    and app2["confidence"]["font"] == "預設推定")
# VB1-3 font_default 擴充類別（無 tier_cap 不降級）
app3 = G._fp_appearance_from_props(
    {0: "x", 5: [0, 0, 10, 10]}, "CheckBox", True, None)
chk("checkbox font_default", app3["font_default"] is not None
    and app3["confidence"]["font"] == "預設推定")
# Mh3dCalendar TextColor33 -> fore proven, Fill29 -> back inferred
app4 = D._fp_appearance_from_props(
    {15: [0, 0, 100, 100], 27: 0, 29: 16777215, 33: 16711680},
    "VBX:Mh3dCalendar", True, None)
chk("calendar textcolor fore proven",
    app4["fore_color"] == "#0000ff"
    and app4["confidence"]["fore_color"] == "證實"
    and app4["fore_color_source"] == "stored-textcolor33")
chk("calendar fill back inferred",
    app4["back_color"] == "#ffffff"
    and app4["confidence"]["back_color"] == "推定")
chk("calendar border color", app4["border_color"] == "#000000")
# GRAPH palette enum: Background stored 7, Foreground absent
app5 = D._fp_appearance_from_props(
    {2: [0, 0, 100, 100], 35: 7}, "VBX:GRAPH", True, None)
chk("graph background enum",
    app5["graph_background_name"] == "Light Gray"
    and app5["back_color"] == "#aaaaaa"
    and app5["confidence"]["back_color"] == "推定")
chk("graph foreground undefined no color",
    app5["graph_foreground"] == 16
    and app5["graph_foreground_name"] == "Undefined"
    and app5["fore_color"] is None)
app6 = D._fp_appearance_from_props(
    {2: [0, 0, 100, 100], 51: 0}, "VBX:GRAPH", True, None)
chk("graph foreground black stored",
    app6["fore_color"] == "#000000"
    and app6["graph_background_name"] == "White")
# CSPict BorderEffect
app7 = D._fp_appearance_from_props(
    {1: 0, 2: 0, 29: 0}, "VBX:CSPict", True, None)
chk("cspict border effect none",
    app7["border_effect"] == 0
    and app7["border_effect_name"] == "None"
    and app7["confidence"]["border_effect"] == "證實")
ctls = [{"class_name": "VBX:CSPict", "geometry": [0, 0, 336, 336],
         "appearance": app7, "caption": None}]
D._fp_render_evidence(ctls)
chk("cspict border band proven",
    ctls[0]["border_evidence"]["basis_band"]
    == "border_cspict_effect_stored_proven"
    and ctls[0]["border_evidence"]["confidence"] == "證實")
# VB4 font pid 表
chk("vb4 font pids", D._VB4_FONT_PIDS["Frame"] == {27}
    and D._VB4_FONT_PIDS["CheckBox"] == {32}
    and D._VB4_FONT_PIDS["OptionButton"] == {29})
# 假選單維持未解（不硬救）
m = G._fp_parse_menu_stream(bytes.fromhex("13ffff01310c"))
chk("menu ff bogus stays unknown",
    m["unknown_tail"] == "ffff01310c" and m["caption"] is None)
print("FAILURES", fails)
sys.exit(1 if fails else 0)
