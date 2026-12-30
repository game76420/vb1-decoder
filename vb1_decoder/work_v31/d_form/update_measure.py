#!/usr/bin/env python3
p='measure_v31.py'; s=open(p,encoding='utf-8').read()
def rep(old,new):
    global s
    assert s.count(old)==1, (s.count(old),old[:70])
    s=s.replace(old,new)
rep('''MIRROR_CONS = os.environ.get("MIRROR") in ("v26conservative",
                                           "v27conservative",
                                           "v28conservative",
                                           "v29conservative")''',
'''MIRROR_CONS = os.environ.get("MIRROR") in ("v26conservative",
                                           "v27conservative",
                                           "v28conservative",
                                           "v29conservative",
                                           "v30conservative")''')
rep('''NEW_BANDS = (NEW_BANDS_V27 | NEW_BANDS_V28 | NEW_BANDS_V29
             | NEW_BANDS_V30
             if os.environ.get("MIRROR") == "v26conservative"
             else NEW_BANDS_V28 | NEW_BANDS_V29 | NEW_BANDS_V30
             if os.environ.get("MIRROR") == "v27conservative"
             else NEW_BANDS_V29 | NEW_BANDS_V30
             if os.environ.get("MIRROR") == "v28conservative"
             else NEW_BANDS_V30)''',
'''# v31D 新子帶: menu caption 缺存空 + color 固定 chrome/無顏色槽
# + border bevel 已存色 + z Image/透明 Label 子集。保守口徑
# MIRROR=v30conservative 排除本輪子帶與 v31 新證實 (ComboBox
# Text 缺存字型/MhInvisible 無邊框/SSRibbon AutoSize 漏讀/
# 新顏色槽/未知 prop 文法走完幾何, 各以欄位標記排除),
# 應重現 87.79%。兩口徑並列不擇高。
NEW_BANDS_V31 = {"menu_dropdown_caption_absent_empty_proven",
                 "color_fixed_chrome_system_proven",
                 "color_no_color_property_fixed_proven",
                 "border_bevel_colors_stored_proven",
                 "overlap_painted_subset_disjoint_v31_z_irrelevant"}
NEW_BANDS = (NEW_BANDS_V27 | NEW_BANDS_V28 | NEW_BANDS_V29
             | NEW_BANDS_V30 | NEW_BANDS_V31
             if os.environ.get("MIRROR") == "v26conservative"
             else NEW_BANDS_V28 | NEW_BANDS_V29 | NEW_BANDS_V30
             | NEW_BANDS_V31
             if os.environ.get("MIRROR") == "v27conservative"
             else NEW_BANDS_V29 | NEW_BANDS_V30 | NEW_BANDS_V31
             if os.environ.get("MIRROR") == "v28conservative"
             else NEW_BANDS_V30 | NEW_BANDS_V31
             if os.environ.get("MIRROR") == "v29conservative"
             else NEW_BANDS_V31)''')
# COLOR_USED additions
rep('''    "VBX:vsPrinter": ("back_color",),
}''',
'''    "VBX:vsPrinter": ("back_color",),
    # v31D MODEL 顏色槽 (GUI 實際套繪; 保守口徑排除)
    "VBX:Mh3dButn": ("back_color", "fore_color"),
    "VBX:MhCommand": ("back_color", "fore_color"),
    "VBX:StatusBar": ("back_color",),
    "VBX:MhState": ("back_color",),
    "VBX:Gauge": ("back_color", "fore_color"),
}
NEW_COLOR_CLASSES_V31 = {"VBX:Mh3dButn", "VBX:MhCommand",
                         "VBX:StatusBar", "VBX:MhState", "VBX:Gauge"}''')
# color_tiers conservative: new classes used=()
rep('''    used = COLOR_USED.get(cls, ())''',
'''    used = COLOR_USED.get(cls, ())
    if MIRROR_CONS and cls in NEW_COLOR_CLASSES_V31:
        used = ()  # v31D 新顏色槽, 保守口徑不計''')
