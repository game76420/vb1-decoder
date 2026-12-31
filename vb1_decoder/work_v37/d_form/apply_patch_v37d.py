#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v37D patch 套用器: 共用 _fp_ 段同步套 vb1_decoder.py 與 vb1_gui.py。
用法 apply_patch_v37d.py <src_dir> <dst_dir>。錨點逐處 assert 恰命中一次。"""
import os, shutil, sys

SRC, DST = sys.argv[1], sys.argv[2]
os.makedirs(DST, exist_ok=True)

EDITS = []

# 1. 長尾 VBX 文法補齊 (MODEL PROPINFO 型別, probe12/13)
EDITS.append((
    '_fp_pt(["VBX:GRAPH"], [36], "color")\n',
    '''_fp_pt(["VBX:GRAPH"], [36], "color")
# 第三十七輪 D：長尾 VBX 文法補齊/誤型修正（隨包 VBX MODEL
# pprops+PROPINFO 型別靜態解析，probe12/13.log；樣本/VBX 只
# 靜態不執行）。型別碼 1=str/2=u16/3=i32/4=bool/5=color/
# 6=enum(u8)/12=pic。MhInput 幾何15=common-6（舊表缺幾何槽，
# LabStats 1 例掃描幾何為亂值）、PassChar23=str 等全表；
# Mh3dCalendar BevelSizeDate37=u16（舊 u8 誤型使尾 byte 0
# 成 unknown prop0）、WallPaper34/Picture35 等後段槽；
# VideoSoftIndexTab BorderWidth47=u16/MultiRow52=bool（舊
# color 誤型錯位 unknown prop84）、TabOutlineColor46/
# FrontTabForeColor51=color、ConvInfo62=vsblob11；
# vsPrinter FontUnderline18=bool（舊缺槽 unknown prop18）、
# Port67=str（舊 u16 DPI 誤指，DPI=71）、ConvInfo89=vsblob11
# （舊 u8 只讀 blob 首 byte 0x12）、Columns38=u16 等全表；
# vsInForm ButtonsLeft45/ButtonsRight46=enum（舊 str 誤型
# 錯位 unknown prop90/102）、FrameButtons54=bool。
_fp_pt(["VBX:MhInput"], [15], "geom8")
_fp_pt(["VBX:MhInput"], [0, 12], "color")
_fp_pt(["VBX:MhInput"], [6, 34, 36], "u8")
_fp_pt(["VBX:MhInput"], [8], "font")
_fp_pt(["VBX:MhInput"], [16, 19, 20, 23], "str")
_fp_pt(["VBX:MhInput"], [17, 18, 45], "u16")
_fp_pt(["VBX:MhInput"], [24, 29], "i32")
_fp_pt(["VBX:MhInput"], [35, 39], "bool")
_fp_pt(["VBX:Mh3dCalendar"], [34, 36, 42, 48, 50, 51, 58, 79, 80], "u8")
_fp_pt(["VBX:Mh3dCalendar"], [35], "pic")
_fp_pt(["VBX:Mh3dCalendar"], [37, 38, 44, 59, 77], "u16")
_fp_pt(["VBX:Mh3dCalendar"], [43, 64, 67], "color")
_fp_pt(["VBX:Mh3dCalendar"], [68, 73, 81], "bool")
_fp_pt(["VBX:VideoSoftIndexTab"], [42, 48, 49, 52, 63], "bool")
_fp_pt(["VBX:VideoSoftIndexTab"], [43], "str")
_fp_pt(["VBX:VideoSoftIndexTab"], [45, 59], "u8")
_fp_pt(["VBX:VideoSoftIndexTab"], [46, 51], "color")
_fp_pt(["VBX:VideoSoftIndexTab"], [47], "u16")
_fp_pt(["VBX:VideoSoftIndexTab"], [57, 60], "i32")
_fp_pt(["VBX:VideoSoftIndexTab"], [62], "vsblob11")
_fp_pt(["VBX:vsPrinter"], [15], "i32")
_fp_pt(["VBX:vsPrinter"], [16, 17, 18, 21, 22, 23, 26, 72, 87], "bool")
_fp_pt(["VBX:vsPrinter"], [20, 38, 48, 50, 51, 71, 83], "u16")
_fp_pt(["VBX:vsPrinter"], [41, 42, 67], "str")
_fp_pt(["VBX:vsPrinter"], [43, 44, 45, 46, 47, 52, 53, 54], "i32")
_fp_pt(["VBX:vsPrinter"], [49, 84, 86, 88], "u8")
_fp_pt(["VBX:vsPrinter"], [74, 75, 82, 85], "color")
_fp_pt(["VBX:vsPrinter"], [89], "vsblob11")
_fp_pt(["VBX:vsInForm"], [45, 46], "u8")
_fp_pt(["VBX:vsInForm"], [54], "bool")
# MhInput common 槽 (TabIndex25=u16 等, LabStats 整鏈後段)
_fp_pt(["VBX:MhInput"], [25, 14, 22], "u16")
_fp_pt(["VBX:MhInput"], [21, 4], "u8")
_fp_pt(["VBX:MhInput"], [26], "bool")
_fp_pt(["VBX:MhInput"], [27], "str")
_fp_pt(["VBX:MhInput"], [3], "pic")
# Mh3dCalendar 後段 (Year56=u16 等)
_fp_pt(["VBX:Mh3dCalendar"], [49, 52, 56, 60, 61, 62, 63], "u16")
_fp_pt(["VBX:Mh3dCalendar"], [40, 46, 54], "str")
'''))

# 2. variant 整鏈守衛: TextBox42 DataField / Timer5
EDITS.append((
    '''                        46: "i32", 49: "u8", 50: "u8", 56: "str",
                        57: "str", 65: "u8", 72: "str", 75: "bool"}],
}''',
    '''                        46: "i32", 49: "u8", 50: "u8", 56: "str",
                        57: "str", 65: "u8", 72: "str", 75: "bool"}],
    # 第三十七輪 D：TextBox42 DataField（41 DataSource=str
    # 已定案，42 型別未證）與 Timer5 未知槽，僅 variant
    # 整鏈走完才採（守衛同上），不入主表不灌分。
    "TextBox": [{42: "str"}],
    "Timer": [{5: "u8"}, {5: "u16"}, {5: "i32"}, {5: "str"}],
}'''))

# 3. 零填充尾段 (VBMsg MessageList 後零填充)
EDITS.append((
    '''        _ff_prefix = stream[pos] == 0xFF
        if _ff_prefix:''',
    '''        # 第三十七輪 D：串流尾段全零填充（VBMsg MessageList
        # 陣列後零填充，pid0=Name common 從不儲存）；已有
        # 解析 props 且餘段全零才計走完，保留 TAIL raw；
        # 僅 VBMsg（通用零尾會誤走 MhThreed ff 尾，v37 實測）。
        if cls == "VBX:VBMsg" and props and stream[pos] == 0:
            _rest = stream[pos:].lstrip(b"\\x00")
            if not _rest or (_rest[0] == 0xFF and len(_rest) >= 2
                             and 2 + 2 * _rest[1] == len(_rest)):
                props["TAIL"] = (0, stream[pos:].hex())
                positions.setdefault("TAIL", []).append(
                    (pos, False, len(stream)))
                return _ret(True, None)
        _ff_prefix = stream[pos] == 0xFF
        if _ff_prefix:'''))

# 4. MhInput FontName8 入字型槽表
EDITS.append((
    '"VBX:Mh3dCalendar": 9, "VBX:vsPrinter": 14',
    '"VBX:Mh3dCalendar": 9, "VBX:vsPrinter": 14, '
    '"VBX:MhInput": 8'))

# 5. IndexTab 顏色適用 (PROPINFO 預設 Back 0xc0c0c0/Fore 0)
# 6. z v37 平塗/子集 helper (插入 _fp_draws_nothing_proven 前)
HELPER = '''
def _fp_flat_paint_color_at_v37(ctl, inter):
    """第三十七輪 D：重疊區平塗擴充（字形矩形外/圖外/面色）。

    PictureBox 有圖 crop 證實時圖外區為底色平塗；Label 不透明
    有字字形矩形（對齊水平界 1.2em/字元×字形帶 1.5em，已存
    字型證實、WordWrap=False 證實/預設證實）外為底色平塗；
    Frame caption 字形右側、SSPanel 九宮格對齊字形矩形外
    （FloodType=0 證實/預設證實）、CheckBox/OptionButton
    方框+字形外、TextBox 單行文字字形外同理。SSCommand
    MODEL 無 BackColor 槽、parent=Button（THREED.VBX MODEL
    靜態解析），面色為系統 button face #c0c0c0（同 GUI 繪製），
    空 caption 或字形矩形外內縮 60 平塗。任一欄推定回 None。
    """
    _old = _fp_flat_paint_color_at(ctl, inter, True)
    if _old:
        return _old
    _cls = ctl.get("class_name") or ""
    _app = ctl.get("appearance") or {}
    _conf = _app.get("confidence") or {}
    if not _app.get("parse_ok"):
        return None
    _g = ctl.get("geometry_abs") or ctl.get("geometry")
    if not _g:
        return None

    def _inset(m):
        return (inter[0] >= _g[0] + m and inter[1] >= _g[1] + m
                and inter[0] + inter[2] <= _g[0] + _g[2] - m
                and inter[1] + inter[3] <= _g[1] + _g[3] - m)

    _col = _app.get("back_color") or _app.get("back_color_default")
    _col_ok = bool(_col and _conf.get("back_color")
                   in ("證實", "預設證實"))
    _bs = _app.get("border_style")
    if _bs is None:
        _bs = _app.get("border_style_default")
    _bs_ok = _conf.get("border_style") in ("證實", "預設證實")
    _cap = ctl.get("caption") or ""
    _font = _app.get("font") or {}
    _band = int(_font["size"] * 20 * 1.5 + 0.999) \\
        if _font.get("size") and _conf.get("font") == "證實" else None
    _tw = int(len(_cap.replace("&", "", 1))
              * _font["size"] * 20 * 1.2 + 0.999) \\
        if _band and _cap else None
    _align = _app.get("alignment")
    if _align is None:
        _align = _app.get("alignment_default")
    _align_ok = _conf.get("alignment") in ("證實", "預設證實")
    if _cls == "PictureBox" and _col_ok and _bs in (0, 1) and _bs_ok:
        _pics = [p for p in ctl.get("pictures") or []
                 if p.get("payload") and not p.get("sentinel")]
        _pm = ctl.get("picture_mode") or {}
        if _pics and _pics[0].get("width") \\
                and _pm.get("mode") == "crop-top-left":
            _pw = _pics[0]["width"] * 15
            _ph = _pics[0]["height"] * 15
            if (inter[0] >= _g[0] + _pw
                    or inter[1] >= _g[1] + _ph) \\
                    and _inset(30 if _bs == 1 else 0):
                return _col
        return None
    if _cls == "Label" and _cap and "\\n" not in _cap and _col_ok \\
            and _band and _app.get("word_wrap") is False \\
            and _conf.get("word_wrap") in ("證實", "預設證實") \\
            and _align_ok:
        _back = _app.get("back_style")
        if _back is None:
            _back = _app.get("back_style_default")
        if _back == 1 and _conf.get("back_style") in (
                "證實", "預設證實") and _bs in (0, 1) and _bs_ok \\
                and _inset(30 if _bs == 1 else 0):
            if inter[1] >= _g[1] + _band:
                return _col
            if _align == 0 and inter[0] >= _g[0] + _tw:
                return _col
            if _align == 1 and inter[0] + inter[2] \\
                    <= _g[0] + _g[2] - _tw:
                return _col
            if _align == 2:
                _cx = _g[0] + _g[2] / 2
                if inter[0] + inter[2] <= _cx - _tw / 2 \\
                        or inter[0] >= _cx + _tw / 2:
                    return _col
        return None
    if _cls == "Frame" and _cap and _col_ok and _band and _inset(120):
        if inter[0] >= _g[0] + _tw + 240 \\
                or inter[1] >= _g[1] + _band:
            return _col
        return None
    if _cls == "VBX:SSPanel" and _cap and "\\n" not in _cap \\
            and _col_ok and _band and _inset(90) and _align_ok \\
            and _align is not None and 0 <= _align <= 8:
        _flood = _app.get("flood_type")
        if _flood is None:
            _flood = _app.get("flood_type_default")
        if _flood == 0:
            _horiz = (0, 0, 0, 2, 2, 2, 1, 1, 1)[_align]
            _vert = (0, 1, 2, 0, 1, 2, 0, 1, 2)[_align]
            _gx0 = (_g[0] if _horiz == 0
                    else _g[0] + _g[2] - _tw if _horiz == 2
                    else _g[0] + _g[2] / 2 - _tw / 2)
            _gy0 = (_g[1] if _vert == 0
                    else _g[1] + _g[3] - _band if _vert == 2
                    else _g[1] + _g[3] / 2 - _band / 2)
            if inter[0] >= _gx0 + _tw \\
                    or inter[0] + inter[2] <= _gx0 \\
                    or inter[1] >= _gy0 + _band \\
                    or inter[1] + inter[3] <= _gy0:
                return _col
        return None
    if _cls == "VBX:SSCommand" and _inset(60) and not any(
            p.get("payload") for p in ctl.get("pictures") or []):
        if not _cap:
            return "#c0c0c0"
        if "\\n" not in _cap and _band:
            _cx, _cy = _g[0] + _g[2] / 2, _g[1] + _g[3] / 2
            if inter[0] >= _cx + _tw / 2 \\
                    or inter[0] + inter[2] <= _cx - _tw / 2 \\
                    or inter[1] >= _cy + _band / 2 \\
                    or inter[1] + inter[3] <= _cy - _band / 2:
                return "#c0c0c0"
        return None
    if _cls in ("CheckBox", "OptionButton") and _cap \\
            and "\\n" not in _cap and _col_ok and _band and _align_ok:
        _cy = _g[1] + _g[3] / 2
        _hh = max(_band, 210) / 2
        if inter[1] >= _cy + _hh \\
                or inter[1] + inter[3] <= _cy - _hh:
            return _col
        if _align == 0 and inter[0] >= _g[0] + 270 + _tw:
            return _col
        if _align == 1 and inter[0] + inter[2] \\
                <= _g[0] + _g[2] - 270 - _tw:
            return _col
        return None
    _txt = ctl.get("text") or ""
    if _cls == "TextBox" and _txt and _col_ok and _band \\
            and _app.get("multi_line") is False \\
            and _conf.get("multi_line") in ("證實", "預設證實") \\
            and _bs in (0, 1) and _bs_ok \\
            and _inset(45 if _bs == 1 else 0):
        _ttw = int(len(_txt) * _font["size"] * 20 * 1.2 + 0.999)
        if inter[1] >= _g[1] + _band:
            return _col
        if _align == 0 and inter[0] >= _g[0] + _ttw + 120:
            return _col
        if _align == 1 and inter[0] + inter[2] \\
                <= _g[0] + _g[2] - _ttw - 120:
            return _col
        if _align == 2:
            _cx = _g[0] + _g[2] / 2
            if inter[0] + inter[2] <= _cx - _ttw / 2 \\
                    or inter[0] >= _cx + _ttw / 2:
                return _col
        return None
    return None


def _fp_painted_subset_disjoint_v37(ctl, other, inter):
    """第三十七輪 D：透明底 VBX 繪製子集不交（回 True）。

    SSCheck/SSOption MODEL 無 BackColor 槽（THREED.VBX），
    繪製子集=方框+caption 字形矩形（已存字型證實、對齊
    證實/預設證實），重疊區與兩者皆不交者 z 無效應。
    SSFrame 無 BackColor 槽，繪製子集=邊框線+頂部 caption
    帶，重疊區嚴格內縮且在 caption 帶下方者不交。"""
    for _x in (ctl, other):
        _cls = _x.get("class_name")
        _app = _x.get("appearance") or {}
        _conf = _app.get("confidence") or {}
        _g = _x.get("geometry_abs") or _x.get("geometry")
        if not _g or not _app.get("parse_ok"):
            continue
        _cap = _x.get("caption") or ""
        _font = _app.get("font") or {}
        _band = int(_font["size"] * 20 * 1.5 + 0.999) \\
            if _font.get("size") and _conf.get("font") == "證實" \\
            else None
        if _cls in ("VBX:SSCheck", "VBX:SSOption") and _band \\
                and _cap and "\\n" not in _cap:
            _tw = int(len(_cap.replace("&", "", 1))
                      * _font["size"] * 20 * 1.2 + 0.999)
            _align = _app.get("alignment")
            if _align is None:
                _align = _app.get("alignment_default")
            _cy = _g[1] + _g[3] / 2
            _hh = max(_band, 210) / 2
            if inter[1] >= _cy + _hh \\
                    or inter[1] + inter[3] <= _cy - _hh:
                return True
            if _align == 0 and inter[0] >= _g[0] + 270 + _tw:
                return True
            if _align == 1 and inter[0] + inter[2] \\
                    <= _g[0] + _g[2] - 270 - _tw:
                return True
        if _cls == "VBX:SSFrame":
            if inter[0] > _g[0] + 150 and inter[1] > _g[1] + 300 \\
                    and inter[0] + inter[2] < _g[0] + _g[2] - 150 \\
                    and inter[1] + inter[3] < _g[1] + _g[3] - 150:
                return True
    return False


'''
EDITS.append((
    "def _fp_draws_nothing_proven(ctl):",
    HELPER + "def _fp_draws_nothing_proven(ctl):"))

# 7. z v37 組合子帶
EDITS.append((
    """        _z_proven = (_z_no_overlap or _z_ancestor or _z_notdrawn
                     or _z_nothing or _z_subset
                     or _z_self_nothing or _z_flat or _z_flat_at
                     or _z_flat_v36)""",
    """        # 第三十七輪 D：逐對象組合（子集 v37/平塗 v37 與
        # 既有子集/不繪混合皆可），全對象皆無效應才計
        _z_v37 = bool(
            geom and _clean(ctl) and _overlap_clean > 0
            and not _z_ancestor and not _z_nothing
            and not _z_subset and not _z_self_nothing
            and not _z_flat and not _z_flat_at and not _z_flat_v36
            and all(_pos_of[id(_o)] in _anc[pos]
                    or pos in _anc[_pos_of[id(_o)]]
                    or _fp_draws_nothing_proven(_o)
                    or _fp_painted_subset_disjoint(
                        ctl, _o, _inter, form_geom, controls)
                    or _fp_painted_subset_disjoint_v37(
                        ctl, _o, _inter)
                    or (_fp_flat_paint_color_at_v37(ctl, _inter)
                        and _fp_flat_paint_color_at_v37(ctl, _inter)
                        == _fp_flat_paint_color_at_v37(_o, _inter))
                    for _o, _inter in zip(_ovl_others,
                                          _ovl_inters)))
        _z_proven = (_z_no_overlap or _z_ancestor or _z_notdrawn
                     or _z_nothing or _z_subset
                     or _z_self_nothing or _z_flat or _z_flat_at
                     or _z_flat_v36 or _z_v37)"""))
EDITS.append((
    """                           else "overlap_painted_subset_"
                                "disjoint_v36_z_irrelevant"
                           if _z_subset_v36""",
    """                           else "overlap_v37_z_irrelevant"
                           if _z_v37
                           else "overlap_painted_subset_"
                                "disjoint_v36_z_irrelevant"
                           if _z_subset_v36"""))
EDITS.append((
    """                      else "重疊對象繪製子集與重疊區不交"
                      "（裁切/透明 Label 對齊界/Shape 橢圓角），"
                      "z 對繪製結果無效應（第三十六輪 D）"
                      if _z_subset_v36""",
    """                      else "重疊對象逐對象繪製子集不交或"
                      "同色平塗（字形矩形外/圖外/透明底子集），"
                      "z 對繪製結果無效應（第三十七輪 D）"
                      if _z_v37
                      else "重疊對象繪製子集與重疊區不交"
                      "（裁切/透明 Label 對齊界/Shape 橢圓角），"
                      "z 對繪製結果無效應（第三十六輪 D）"
                      if _z_subset_v36"""))

# 8. 字型同色不可見 (Label 不透明 fore==back)
EDITS.append((
    """        _no_font_prop = bool(
            _c.get("class_name") == "VBX:ClfFld100\"""",
    """        # 第三十七輪 D：Label 不透明（BackStyle=1 證實/
        # 預設證實）且 ForeColor 與 BackColor 同色（皆證實/
        # 預設證實）者字形不可見，字型對繪製結果無效應；
        # 透明 Label 白字在彩色底可見不入此帶（v36 否證）。
        _bc = _app.get("back_color") or _app.get(
            "back_color_default")
        _fc = _app.get("fore_color") or _app.get(
            "fore_color_default")
        _back = _app.get("back_style")
        if _back is None:
            _back = _app.get("back_style_default")
        _aconf = _app.get("confidence") or {}
        _same_color = bool(
            _c.get("class_name") == "Label" and _c.get("geometry")
            and not _app.get("font")
            and (_c.get("caption") or "").strip()
            and _bc and _fc and _bc == _fc
            and _back == 1
            and _aconf.get("back_style") in ("證實", "預設證實")
            and _aconf.get("back_color") in ("證實", "預設證實")
            and _aconf.get("fore_color") in ("證實", "預設證實"))
        _no_font_prop = bool(
            _c.get("class_name") == "VBX:ClfFld100\""""))
