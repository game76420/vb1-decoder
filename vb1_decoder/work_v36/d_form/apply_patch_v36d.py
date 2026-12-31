#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第三十六輪 D 路 patch 套用器: 表單九維度。
用法: apply_patch_v36d.py <src_dir> <dst_dir>
src_dir 含 vb1_decoder.py / vb1_gui.py (v35 主程式), 輸出到 dst_dir。
全部改動在共用 _fp_ 段, 兩支同步套用; 每處錨點須恰出現一次。
樣本/runtime/VBX 只靜態分析, 本腳本不執行樣本。"""
import os, shutil, sys

EDITS = []

def edit(old, new, files=("vb1_decoder.py", "vb1_gui.py")):
    EDITS.append((old, new, files))

# ---- 1. 文法補齊 (MODEL pprops 靜態解析, probe10/11) ----
edit('''_fp_pt(["VBX:GRAPH"], [81], "u16arr")''',
'''_fp_pt(["VBX:GRAPH"], [81], "u16arr")
# 第三十六輪 D：長尾 VBX 幾何/文法補齊（隨包 VBX MODEL pprops
# 靜態解析，work_v36/d_form/probe10.log；樣本/VBX 只靜態不執行）。
# MhTool geom3=common-6（LABSTAT1/MHAD200 MODEL，Typefacial 2 例
# 舊 unknown prop3 幾何純掃描推定）、Rows15/Cols16、BorderColor22、
# ToolboxStyle23、ToolWidth28/ToolHeight29、BackColor40=common-4、
# FillColor41、MDI42/Min43/Max44/ControlBox45、WindowState46、
# BorderStyle47、Caption48、Icon49。
_fp_pt(["VBX:MhTool"], [3], "geom8")
_fp_pt(["VBX:MhTool"], [12, 15, 16, 28, 29], "u16")
_fp_pt(["VBX:MhTool"], [22, 40, 41], "color")
_fp_pt(["VBX:MhTool"], [19, 23, 46, 47], "u8")
_fp_pt(["VBX:MhTool"], [13, 31, 42, 43, 44, 45], "bool")
_fp_pt(["VBX:MhTool"], [48], "str")
_fp_pt(["VBX:MhTool"], [32, 33, 34, 49], "pic")
# VBMsg geom2=common-6（VBMSG.VBX MODEL，PrintSwitch 1 例）。
_fp_pt(["VBX:VBMsg"], [2], "geom8")
_fp_pt(["VBX:VBMsg"], [9], "u8")  # (About)
_fp_pt(["VBX:VBMsg"], [11], "str")  # MessageTypes
_fp_pt(["VBX:VBMsg"], [12], "u16arr")  # MessageList
_fp_pt(["VBX:VBMsg"], [21, 22, 23], "i32")  # wParam/lParam
# VideoSoftIndexTab geom2=common-6、Caption12（GS.VBX MODEL，
# QDialer 1 例；Back/ForeColor25/26、Font13 既有）。
_fp_pt(["VBX:VideoSoftIndexTab"], [2], "geom8")
_fp_pt(["VBX:VideoSoftIndexTab"], [11, 12], "str")  # Tag/Caption
_fp_pt(["VBX:VideoSoftIndexTab"], [27, 28], "color")  # Front/BackTabColor
_fp_pt(["VBX:VideoSoftIndexTab"], [29, 30, 31], "u16")  # Num/Curr/FirstTab
_fp_pt(["VBX:VideoSoftIndexTab"], [32, 33, 34, 35], "u8")  # Style/Position/AutoSwitch/AutoScroll
_fp_pt(["VBX:VideoSoftIndexTab"], [44], "u16")  # TabsPerPage
_fp_pt(["VBX:VideoSoftIndexTab"], [47, 52], "color")  # TabOutline/TabColor
# vsPrinter geom5=common-6（GSV.VBX MODEL，QDialer 1 例；
# BorderStyle2/BackColor3 既有，FontName14 型別未定案不補）。
_fp_pt(["VBX:vsPrinter"], [5], "geom8")
_fp_pt(["VBX:vsPrinter"], [14, 19], "font")  # FontName/HdrFontName
_fp_pt(["VBX:vsPrinter"], [27, 28, 30, 33], "str")  # AbortCaption/FileName/Text/TableSep
_fp_pt(["VBX:vsPrinter"], [39], "u8")  # Columns
_fp_pt(["VBX:vsPrinter"], [40, 41], "u8")  # Page/TableBorder
_fp_pt(["VBX:vsPrinter"], [89], "u8")  # BrushStyle
_fp_pt(["VBX:vsPrinter"], [67], "u16")  # DPI
# Mh3dCalendar geom15=common-6、BackColor2=common-4、Caption3、
# FontName9、ForeColor13=common-5、BorderColor27/BorderStyle28/
# FillColor29/LightColor30/ShadowColor31/TextColor32
# （MHGCAL.VBX MODEL，VES 1 例舊 unknown prop15 無幾何）。
_fp_pt(["VBX:Mh3dCalendar"], [15], "geom8")
_fp_pt(["VBX:Mh3dCalendar"], [2, 13, 27, 29, 31, 32, 33], "color")
_fp_pt(["VBX:Mh3dCalendar"], [3], "str")
_fp_pt(["VBX:Mh3dCalendar"], [9], "font")
_fp_pt(["VBX:Mh3dCalendar"], [28], "u8")
_fp_pt(["VBX:Mh3dCalendar"], [18], "u16")  # TabIndex
_fp_pt(["VBX:Mh3dCalendar"], [19, 24], "bool")  # TabStop/AutoSize
_fp_pt(["VBX:Mh3dCalendar"], [25], "u16")  # BevelSize
_fp_pt(["VBX:Mh3dCalendar"], [26, 30, 37], "u8")  # BevelStyle/FontStyle/BevelStyleDate
# MhInvisible 幾何 pid 定案：MHIV200.VBX MODEL pprops
# [Name,Index,Enabled,common-26,common-21(Parent),common-6(Left),
# common-7,common-8,common-9,...]，幾何槽唯一 pid5；舊表 pid4
# 誤列 geom8 形成雙 pid 歧義（ICICLE 1 例錨定同意仍計推定）。
_FP_PROP_TYPES[("VBX:MhInvisible", 4)] = "u16"
# vsInForm OnTop16、FrameWidth28=u16、FrameColor29/
# FrameColorInactive30=color（GSV.VBX MODEL；舊 28/29/30 i32
# 誤型使 QDialer 6 例串流在 0xc0 色位元組錯位 unknown prop192，
# 28 值 0x0c00+29 marker+0xc0c0c0 色整鏈吻合）。
_fp_pt(["VBX:vsInForm"], [16], "u8")
_fp_pt(["VBX:vsInForm"], [28], "u16")
_fp_pt(["VBX:vsInForm"], [29, 30], "color")
_fp_pt(["VBX:vsInForm"], [31, 32, 33, 34], "i32")  # Min/Max W/H
_fp_pt(["VBX:vsInForm"], [40], "bool")  # CapMultiLine
_fp_pt(["VBX:vsInForm"], [41, 42], "u8")  # CapStyle/CapAlign
_fp_pt(["VBX:vsInForm"], [43, 44], "color")  # CapColor/Inactive
_fp_pt(["VBX:vsInForm"], [45, 46], "str")  # ButtonsLeft/Right
_fp_pt(["VBX:vsInForm"], [47, 48, 49, 50, 51, 52], "pic")
# CSFORM/CSPict Left/Top 槽 common-37/38 i32（CSFORM.VBX/
# CSPICT.VBX MODEL；CSFORM 另 Width common-39、LockIcon6/
# AcceptFiles7/ScrollBars8、HLargeChange9..FormHeight19 i32、
# DropFile20 str、BitmapHeight21/BitmapWidth22、CustomCursor24/
# ControlCursor25/FormCursor26 pic、MainForm27/SystemModal29
# bool；CSPict AcceptFiles6/ScrollBars7、HLargeChange8..
# VirtualHeight15 i32、DropFile19 str、BitmapHeight20/
# BitmapWidth21、BorderEffect29）。
_fp_pt(["VBX:CSFORM"], [1, 2, 3], "i32")
_fp_pt(["VBX:CSFORM"], [6, 7, 8], "u8")
_fp_pt(["VBX:CSFORM"], list(range(9, 17)), "i32")  # Single 位元組以 i32 走鏈
_fp_pt(["VBX:CSFORM"], [17, 18, 19, 21, 22], "i32")
_fp_pt(["VBX:CSFORM"], [20], "str")
_fp_pt(["VBX:CSFORM"], [24, 25, 26], "pic")
_fp_pt(["VBX:CSFORM"], [27, 29], "bool")
_fp_pt(["VBX:CSPict"], [1, 2], "i32")
_fp_pt(["VBX:CSPict"], [6, 7, 29], "u8")
_fp_pt(["VBX:CSPict"], list(range(8, 17)), "i32")  # Single 位元組以 i32 走鏈
_fp_pt(["VBX:CSPict"], [20, 21], "i32")
_fp_pt(["VBX:CSPict"], [19], "str")
_fp_pt(["VBX:CSPict"], [23, 24, 25], "pic")
# Form32 AutoRedraw=bool（runtime Form propmap 序號，
# LottoWin Form1 舊 unknown prop32 表單外觀未走完）。
_fp_pt(["Form"], [32], "bool")
# GRAPH Background36=color（GRAPH.VBX MODEL 名表；51 Foreground
# 與 v34 定案 (Help)=u8 衝突，實測改 color 使 Graphcontrol
# 整鏈中斷，維持 u8 不改；缺存預設未定案不入預設表）。
_fp_pt(["VBX:GRAPH"], [36], "color")''')

# ---- 2. 顏色對映 ----
edit('''                    # 第三十五輪 D：Data BackColor28 (propmap)
                    "Data": 28}, "證實"),''',
'''                    # 第三十五輪 D：Data BackColor28 (propmap)
                    "Data": 28,
                    # 第三十六輪 D：MODEL BackColor/Background 槽
                    "VBX:MhTool": 40, "VBX:Mh3dCalendar": 2,
                    "VBX:GRAPH": 36}, "證實"),''')
edit('''                    # 第三十五輪 D：Data ForeColor29 (propmap)
                    "Data": 29}, "證實"),''',
'''                    # 第三十五輪 D：Data ForeColor29 (propmap)
                    "Data": 29,
                    # 第三十六輪 D：MODEL ForeColor 槽
                    "VBX:Mh3dCalendar": 13}, "證實"),''')

# ---- 3. 邊框對映 (預設未定案, 只指派已存槽) ----
edit('''    "VBX:MhFileList": (40, "證實"), "VBX:csPicture": (21, "證實"),
}''',
'''    "VBX:MhFileList": (40, "證實"), "VBX:csPicture": (21, "證實"),
    # 第三十六輪 D：MODEL BorderStyle 槽（PROPINFO 預設未定案，
    # 不入 _FP_BORDER_DEFAULT，缺存維持未解不灌分）
    "VBX:MhTool": (47, "證實"), "VBX:Mh3dCalendar": (28, "證實"),
}''')

# ---- 4. 字型槽 Mh3dCalendar9 ----
edit('''"VBX:SSMenu": 4''',
'''"VBX:SSMenu": 4, "VBX:Mh3dCalendar": 9, "VBX:vsPrinter": 14''')

# ---- 5. caption 槽 ----
edit('''                # 第三十五輪 D：Data Caption25 (propmap)
                "Data": 25}.get(out["class_name"])''',
'''                # 第三十五輪 D：Data Caption25 (propmap)
                "Data": 25,
                # 第三十六輪 D：MODEL Caption 槽
                "VBX:MhTool": 48, "VBX:Mh3dCalendar": 3,
                "VBX:VideoSoftIndexTab": 12}.get(out["class_name"])''')

# ---- 6. z: subset 擴充 (裁切/對齊/橢圓角) ----
edit('''def _fp_painted_subset_disjoint(ctl, other, inter):''',
'''def _fp_painted_subset_disjoint(ctl, other, inter,
                                form_geom=None, controls=None):''')
edit('''            if _fp_seg_rect_dist(_p, _q, _rg) > _bw:
                return True
    return False''',
'''            if _fp_seg_rect_dist(_p, _q, _rg) > _bw:
                return True
    # 第三十六輪 D：裁切不交（回 4 標 v36 新子集，保守口徑
    # 排除）。重疊區全在表單 client 外（form_geom 寬高）或
    # 全在任一控制項父容器矩形外者，該區像素被裁切不繪，
    # z 無效應。父矩形以 geometry_abs 為準；任一資料缺席
    # 不入帶。
    if form_geom and len(form_geom) >= 4 and (
            inter[0] >= form_geom[2] or inter[1] >= form_geom[3]
            or inter[0] + inter[2] <= 0
            or inter[1] + inter[3] <= 0):
        return 4
    if controls:
        for _x in (ctl, other):
            _p = _x.get("parent_pos")
            if _p is not None and 0 <= _p < len(controls):
                _pg = controls[_p].get("geometry_abs") or \\
                    controls[_p].get("geometry")
                if _pg and (inter[0] >= _pg[0] + _pg[2]
                            or inter[1] >= _pg[1] + _pg[3]
                            or inter[0] + inter[2] <= _pg[0]
                            or inter[1] + inter[3] <= _pg[1]):
                    return 4
    # 第三十六輪 D：透明 Label 對齊水平界（回 4）。已存字型
    # 證實、單行、WordWrap=False 證實/預設證實、Alignment
    # 證實/預設證實時，字形水平範圍以 1.2em/字元保守上界
    # （& 加速鍵不計）；重疊區全在對齊反側界外者不交。
    for _lab in (ctl, other):
        if _lab.get("class_name") != "Label":
            continue
        _lapp = _lab.get("appearance") or {}
        _lconf = _lapp.get("confidence") or {}
        _lg = _lab.get("geometry_abs") or _lab.get("geometry")
        _cap = _lab.get("caption") or ""
        _font = _lapp.get("font") or {}
        _bs = _lapp.get("border_style")
        if _bs is None:
            _bs = _lapp.get("border_style_default")
        _align = _lapp.get("alignment")
        if _align is None:
            _align = _lapp.get("alignment_default")
        if not (_lg and _cap and "\\n" not in _cap
                and _lapp.get("back_style") == 0
                and _lconf.get("back_style") == "證實"
                and _bs == 0
                and _lconf.get("border_style") in ("證實", "預設證實")
                and _font.get("size")
                and _lconf.get("font") == "證實"
                and _lapp.get("word_wrap") is False
                and _lconf.get("word_wrap") in ("證實", "預設證實")
                and _lconf.get("alignment") in ("證實", "預設證實")):
            continue
        _tw = int(len(_cap.replace("&", "", 1))
                  * _font["size"] * 20 * 1.2 + 0.999)
        if _align == 0 and inter[0] >= _lg[0] + _tw:
            return 4
        if _align == 1 and inter[0] + inter[2] <= _lg[0] + _lg[2] - _tw:
            return 4
        if _align == 2:
            _cx = _lg[0] + _lg[2] / 2
            if inter[0] + inter[2] <= _cx - _tw / 2 \\
                    or inter[0] >= _cx + _tw / 2:
                return 4
    # 第三十六輪 D：Shape 橢圓/圓透明填色角落不交（回 4）。
    # BackStyle 透明證實、FillStyle 非實心時僅繪橢圓框線；
    # 重疊區離中心最近點橢圓方程 >1.05（邊框寬餘裕）者
    # 全在橢圓外，不交。
    for _shp in (ctl, other):
        if _shp.get("class_name") != "Shape":
            continue
        _sapp = _shp.get("appearance") or {}
        _sconf = _sapp.get("confidence") or {}
        _sg = _shp.get("geometry_abs") or _shp.get("geometry")
        _back = _sapp.get("back_style")
        if _back is None:
            _back = _sapp.get("back_style_default")
        if not (_sg and _sapp.get("shape") in (2, 3) and _back == 0
                and _sconf.get("back_style") in ("證實", "預設證實")
                and _sapp.get("fill_style") != 0):
            continue
        _cx, _cy = _sg[0] + _sg[2] / 2, _sg[1] + _sg[3] / 2
        _rx, _ry = _sg[2] / 2, _sg[3] / 2
        if _rx <= 0 or _ry <= 0:
            continue
        _nx = min(max(_cx, inter[0]), inter[0] + inter[2])
        _ny = min(max(_cy, inter[1]), inter[1] + inter[3])
        if ((_nx - _cx) / _rx) ** 2 + ((_ny - _cy) / _ry) ** 2 > 1.05:
            return 4
    return False''')

# ---- 7. z: flat 擴充 (有字避字形帶 + Shape 橢圓實心) ----
edit('''def _fp_flat_paint_color_at(ctl, inter):''',
'''def _fp_flat_paint_color_at(ctl, inter, ext=False):''')
edit('''    if _cls == "CommandButton" and _cap_empty() \\
            and _app.get("back_color") \\
            and _conf.get("back_color") == "證實" and _inset(60) \\
            and not any(p.get("payload")
                        for p in ctl.get("pictures") or []):
        return _app["back_color"]
    return None''',
'''    if _cls == "CommandButton" and _cap_empty() \\
            and _app.get("back_color") \\
            and _conf.get("back_color") == "證實" and _inset(60) \\
            and not any(p.get("payload")
                        for p in ctl.get("pictures") or []):
        return _app["back_color"]
    if not ext:
        return None
    # 第三十六輪 D：有字控制項重疊區避開字形帶的平塗
    # （ext=True 才計，z 子帶分開標 v36，保守口徑排除）。
    # 已存字型證實、單行，字形帶高以 1.5em 保守上界
    # （同 v32 透明 Label 判準）；任一欄推定回 None。
    _cap = ctl.get("caption") or ""
    _font = _app.get("font") or {}
    _band = int(_font["size"] * 20 * 1.5 + 0.999) \\
        if _font.get("size") and _conf.get("font") == "證實" else None
    if _cls == "Label" and _cap and "\\n" not in _cap and _col_ok \\
            and _band and _app.get("word_wrap") is False \\
            and _conf.get("word_wrap") in ("證實", "預設證實"):
        _back = _app.get("back_style")
        if _back is None:
            _back = _app.get("back_style_default")
        if _back == 1 and _conf.get("back_style") in (
                "證實", "預設證實") and _bs in (0, 1) and _bs_ok \\
                and inter[1] >= _g[1] + _band \\
                and _inset(30 if _bs == 1 else 0):
            return _col
        return None
    if _cls in ("Frame", "VBX:SSPanel") and _cap and _col_ok \\
            and _band and inter[1] >= _g[1] + _band \\
            and _inset(120 if _cls == "Frame" else 90):
        return _col
    if _cls in ("CheckBox", "OptionButton") and _cap \\
            and "\\n" not in _cap and _col_ok and _band \\
            and inter[0] >= _g[0] + 270 \\
            and inter[1] >= _g[1] + _band:
        return _col
    if _cls == "TextBox" and ctl.get("text") and _col_ok \\
            and _band and _app.get("multi_line") is False \\
            and _conf.get("multi_line") in ("證實", "預設證實") \\
            and _bs in (0, 1) and _bs_ok \\
            and inter[1] >= _g[1] + _band \\
            and _inset(45 if _bs == 1 else 0):
        return _col
    if _cls == "CommandButton" and _cap and "\\n" not in _cap \\
            and _band and _app.get("back_color") \\
            and _conf.get("back_color") == "證實" and _inset(60) \\
            and not any(p.get("payload")
                        for p in ctl.get("pictures") or []):
        _cy = _g[1] + _g[3] / 2
        if inter[1] + inter[3] <= _cy - _band / 2 \\
                or inter[1] >= _cy + _band / 2:
            return _app["back_color"]
        return None
    if _cls == "Shape" and _app.get("shape") in (2, 3) \\
            and _app.get("fill_style") == 0:
        _fcol = _app.get("fill_color") or _app.get(
            "fill_color_default")
        if _fcol and _conf.get("fill_color") in ("證實", "預設證實"):
            _m = max(_app.get("border_width") or 1, 1) * 15 + 15
            _cx, _cy = _g[0] + _g[2] / 2, _g[1] + _g[3] / 2
            _rx, _ry = _g[2] / 2 - _m, _g[3] / 2 - _m
            if _rx > 0 and _ry > 0 and all(
                    ((x - _cx) / _rx) ** 2
                    + ((y - _cy) / _ry) ** 2 <= 1
                    for x in (inter[0], inter[0] + inter[2])
                    for y in (inter[1], inter[1] + inter[3])):
                return _fcol
        return None
    return None''')

# ---- 8. z evidence: form_geom 參數 + v36 子帶 ----
edit('''def _fp_zorder_evidence(controls):''',
'''def _fp_zorder_evidence(controls, form_geom=None):''')
edit('''                    or _fp_painted_subset_disjoint(
                        ctl, _o, _inter)
                    for _o, _inter in zip(_ovl_others,
                                          _ovl_inters)))''',
'''                    or _fp_painted_subset_disjoint(
                        ctl, _o, _inter, form_geom, controls)
                    for _o, _inter in zip(_ovl_others,
                                          _ovl_inters)))''')
edit('''        _z_subset_v32 = bool(
            _z_subset and any(
                _fp_painted_subset_disjoint(ctl, _o, _inter) == 3
                for _o, _inter in zip(_ovl_others, _ovl_inters)
                if not (_pos_of[id(_o)] in _anc[pos]
                        or pos in _anc[_pos_of[id(_o)]]
                        or _fp_draws_nothing_proven(_o))))''',
'''        _z_subset_v32 = bool(
            _z_subset and any(
                _fp_painted_subset_disjoint(
                    ctl, _o, _inter, form_geom, controls) == 3
                for _o, _inter in zip(_ovl_others, _ovl_inters)
                if not (_pos_of[id(_o)] in _anc[pos]
                        or pos in _anc[_pos_of[id(_o)]]
                        or _fp_draws_nothing_proven(_o))))
        # 第三十六輪 D：裁切/對齊/橢圓角子集（回 4）
        _z_subset_v36 = bool(
            _z_subset and any(
                _fp_painted_subset_disjoint(
                    ctl, _o, _inter, form_geom, controls) == 4
                for _o, _inter in zip(_ovl_others, _ovl_inters)
                if not (_pos_of[id(_o)] in _anc[pos]
                        or pos in _anc[_pos_of[id(_o)]]
                        or _fp_draws_nothing_proven(_o))))''')
# subset v31 呼叫同步參數 (避免 v36 規則誤標 v31)
edit('''        _z_subset_v31 = bool(
            _z_subset and any(
                _fp_painted_subset_disjoint(ctl, _o, _inter) == 2''',
'''        _z_subset_v31 = bool(
            _z_subset and any(
                _fp_painted_subset_disjoint(
                    ctl, _o, _inter, form_geom, controls) == 2''')
edit('''        _z_flat = bool(''',
'''        # 第三十六輪 D：有字避字形帶/橢圓實心平塗（ext）
        _z_flat_v36 = bool(
            geom and _clean(ctl) and _overlap_clean > 0
            and not _z_ancestor and not _z_nothing
            and not _z_subset and not _z_self_nothing
            and not _z_flat_at
            and all(_pos_of[id(_o)] in _anc[pos]
                    or pos in _anc[_pos_of[id(_o)]]
                    or _fp_draws_nothing_proven(_o)
                    or (_fp_flat_paint_color_at(ctl, _inter, True)
                        and _fp_flat_paint_color_at(
                            ctl, _inter, True)
                        == _fp_flat_paint_color_at(_o, _inter, True))
                    for _o, _inter in zip(_ovl_others,
                                          _ovl_inters)))
        _z_flat = bool(''')
edit('''        _z_proven = (_z_no_overlap or _z_ancestor or _z_notdrawn
                     or _z_nothing or _z_subset
                     or _z_self_nothing or _z_flat or _z_flat_at)''',
'''        _z_proven = (_z_no_overlap or _z_ancestor or _z_notdrawn
                     or _z_nothing or _z_subset
                     or _z_self_nothing or _z_flat or _z_flat_at
                     or _z_flat_v36)''')
edit('''                           else "overlap_flat_interior_"
                                "same_color_z_irrelevant"
                           if _z_flat_at''',
'''                           else "overlap_flat_interior_"
                                "same_color_z_irrelevant"
                           if _z_flat_at
                           else "overlap_flat_interior_v36_"
                                "same_color_z_irrelevant"
                           if _z_flat_v36
                           else "overlap_painted_subset_"
                                "disjoint_v36_z_irrelevant"
                           if _z_subset_v36''')
edit('''                      else "重疊對象繪製子集與重疊區不交"
                      "（Shape 透明框內/Line 線段不交），"
                      "z 對繪製結果無效應（第三十輪 D）"
                      if _z_subset''',
'''                      else "本體與重疊對象在重疊區皆證實單色"
                      "平塗且同色（有字避字形帶/橢圓實心），"
                      "z 對繪製結果無效應（第三十六輪 D）"
                      if _z_flat_v36
                      else "重疊對象繪製子集與重疊區不交"
                      "（裁切/透明 Label 對齊界/Shape 橢圓角），"
                      "z 對繪製結果無效應（第三十六輪 D）"
                      if _z_subset_v36
                      else "重疊對象繪製子集與重疊區不交"
                      "（Shape 透明框內/Line 線段不交），"
                      "z 對繪製結果無效應（第三十輪 D）"
                      if _z_subset''')

# ---- 9. 呼叫端傳 form_geom (VB1 geometry / VB23 form_geom) ----
edit('''    _fp_menu_evidence(controls)  # 第二十六輪 C
    _fp_zorder_evidence(controls)''',
'''    _fp_menu_evidence(controls)  # 第二十六輪 C
    _fp_zorder_evidence(controls, geometry)  # 第三十六輪 D 裁切''')
edit('''        _fp_zorder_evidence(controls)  # 第十五輪 E
''',
'''        _fp_zorder_evidence(controls, form_geom)  # 第三十六輪 D 裁切
''', files=("vb1_decoder.py",))
edit('''        _fp_zorder_evidence(controls)  # 第十五輪 E：z-order 證據''',
'''        _fp_zorder_evidence(controls, geometry)  # 第三十六輪 D 裁切''',
     files=("vb1_gui.py",))

def main():
    src, dst = sys.argv[1], sys.argv[2]
    os.makedirs(dst, exist_ok=True)
    for fn in ("vb1_decoder.py", "vb1_gui.py"):
        text = open(os.path.join(src, fn), encoding="utf-8").read()
        for old, new, files in EDITS:
            if fn not in files:
                continue
            n = text.count(old)
            if n != 1:
                raise SystemExit(f"{fn}: anchor count {n} != 1: "
                                 f"{old[:80]!r}")
            text = text.replace(old, new)
        open(os.path.join(dst, fn), "w", encoding="utf-8").write(text)
        print(fn, "edits", sum(1 for e in EDITS if fn in e[2]),
              "bytes", len(text))

if __name__ == "__main__":
    main()