# geom conservative: unknown prop grammar completion
rep('''    if conf == "證實" and MIRROR_CONS and \\
            "v30D" in (_gev.get("basis") or ""):
        return "inferred", "anchored_or_scan_inferred"''',
'''    if conf == "證實" and MIRROR_CONS and \\
            "v30D" in (_gev.get("basis") or ""):
        return "inferred", "anchored_or_scan_inferred"
    if conf == "證實" and MIRROR_CONS:
        # v31D 未知 prop 型別補齊後文法走完 (保守排除)
        _props = (ctl.get("appearance") or {}).get("props") or {}
        _cls = ctl.get("class_name")
        if ((_cls == "TextBox" and "42" in _props)
                or (_cls == "VBX:MMControl" and "19" in _props)
                or (_cls == "VScrollBar" and "19" in _props)):
            return "inferred", "anchored_or_scan_inferred"''')
# color_render band acceptance v31
rep('''                    if _rt == "inferred" and not MIRROR_V25 and \\
                            _cev.get("basis_band") in NEW_BANDS_V29 \\''',
'''                    if _rt == "inferred" and not MIRROR_V25 and \\
                            _cev.get("basis_band") in (
                                NEW_BANDS_V29 | NEW_BANDS_V31) \\''')
# font conservative ComboBox text absent
rep('''                    if geom and not _fd and not MIRROR_V25 and \\
                            _fev.get("basis_band") in (
                                NEW_BANDS_V28 | NEW_BANDS_V29
                                | NEW_BANDS_V30) \\
                            and not (MIRROR_CONS and
                                     _fev.get("basis_band")
                                     in NEW_BANDS):''',
'''                    if geom and not _fd and not MIRROR_V25 and \\
                            _fev.get("basis_band") in (
                                NEW_BANDS_V28 | NEW_BANDS_V29
                                | NEW_BANDS_V30) \\
                            and not (MIRROR_CONS and
                                     _fev.get("basis_band")
                                     in NEW_BANDS) \\
                            and not (MIRROR_CONS
                                     and cls == "ComboBox"
                                     and str(ctl.get("text_source"))
                                     .startswith(
                                         "text-absent-empty")):''')
# border band acceptance + MhInvisible conservative
rep('''                    elif geom and not MIRROR_V25 and \\
                            (ctl.get("border_evidence") or {}).get(
                                "basis_band") in (
                                NEW_BANDS_V29 | NEW_BANDS_V30) \\
                            and not (MIRROR_CONS and
                                     (ctl.get("border_evidence")
                                      or {}).get("basis_band")
                                     in NEW_BANDS):''',
'''                    elif geom and not MIRROR_V25 and \\
                            (ctl.get("border_evidence") or {}).get(
                                "basis_band") in (
                                NEW_BANDS_V29 | NEW_BANDS_V30
                                | NEW_BANDS_V31) \\
                            and not (MIRROR_CONS and
                                     (ctl.get("border_evidence")
                                      or {}).get("basis_band")
                                     in NEW_BANDS) \\
                            and not (MIRROR_CONS
                                     and cls == "VBX:MhInvisible"):''')
# ssribbon conservative flag
rep('''                    elif owner == "VBX:SSRibbon":
                        if pic.get("_ssribbon_autosize") in (0, 1, 2) and \\
                                not MIRROR_V25 and not (
                                    MIRROR_CONS and
                                    "ssribbon_autosize_stored_proven"
                                    in NEW_BANDS):''',
'''                    elif owner == "VBX:SSRibbon":
                        if pic.get("_ssribbon_autosize") in (0, 1, 2) and \\
                                not MIRROR_V25 and not (
                                    MIRROR_CONS and
                                    "ssribbon_autosize_stored_proven"
                                    in NEW_BANDS) and not (
                                    MIRROR_CONS
                                    and pic.get("_ssribbon_v31d")):''')
rep('''                        pic["_ssribbon_autosize"] = (
                            ctl.get("picture_mode") or {}).get(
                                "autosize")''',
'''                        pic["_ssribbon_autosize"] = (
                            ctl.get("picture_mode") or {}).get(
                                "autosize")
                        pic["_ssribbon_v31d"] = bool(
                            (ctl.get("picture_mode") or {}).get(
                                "autosize_v31d"))''')
open(p,'w',encoding='utf-8').write(s)
print("measure updated")
