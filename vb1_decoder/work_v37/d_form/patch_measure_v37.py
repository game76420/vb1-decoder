#!/usr/bin/env python3
# v37 measure 保守口徑更新 (一次性編輯 measure_v37.py)
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "measure_v37.py")
s = open(p, encoding="utf-8").read()
EDITS = [
    ('''CONS_V36 = os.environ.get("MIRROR") == "v35conservative"''',
     '''CONS_V36 = os.environ.get("MIRROR") == "v35conservative"
# v37D 新子帶: z 組合子集/平塗 + 字型同色 + vsInForm 邊框。
# 保守口徑 MIRROR=v36conservative 排除本輪子帶與文法補齊
# 連帶 (MhInput/Mh3dCalendar/IndexTab/vsPrinter/vsInForm/
# VBMsg/TextBox42), 應重現 88.90%。兩口徑並列不擇高。
NEW_BANDS_V37 = {"overlap_v37_z_irrelevant",
                 "font_same_color_invisible_proven",
                 "border_vsinform_frame_stored_proven"}
CONS_V37 = os.environ.get("MIRROR") == "v36conservative"
V37_GRAMMAR_CLASSES = {"VBX:MhInput", "VBX:Mh3dCalendar",
                       "VBX:VideoSoftIndexTab", "VBX:vsPrinter",
                       "VBX:vsInForm", "VBX:VBMsg"}
def _v37_grammar_ctl(ctl):
    _p = (ctl.get("appearance") or {}).get("props") or {}
    _c = ctl.get("class_name")
    return (_c in V37_GRAMMAR_CLASSES
            or (_c == "TextBox" and "42" in _p))'''),
    # geom_tier 保守排除
    ('''    if conf == "證實" and CONS_V36 and _v36_grammar_ctl(ctl):
        return "inferred", "anchored_or_scan_inferred"''',
     '''    if conf == "證實" and CONS_V36 and _v36_grammar_ctl(ctl):
        return "inferred", "anchored_or_scan_inferred"
    if conf == "證實" and CONS_V37 and _v37_grammar_ctl(ctl):
        return "inferred", "anchored_or_scan_inferred"'''),
    # color 保守排除 (文法連帶證實 -> 推定)
    ('''                    elif CONS_V36 and _rt == "proven" and cls in (
                            "VBX:MhTool", "VBX:Mh3dCalendar",
                            "VBX:GRAPH"):''',
     '''                    elif CONS_V37 and _rt == "proven" and \\
                            _v37_grammar_ctl(ctl):
                        M["color_render"].add(
                            "inferred", "approx_hardcoded_palette")
                    elif CONS_V36 and _rt == "proven" and cls in (
                            "VBX:MhTool", "VBX:Mh3dCalendar",
                            "VBX:GRAPH"):'''),
    # font: 新子帶接入 + 保守排除
    ('''                            _fev.get("basis_band") in (
                                NEW_BANDS_V28 | NEW_BANDS_V29
                                | NEW_BANDS_V30 | NEW_BANDS_V32) \\''',
     '''                            _fev.get("basis_band") in (
                                NEW_BANDS_V28 | NEW_BANDS_V29
                                | NEW_BANDS_V30 | NEW_BANDS_V32
                                | NEW_BANDS_V37) \\
                            and not (CONS_V37 and _fev.get(
                                "basis_band") in NEW_BANDS_V37) \\'''),
    ('''                    elif geom and _fd and _fconf == "證實" and not MIRROR_V25 \\
                            and not (CONS_V34 and _v34_grammar_ctl(ctl)) \\
                            and not (CONS_V36 and cls in (
                                "VBX:Mh3dCalendar", "VBX:vsPrinter",
                                "VBX:VideoSoftIndexTab")):''',
     '''                    elif geom and _fd and _fconf == "證實" and not MIRROR_V25 \\
                            and not (CONS_V34 and _v34_grammar_ctl(ctl)) \\
                            and not (CONS_V37 and _v37_grammar_ctl(ctl)) \\
                            and not (CONS_V36 and cls in (
                                "VBX:Mh3dCalendar", "VBX:vsPrinter",
                                "VBX:VideoSoftIndexTab")):'''),
    # border: 新子帶接入 + 保守排除文法連帶
    ('''                    elif CONS_V36 and cls in (
                            "VBX:MhTool", "VBX:Mh3dCalendar"):''',
     '''                    elif CONS_V37 and _v37_grammar_ctl(ctl):
                        M["border_render"].add(
                            "inferred", "approx_hardcoded_per_class")
                    elif CONS_V36 and cls in (
                            "VBX:MhTool", "VBX:Mh3dCalendar"):'''),
    ('''                            (ctl.get("border_evidence") or {}).get(
                                "basis_band") in (
                                NEW_BANDS_V29 | NEW_BANDS_V30
                                | NEW_BANDS_V31) \\''',
     '''                            (ctl.get("border_evidence") or {}).get(
                                "basis_band") in (
                                NEW_BANDS_V29 | NEW_BANDS_V30
                                | NEW_BANDS_V31 | NEW_BANDS_V37) \\
                            and not (CONS_V37 and (ctl.get(
                                "border_evidence") or {}).get(
                                "basis_band") in NEW_BANDS_V37) \\'''),
    # z 保守排除
    ('''                            and not (CONS_V36 and (_zev.get("basis_band") in NEW_BANDS_V36 or (_v36_grammar_ctl(ctl) and _zev.get("basis_band") == "ancestor_descendant_z_proven"))) \\''',
     '''                            and not (CONS_V36 and (_zev.get("basis_band") in NEW_BANDS_V36 or (_v36_grammar_ctl(ctl) and _zev.get("basis_band") == "ancestor_descendant_z_proven"))) \\
                            and not (CONS_V37 and (_zev.get("basis_band") in NEW_BANDS_V37 or (_v37_grammar_ctl(ctl) and _zev.get("basis_band") == "ancestor_descendant_z_proven"))) \\'''),
]
for old, new in EDITS:
    assert s.count(old) == 1, (old[:70], s.count(old))
    s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("measure edits", len(EDITS), "ok")
