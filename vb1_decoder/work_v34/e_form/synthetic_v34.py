#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v34E 合成測試：文法補齊真串流、ControlBox 欄位、z 同色平塗
（含排除例）、GUI magic 原始碼檢查。樣本只靜態讀 hex，不執行。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "pkg_after"))
import vb1_decoder as D
import vb1_gui as G

PASS = FAIL = 0
def chk(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
        print("PASS", name)
    else:
        FAIL += 1
        print("FAIL", name)

# 真串流（probe7 擷取，Infothek/BubbleChart 0x80 型表單）
TB41 = bytes.fromhex(
    "02ff011300040c128214f00c20010900121300290b44617461636f6e74726f"
    "6cff110000000000006929a129d9290000000000000000112a0000492a0000"
    "000000000000")
CB23 = bytes.fromhex(
    "05ff000c537465702d62792d5374657003c0c0c000054416e001fb043b010c0d4d532053616e7320536572696600000441e01208001700ff0ba1070000000000000000000000000000000000000000")
for mod, label in ((D, "decoder"), (G, "gui")):
    info = mod._fp_parse_control_stream(TB41, None)
    app = info.get("appearance") or {}
    chk(f"{label} TextBox41 DataSource str parse_ok",
        app.get("parse_ok") and app["props"].get("41") == "Datacontrol")
    info = mod._fp_parse_control_stream(CB23, None)
    app = info.get("appearance") or {}
    chk(f"{label} CheckBox23 TabStop bool parse_ok",
        app.get("parse_ok") and app["props"].get("23") == 0)
    chk(f"{label} type table FileListBox16/GRAPH51",
        mod._FP_PROP_TYPES.get(("FileListBox", 16)) == "bool"
        and mod._FP_PROP_TYPES.get(("VBX:GRAPH", 51)) == "u8")

# Form ControlBox 欄位：構造 head 串流（caption ff00 + geom +
# prop40=0 + prop34=1），以 _fp_appearance 解析
def form_stream(props_bytes):
    # ff00 caption 空、prop5 geom16、其餘 props、ff00 尾
    import struct
    s = b"\xff\x00\x00" + b"\x05" + struct.pack("<4i", 0, 0, 6000, 4000)
    return s + props_bytes + b"\xff\x00"
for mod, label in ((D, "decoder"), (G, "gui")):
    app = mod._fp_appearance(form_stream(b"\x22\x01\x28\x00"), "Form")
    chk(f"{label} Form control_box False 證實",
        app.get("control_box") is False
        and app["confidence"].get("control_box") == "證實")
    app = mod._fp_appearance(form_stream(b"\x22\x01"), "Form")
    chk(f"{label} Form control_box 缺存 None 未解（不假設）",
        app.get("control_box") is None
        and app["confidence"].get("control_box") == "未解")

# z 同色平塗
def flat_label(name, geom, color="#c0c0c0", caption="",
               back_style=None, border=0):
    return {"name": name, "class_name": "Label", "geometry": geom,
            "geometry_abs": geom, "caption": caption,
            "caption_confidence": "證實", "parent_pos": None,
            "appearance": {
                "parse_ok": True, "visible": True,
                "back_color": color, "back_color_default": None,
                "back_style": back_style,
                "back_style_default": 1 if back_style is None else None,
                "border_style": border, "border_style_default": None,
                "confidence": {"back_color": "證實",
                               "back_style": "預設證實"
                               if back_style is None else "證實",
                               "border_style": "證實"}}}
for mod, label in ((D, "decoder"), (G, "gui")):
    ctls = [flat_label("A", [0, 0, 2000, 1000]),
            flat_label("B", [1000, 0, 2000, 1000])]
    mod._fp_zorder_evidence(ctls)
    chk(f"{label} z flat same color proven",
        all(c["zorder_evidence"]["basis_band"]
            == "overlap_flat_same_color_z_irrelevant" for c in ctls))
    ctls = [flat_label("A", [0, 0, 2000, 1000]),
            flat_label("B", [1000, 0, 2000, 1000], color="#ffffff")]
    mod._fp_zorder_evidence(ctls)
    chk(f"{label} z flat diff color excluded",
        all(c["zorder_evidence"]["confidence"] == "推定"
            for c in ctls))
    ctls = [flat_label("A", [0, 0, 2000, 1000], caption="Hi"),
            flat_label("B", [1000, 0, 2000, 1000])]
    mod._fp_zorder_evidence(ctls)
    chk(f"{label} z flat caption excluded",
        all(c["zorder_evidence"]["confidence"] == "推定"
            for c in ctls))
    ctls = [flat_label("A", [0, 0, 2000, 1000], back_style=0),
            flat_label("B", [1000, 0, 2000, 1000])]
    mod._fp_zorder_evidence(ctls)
    chk(f"{label} z transparent label not flat band",
        ctls[0]["zorder_evidence"]["basis_band"]
        != "overlap_flat_same_color_z_irrelevant")

# GUI magic 0x80 原始碼檢查
src = open(os.path.join(HERE, "pkg_after", "vb1_gui.py"),
           encoding="utf-8").read()
chk("gui magic accepts 0x00/0x80",
    "blob[3] in (0x00, 0x80)" in src)
chk("gui icon skip control_box",
    "_icon_off" in src)

print(f"synthetic: {PASS} PASS / {FAIL} FAIL")
sys.exit(1 if FAIL else 0)