EDITS.append((
    """            "confidence": "證實" if (_no_glyphs or _no_text
                                     or _not_drawn
                                     or _no_glyphs_ws
                                     or _no_font_prop)""",
    """            "confidence": "證實" if (_no_glyphs or _no_text
                                     or _not_drawn
                                     or _no_glyphs_ws
                                     or _no_font_prop
                                     or _same_color)"""))
EDITS.append((
    """                           else "font_no_font_property_fixed_proven"
                           if _no_font_prop""",
    """                           else "font_same_color_invisible_proven"
                           if _same_color
                           else "font_no_font_property_fixed_proven"
                           if _no_font_prop"""))
EDITS.append((
    """                      "MODEL 無 FontName 槽，字型為類別固定外觀、"
                      "文法走完（第三十二輪 D）"
                      if _no_font_prop else""",
    """                      "Label 不透明且前後景同色證實，字形"
                      "不可見，字型無效應（第三十七輪 D）"
                      if _same_color else
                      "MODEL 無 FontName 槽，字型為類別固定外觀、"
                      "文法走完（第三十二輪 D）"
                      if _no_font_prop else"""))

# 9. vsInForm 邊框 (FrameWidth/FrameColor 已存)
EDITS.append((
    """        _bevel_col = bool(""",
    """        # 第三十七輪 D：vsInForm 自訂表單框 FrameWidth28/
        # FrameColor29 已存值證實（GSV.VBX MODEL），邊框由
        # 該框決定、文法走完才計證實子帶。
        _vsinform_frame = bool(
            not _nd and _c.get("geometry")
            and _c.get("class_name") == "VBX:vsInForm"
            and _app.get("parse_ok")
            and "28" in _props and "29" in _props)
        _bevel_col = bool("""))
