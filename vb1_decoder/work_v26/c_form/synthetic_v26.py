#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v26 C 合成驗證：caption absent-empty/font_default/Image 透明/
固定 chrome/Font3D-Flood 欄位/z-order 無重疊/menu 證據/mnemonic。
用法 synthetic_v26.py <pkg_dir>。不執行樣本。"""
import os, sys
sys.path.insert(0, os.path.abspath(sys.argv[1]))
import vb1_gui as G  # noqa: E402
import vb1_decoder as D  # noqa: E402

fails = []
def check(name, cond):
    print(("PASS" if cond else "FAIL"), name)
    if not cond:
        fails.append(name)

# Label 串流: class 0x0c? 用 _fp_appearance 直接驗欄位
# 以真實串流構造：Label prop0 caption 缺席需文法走完；
# 用既有 _fp_parse_props 型別：幾何 geom8 pid4? Label 幾何 pid
# 見型別表；此處只驗 appearance 欄位與證據函數，不造假串流。
app = G._fp_appearance(b"\x0c", "Label")
check("appearance keys", "font_default" in app
      and "transparent_proven" in app
      and "fixed_chrome_proven" in app)
app_img = G._fp_appearance(b"", "Image")
check("image transparent flag type",
      isinstance(app_img.get("transparent_proven"), bool))
app_cmd = G._fp_appearance(b"", "CommandButton")
check("fixed chrome flag type",
      isinstance(app_cmd.get("fixed_chrome_proven"), bool))
# VBX extra 表存在且兩檔同步
check("vbx extra map sync",
      G._FP_VBX_EXTRA_MAP == D._FP_VBX_EXTRA_MAP
      and G._FP_FIXED_CHROME == D._FP_FIXED_CHROME)
check("font3d pid", G._FP_VBX_EXTRA_MAP["VBX:SSPanel"]["font3d"]
      == (35, 0))
check("flood pid", G._FP_VBX_EXTRA_MAP["VBX:SSPanel"]["flood_type"]
      == (30, 0))
# mnemonic
check("mnemonic &F", G.Vb1GuiApp._mnemonic("&File") == ("File", 0))
check("mnemonic &&", G.Vb1GuiApp._mnemonic("A&&B") == ("A&B", None))
check("mnemonic mid", G.Vb1GuiApp._mnemonic("Save &As")
      == ("Save As", 5))
check("mnemonic none", G.Vb1GuiApp._mnemonic("Open") == ("Open", None))
# z-order: 兩不重疊 + 一重疊
ctls = [
    {"name": "A", "class_name": "Label", "geometry": [0, 0, 100, 100],
     "geometry_abs": [0, 0, 100, 100], "appearance": {"visible": True}},
    {"name": "B", "class_name": "Label",
     "geometry": [500, 500, 100, 100],
     "geometry_abs": [500, 500, 100, 100],
     "appearance": {"visible": True}},
    {"name": "C", "class_name": "Label", "geometry": [50, 50, 100, 100],
     "geometry_abs": [50, 50, 100, 100],
     "appearance": {"visible": True}},
]
G._fp_zorder_evidence(ctls)
check("z no-overlap proven",
      ctls[1]["zorder_evidence"]["confidence"] == "證實"
      and ctls[1]["zorder_evidence"]["basis_band"]
      == "no_overlap_z_irrelevant")
check("z overlap inferred",
      ctls[0]["zorder_evidence"]["confidence"] == "推定"
      and ctls[2]["zorder_evidence"]["confidence"] == "推定")
# caption absent-empty: 用 HANGEM 真樣本靜態解析一表單
ROOT = os.path.abspath(os.path.join(os.path.dirname(
    os.path.abspath(__file__)), "..", ".."))
exe = os.path.join(ROOT, "work_v6/samples/vb2/hangem/HANGEM.EXE")
rep = G.decode_file(exe, os.path.join(
    ROOT, "work_v6/runtime/VBRUN200.DLL"))
forms = G.form_preview_data(rep, exe)
absent = [c for f in forms for c in f["controls"]
          if "absent-empty-proven" in (c.get("caption_source") or "")]
check("hangem caption absent-empty proven exists", len(absent) > 0)
check("hangem absent caption is empty",
      all(c.get("caption") == "" for c in absent))
check("hangem absent confidence",
      all(c.get("caption_confidence") == "預設證實" for c in absent))
print("absent examples", [(c["name"], c["class_name"])
                          for c in absent[:8]])
menus = [c for f in forms for c in f["controls"]
         if c.get("class_name") == "Menu"]
check("menu evidence present",
      all("menu_evidence" in c for c in menus) if menus else True)
print("menus", len(menus), "bar proven",
      sum(1 for c in menus
          if (c.get("menu_evidence") or {}).get("confidence")
          == "證實"))
print("FAILURES", fails)
sys.exit(1 if fails else 0)
