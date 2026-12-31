#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D measure 鏡像更新 + 保守口徑 v37conservative。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "measure_v38.py")
src = open(path, encoding="utf-8").read()
EDITS = [
    # CONS_V38 定義
    ("""CONS_V37 = os.environ.get("MIRROR") == "v36conservative\"""",
     """CONS_V37 = os.environ.get("MIRROR") == "v36conservative"
# v38D 保守口徑 MIRROR=v37conservative: 排除 v38 文法補齊/
# 誤型修正連帶 (CurTimeCtl/MhInput28/vsPrinter/MhSpread/
# MHChart/MhTool picarr/VBMsg fixed510/Form scale 區塊/
# IndexTab BorderWidth/MhTool+Mh3dCalendar 邊框鏡像補列),
# 應重現修前基線 88.92% pooled 71590/81147。兩口徑並列不擇高。
CONS_V38 = os.environ.get("MIRROR") == "v37conservative"
V38_GRAMMAR_CLASSES = {"VBX:CurTimeCtl", "VBX:MhInput",
                       "VBX:MhSpread", "VBX:MHChart",
                       "VBX:MhTool", "VBX:VBMsg",
                       "VBX:VideoSoftAwk"}
def _v38_grammar_ctl(ctl):
    return ctl.get("class_name") in V38_GRAMMAR_CLASSES
def _v38_form_scale(form_app):
    _p = (form_app or {}).get("props") or {}
    return isinstance(_p.get("25"), list)"""),
    # COLOR_USED 新類別
    ("""    "VBX:SSMenu": ("fore_color",),
    "VBX:ClfFld100": ("back_color",),
}""",
     """    "VBX:SSMenu": ("fore_color",),
    "VBX:ClfFld100": ("back_color",),
    # v38D MODEL 顏色槽 (保守口徑排除)
    "VBX:CurTimeCtl": ("back_color", "fore_color"),
    "VBX:MhInput": ("back_color", "fore_color"),
    "VBX:MhSpread": ("back_color", "fore_color"),
    "VBX:MHChart": ("back_color", "fore_color"),
}"""),
    # BEVEL_FIELDS IndexTab
    ("""    "VBX:SSMenu": ("bevel_topmenu", "bevel_dropdown"),
}""",
     """    "VBX:SSMenu": ("bevel_topmenu", "bevel_dropdown"),
    # v38D IndexTab BorderWidth47 (保守口徑排除)
    "VBX:VideoSoftIndexTab": ("border_width",),
}"""),
    # BORDER_STYLE_CLASSES 新類別
    ("""                        "VBX:SSDir", "VBX:SSFile",
                        "VBX:MhFileList", "VBX:csPicture")""",
     """                        "VBX:SSDir", "VBX:SSFile",
                        "VBX:MhFileList", "VBX:csPicture",
                        # v38D MODEL Border 槽 + 鏡像補列
                        "VBX:CurTimeCtl", "VBX:MhSpread",
                        "VBX:MHChart", "VBX:MhTool",
                        "VBX:Mh3dCalendar")"""),
    # geom_tier 保守排除 (vsPrinter 修前已證實不排除)
    ("""    if conf == "證實" and CONS_V37 and _v37_grammar_ctl(ctl):
        return "inferred", "anchored_or_scan_inferred\"""",
     """    if conf == "證實" and CONS_V37 and _v37_grammar_ctl(ctl):
        return "inferred", "anchored_or_scan_inferred"
    if conf == "證實" and CONS_V38 and _v38_grammar_ctl(ctl):
        return "inferred", "anchored_or_scan_inferred\""""),
]
for i, (old, new) in enumerate(EDITS):
    if src.count(old) != 1:
        print("edit", i, "count", src.count(old)); sys.exit(1)
    src = src.replace(old, new)
open(path, "w", encoding="utf-8").write(src)
print("measure part1 ok")