EDITS.append((
    """            "confidence": ("證實" if (_nd or _no_border or _cgbox
                                      or _bevel_col)""",
    """            "confidence": ("證實" if (_nd or _no_border or _cgbox
                                      or _bevel_col
                                      or _vsinform_frame)"""))
EDITS.append((
    """                           else "border_bevel_colors_stored_"
                                "proven" if _bevel_col""",
    """                           else "border_vsinform_frame_stored_"
                                "proven" if _vsinform_frame
                           else "border_bevel_colors_stored_"
                                "proven" if _bevel_col"""))
EDITS.append((
    """                      "Light/Shadow/OuterFill 已存色證實，GUI "
                      "照值繪斜邊（第三十一輪 D）"
                      if _bevel_col else""",
    """                      "vsInForm FrameWidth/FrameColor 已存值"
                      "證實，邊框由自訂表單框決定"
                      "（第三十七輪 D）" if _vsinform_frame else
                      "Light/Shadow/OuterFill 已存色證實，GUI "
                      "照值繪斜邊（第三十一輪 D）"
                      if _bevel_col else"""))

for fn in ("vb1_decoder.py", "vb1_gui.py"):
    src = open(os.path.join(SRC, fn), encoding="utf-8").read()
    for old, new in EDITS:
        assert src.count(old) == 1, (fn, old[:60], src.count(old))
        src = src.replace(old, new)
    open(os.path.join(DST, fn), "w", encoding="utf-8").write(src)
    print(fn, "edits", len(EDITS), "ok")
