#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第三十二輪 D patch 套用：對 pkg_after 副本 (decoder+gui 共用段同步)。
用法 apply_patch_v32d.py [pkg_dir]。每處替換要求恰出現 1 次。"""
import os, sys
PKG = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "pkg_after")

SHARED = [
# --- 型別表：長尾 VBX 文法補齊（MODEL pprops + 整鏈走完）---
("""_fp_pt(["VBX:SSFile", "VBX:SSDir"], [10, 11], "u8")""",
 """_fp_pt(["VBX:SSFile", "VBX:SSDir"], [10, 11], "u8")
# 第三十二輪 D：長尾 VBX 文法補齊（隨包 VBX/DLL MODEL pprops
# 靜態解析 + 語料串流整鏈走完，work_v32/d_form/probe_model*.log；
# 樣本/VBX 只靜態不執行）。SSDir/SSFile BorderStyle4 custom
# 預設1（舊 SSDir4=i32 為 solver 寬度誤型，值 0x1e011d01 實為
# 04 01|1d 01|1e ff… 旗標列，幾何 ff06 在後段，舊掃描幾何為
# 垃圾值）；WndStyle35/40/30 i32 塊、FixedHeight u16=18、
# TabIndex u16。SSDrive 無 BorderStyle 槽。SSMenu geom2/
# ForeColor10/Bevel11-12。VBAScroll common-37/38 Left/Top i32
# + 虛擬尺寸 i32 列。Gauge geom2/Back12/Fore13/Inner u16/
# Picture24 pic。ClfFld100（field100.dll MODEL 14 props：
# BackColor2 common-4、TabIndex7、cx/cyField9-12、CharSet13，
# 無 FontName/BorderStyle 槽）。Init geom2+字串列。
# VBMailslots geom1+Action5/MailslotName6/Message9。
# Mh3dButn ForeColor26 color（LabStats 1 例 ff 前綴儲存，
# 舊 u16 型別截斷致 prop0 假失敗、caption 降推定）。
_fp_pt(["VBX:SSDir"], [4], "u8")
_fp_pt(["VBX:SSDir"], [6], "geom8")
_fp_pt(["VBX:SSDir"], [22, 36], "u16")
_fp_pt(["VBX:SSDir"], [28, 29, 32, 33, 38, 44], "u8")
_fp_pt(["VBX:SSDir"], [30, 31, 42], "bool")
_fp_pt(["VBX:SSDir"], [35], "i32")
_fp_pt(["VBX:SSFile"], [4], "u8")
_fp_pt(["VBX:SSFile"], [6], "geom8")
_fp_pt(["VBX:SSFile"], [22, 41], "u16")
_fp_pt(["VBX:SSFile"], [30, 31, 32, 33, 37, 38, 43, 50, 55, 56,
                        59], "u8")
_fp_pt(["VBX:SSFile"], [34, 36, 48, 51, 54], "bool")
_fp_pt(["VBX:SSFile"], [40], "i32")
_fp_pt(["VBX:SSFile"], [53], "str")
_fp_pt(["VBX:SSDrive"], [5], "geom8")
_fp_pt(["VBX:SSDrive"], [21, 31, 35], "u16")
_fp_pt(["VBX:SSDrive"], [26, 27, 29, 33, 41], "u8")
_fp_pt(["VBX:SSDrive"], [28, 36, 37, 38, 39], "bool")
_fp_pt(["VBX:SSDrive"], [30], "i32")
_fp_pt(["VBX:SSMenu"], [2], "geom8")
_fp_pt(["VBX:SSMenu"], [10], "color")
_fp_pt(["VBX:SSMenu"], [11, 12, 13, 15, 16, 17, 18, 19, 20, 23],
       "u8")
_fp_pt(["VBX:VBAScroll"], [1, 2, 5, 6, 7, 11, 12, 13, 17, 18],
       "i32")
_fp_pt(["VBX:VBAScroll"], [10], "u8")
_fp_pt(["VBX:Gauge"], [2], "geom8")
_fp_pt(["VBX:Gauge"], [12, 13], "color")
_fp_pt(["VBX:Gauge"], [14, 15, 16, 17, 18, 19, 20, 25, 27],
       "u16")
_fp_pt(["VBX:Gauge"], [21, 26], "u8")
_fp_pt(["VBX:Gauge"], [22], "bool")
_fp_pt(["VBX:Gauge"], [24], "pic")
_fp_pt(["VBX:ClfFld100"], [7, 9, 10, 11, 12], "u16")
_fp_pt(["VBX:ClfFld100"], [13], "i32")
_fp_pt(["VBX:Init"], [2], "geom8")
_fp_pt(["VBX:Init"], [10, 11, 12, 13], "str")
_fp_pt(["VBX:VBMailslots"], [1], "geom8")
_fp_pt(["VBX:VBMailslots"], [5, 7, 8, 10, 11, 12, 13], "u16")
_fp_pt(["VBX:VBMailslots"], [6, 9], "str")
_fp_pt(["VBX:Mh3dButn"], [26], "color")
_fp_pt(["VBX:csPicture"], [11], "font")
# ComboBox TabStop29 bool（runtime propmap 序號；FontMonster
# 2 例空 Text 後接 TabIndex18/TabStop29/ff00，舊型別表缺
# 29 使空 Text 守衛整鏈驗證失敗、str-overrun 假失敗）
_fp_pt(["ComboBox"], [29], "bool")"""),
# --- 顏色槽 ---
("""                    "VBX:Gauge": 12}, "證實"),""",
 """                    "VBX:Gauge": 12,
                    # 第三十二輪 D：MODEL 名表 BackColor 槽
                    # （MHEN200/CSPICTUR/SS3D2/field100.dll
                    # MODEL 靜態解析，probe_model3/4/5.log）
                    "VBX:MhFileList": 21, "VBX:csPicture": 2,
                    "VBX:SSDir": 37, "VBX:SSFile": 42,
                    "VBX:SSDrive": 32,
                    "VBX:ClfFld100": 2}, "證實"),"""),
("""                    "VBX:Gauge": 13}, "證實"),""",
 """                    "VBX:Gauge": 13,
                    # 第三十二輪 D：MODEL 名表 ForeColor 槽
                    "VBX:MhFileList": 22, "VBX:csPicture": 3,
                    "VBX:SSDir": 5, "VBX:SSFile": 5,
                    "VBX:SSDrive": 4,
                    "VBX:SSMenu": 10}, "證實"),"""),
("""    "VBX:Gauge": ("back_color", "fore_color"),
}""",
 """    "VBX:Gauge": ("back_color", "fore_color"),
    # 第三十二輪 D：清單/圖片面底色預設實際套繪（同 Grid/
    # MhCardDeck），列 Back+Fore；SSMenu 選單面只列 Fore；
    # ClfFld100 無 ForeColor 槽，只列 Back。
    "VBX:MhFileList": ("back_color", "fore_color"),
    "VBX:csPicture": ("back_color", "fore_color"),
    "VBX:SSDir": ("back_color", "fore_color"),
    "VBX:SSFile": ("back_color", "fore_color"),
    "VBX:SSDrive": ("back_color", "fore_color"),
    "VBX:SSMenu": ("fore_color",),
    "VBX:ClfFld100": ("back_color",),
}"""),
# --- 字型槽 ---
("""                 "VBX:PicBtn": 12, "VBX:StatusBar": 11""",
 """                 "VBX:PicBtn": 12, "VBX:StatusBar": 11,
                 # 第三十二輪 D：MODEL FontName 槽
                 "VBX:MhFileList": 14, "VBX:csPicture": 11,
                 "VBX:SSMenu": 4"""),
# --- 邊框槽/預設 ---
("""    "VBX:Mh3dLabel": (28, "證實"), "VBX:MhInput": (1, "證實"),
}""",
 """    "VBX:Mh3dLabel": (28, "證實"), "VBX:MhInput": (1, "證實"),
    # 第三十二輪 D：MODEL BorderStyle 槽（SSDir/SSFile custom
    # 預設1、MhFileList40/csPicture21 common-29 預設1，
    # probe_model3/4.log）
    "VBX:SSDir": (4, "證實"), "VBX:SSFile": (4, "證實"),
    "VBX:MhFileList": (40, "證實"), "VBX:csPicture": (21, "證實"),
}"""),
("""                      "VBX:Mh3dLabel": 0, "VBX:MhInput": 0}""",
 """                      "VBX:Mh3dLabel": 0, "VBX:MhInput": 0,
                      # 第三十二輪 D：custom/common-29 預設1
                      "VBX:SSDir": 1, "VBX:SSFile": 1,
                      "VBX:MhFileList": 1, "VBX:csPicture": 1}"""),
# --- 無邊框 MODEL 表擴充 ---
("""                       "VBX:MhInvisible"}""",
 """                       "VBX:MhInvisible",
                       # 第三十二輪 D：MODEL 無 BorderStyle/
                       # bevel 槽（SS3D2 SSDrive、VBASCROL、
                       # INICON2 Init、MSLOT1 VBMailslots、
                       # field100.dll ClfFld100 MODEL 全表）
                       "VBX:SSDrive", "VBX:VBAScroll",
                       "VBX:Init", "VBX:VBMailslots",
                       "VBX:ClfFld100"}"""),
# --- SSMenu bevel ---
("""_FP_BEVEL_MAP = {""",
 """_FP_BEVEL_MAP = {
    # 第三十二輪 D：SSMenu BevelTopMenu11/BevelDropdown12
    # （SS3D3.VBX MODEL PROPINFO 預設0，串流儲存 1/1）
    "VBX:SSMenu": {"bevel_topmenu": (11, 0),
                   "bevel_dropdown": (12, 0)},"""),
# --- ClfFld100 移出擴充類別 ---
("""_FP_GEOM_EXTENSION_CLASSES = {"VBX:ClfFld100", "VBX:TxtWnd"}""",
 """# 第三十二輪 D：ClfFld100 移出擴充類別——field100.dll MODEL
# 證實 prop2=BackColor common-4（同 Grid/HMeter v30 定案），
# 文法補齊後整鏈走完+錨定同意計證實；TxtWnd 仍無 MODEL。
_FP_GEOM_EXTENSION_CLASSES = {"VBX:TxtWnd"}"""),
# --- 顏色證據：無顏色槽類別擴充 ---
("""            and _cls in ("VBX:PictureClip", "VBX:MhInvisible"))""",
 """            and _cls in ("VBX:PictureClip", "VBX:MhInvisible",
                         # 第三十二輪 D：MODEL 無 Back/ForeColor
                         # 槽（VBASCROL/INICON2/MSLOT1 MODEL
                         # 全表），文法走完才計
                         "VBX:VBAScroll", "VBX:Init",
                         "VBX:VBMailslots"))"""),
# --- 字型證據：空白 caption/Text + 無字型槽 ---
("""        _no_text = bool(
            _c.get("class_name") in ("TextBox", "ComboBox")
            and _c.get("geometry") and _c.get("text") == ""
            and _c.get("text_confidence") in ("證實", "預設證實")
            and not _app.get("font"))""",
 """        _no_text = bool(
            _c.get("class_name") in ("TextBox", "ComboBox")
            and _c.get("geometry") and _c.get("text") == ""
            and _c.get("text_confidence") in ("證實", "預設證實")
            and not _app.get("font"))
        # 第三十二輪 D：caption/Text 僅空白字元且已存證實
        # （92 支普查 50 例全為單/雙空格、ff00-seq/prop11-seq
        # 儲存證實），無墨跡字形，字型無效應。Frame 排除：
        # 群組框 caption 空格寬度影響邊框缺口。TextBox/
        # ComboBox Text 空格同理（無墨跡）。
        _cap_ws = _c.get("caption")
        _txt_ws = _c.get("text")
        _no_glyphs_ws = bool(
            _c.get("geometry") and not _app.get("font") and (
                (_c.get("class_name") in _cap_only
                 and _c.get("class_name") != "Frame"
                 and _cap_ws and _cap_ws.strip() == ""
                 and (_c.get("caption_confidence") in (
                          "證實", "預設證實")
                      or _c.get("caption_source") in _stored_src))
                or (_c.get("class_name") in ("TextBox", "ComboBox")
                    and _txt_ws and _txt_ws.strip() == ""
                    and _c.get("text_confidence") in (
                        "證實", "預設證實"))))
        # 第三十二輪 D：ClfFld100 MODEL 無 FontName 槽
        # （field100.dll MODEL 14 props 全表），字型為類別
        # 固定外觀、文法走完（同 color 無顏色槽邏輯）。
        _no_font_prop = bool(
            _c.get("class_name") == "VBX:ClfFld100"
            and _c.get("geometry") and _app.get("parse_ok")
            and not _app.get("font"))"""),
("""            "confidence": "證實" if (_no_glyphs or _no_text
                                     or _not_drawn)
            else "推定",
            "basis_band": ("font_no_glyphs_empty_caption_proven"
                           if _no_glyphs
                           else "font_not_drawn_irrelevant"
                           if _not_drawn
                           else "font_no_glyphs_text_empty_proven"
                           if _no_text
                           else "font_default_or_parsed_inferred"),""",
 """            "confidence": "證實" if (_no_glyphs or _no_text
                                     or _not_drawn
                                     or _no_glyphs_ws
                                     or _no_font_prop)
            else "推定",
            "basis_band": ("font_no_glyphs_empty_caption_proven"
                           if _no_glyphs
                           else "font_not_drawn_irrelevant"
                           if _not_drawn
                           else "font_no_glyphs_text_empty_proven"
                           if _no_text
                           else "font_no_glyphs_whitespace_proven"
                           if _no_glyphs_ws
                           else "font_no_font_property_fixed_proven"
                           if _no_font_prop
                           else "font_default_or_parsed_inferred"),"""),
("""                      if _no_text else
                      "解析字型證實或缺存預設推定，見 appearance"
                      " font/font_default 分級")}""",
 """                      if _no_text else
                      "caption/Text 僅空白字元且儲存證實，無墨跡"
                      "字形，字型無效應（Frame 排除，第三十二輪 D）"
                      if _no_glyphs_ws else
                      "MODEL 無 FontName 槽，字型為類別固定外觀、"
                      "文法走完（第三十二輪 D）"
                      if _no_font_prop else
                      "解析字型證實或缺存預設推定，見 appearance"
                      " font/font_default 分級")}"""),
# --- z：自身不繪 + 子集 v32 ---
("""        _z_subset_v31 = bool(
            _z_subset and any(
                _fp_painted_subset_disjoint(ctl, _o, _inter) == 2
                for _o, _inter in zip(_ovl_others, _ovl_inters)
                if not (_pos_of[id(_o)] in _anc[pos]
                        or pos in _anc[_pos_of[id(_o)]]
                        or _fp_draws_nothing_proven(_o))))
        _z_proven = (_z_no_overlap or _z_ancestor or _z_notdrawn
                     or _z_nothing or _z_subset)""",
 """        _z_subset_v31 = bool(
            _z_subset and any(
                _fp_painted_subset_disjoint(ctl, _o, _inter) == 2
                for _o, _inter in zip(_ovl_others, _ovl_inters)
                if not (_pos_of[id(_o)] in _anc[pos]
                        or pos in _anc[_pos_of[id(_o)]]
                        or _fp_draws_nothing_proven(_o))))
        _z_subset_v32 = bool(
            _z_subset and any(
                _fp_painted_subset_disjoint(ctl, _o, _inter) == 3
                for _o, _inter in zip(_ovl_others, _ovl_inters)
                if not (_pos_of[id(_o)] in _anc[pos]
                        or pos in _anc[_pos_of[id(_o)]]
                        or _fp_draws_nothing_proven(_o))))
        # 第三十二輪 D：本體證實不繪任何像素（透明空 Label/
        # 無圖 Image 等，見 _fp_draws_nothing_proven）者，
        # 其 z 位置對繪製結果無效應（同 not_drawn 邏輯；
        # v29 只計重疊對象不繪，漏本體方向，92 支 103 例）。
        _z_self_nothing = bool(
            geom and _clean(ctl) and _overlap_clean > 0
            and not _z_ancestor and not _z_nothing
            and _fp_draws_nothing_proven(ctl))
        _z_proven = (_z_no_overlap or _z_ancestor or _z_notdrawn
                     or _z_nothing or _z_subset
                     or _z_self_nothing)"""),
("""                           else "overlap_painted_subset_"
                                "disjoint_v31_z_irrelevant"
                           if _z_subset_v31""",
 """                           else "overlap_nothing_self_"
                                "z_irrelevant"
                           if _z_self_nothing
                           else "overlap_painted_subset_"
                                "disjoint_v32_z_irrelevant"
                           if _z_subset_v32
                           else "overlap_painted_subset_"
                                "disjoint_v31_z_irrelevant"
                           if _z_subset_v31"""),
("""                      else "重疊對象繪製子集與重疊區不交"
                      "（Shape 透明框內/Line 線段不交），"
                      "z 對繪製結果無效應（第三十輪 D）"
                      if _z_subset""",
 """                      else "本體證實不繪任何像素，z 對繪製結果"
                      "無效應（第三十二輪 D）"
                      if _z_self_nothing
                      else "重疊對象繪製子集與重疊區不交"
                      "（Shape 透明框內/Line 線段不交），"
                      "z 對繪製結果無效應（第三十輪 D）"
                      if _z_subset"""),
# --- 繪製子集：Shape 對稱 + Label 大字型 ---
("""    _ocls = other.get("class_name") or ""
    _oapp = other.get("appearance") or {}
    _oconf = _oapp.get("confidence") or {}
    _og = other.get("geometry_abs") or other.get("geometry")
    if _ocls == "Shape" and _og:
        _back = _oapp.get("back_style")
        if _back is None:
            _back = _oapp.get("back_style_default")
        if (_back == 0 and _oconf.get("back_style")
                in ("證實", "預設證實")
                and _oapp.get("fill_style") != 0):
            _bw = max(_oapp.get("border_width") or 1, 1) * 15
            return bool(
                inter[0] > _og[0] + _bw
                and inter[1] > _og[1] + _bw
                and inter[0] + inter[2] < _og[0] + _og[2] - _bw
                and inter[1] + inter[3] < _og[1] + _og[3] - _bw)
        return False""",
 """    # 第三十二輪 D：Shape 透明框內不交對稱化（本體為 Shape
    # 時同理，回 3 標 v32 新子集；v30 只計對象為 Shape）。
    for _shp, _is_other in ((other, True), (ctl, False)):
        if _shp.get("class_name") != "Shape":
            continue
        _sapp = _shp.get("appearance") or {}
        _sconf = _sapp.get("confidence") or {}
        _sg = _shp.get("geometry_abs") or _shp.get("geometry")
        if not _sg:
            continue
        _back = _sapp.get("back_style")
        if _back is None:
            _back = _sapp.get("back_style_default")
        if (_back == 0 and _sconf.get("back_style")
                in ("證實", "預設證實")
                and _sapp.get("fill_style") != 0):
            _bw = max(_sapp.get("border_width") or 1, 1) * 15
            if (inter[0] > _sg[0] + _bw
                    and inter[1] > _sg[1] + _bw
                    and inter[0] + inter[2] < _sg[0] + _sg[2] - _bw
                    and inter[1] + inter[3] < _sg[1] + _sg[3] - _bw):
                return True if _is_other else 3"""),
("""                    and _font.get("size")
                    and _font["size"] <= 9.75
                    and _lconf.get("font") == "證實"
                    and inter[1] >= _lg[1] + 255):
                return 2""",
 """                    and _font.get("size")
                    and _font["size"] <= 9.75
                    and _lconf.get("font") == "證實"
                    and inter[1] >= _lg[1] + 255):
                return 2
            # 第三十二輪 D：透明 Label 已存字型 >9.75pt，
            # 字形帶高以 1.5em 保守上界（MS Sans Serif/
            # Times New Roman/Arial 語料，行高約 1.3em），
            # WordWrap=False 證實/預設證實才計（回 3）。
            if (_lg and _cap and "\\n" not in _cap
                    and _lapp.get("back_style") == 0
                    and _lconf.get("back_style") == "證實"
                    and _bs == 0
                    and _lconf.get("border_style") in (
                        "證實", "預設證實")
                    and _font.get("size")
                    and _font["size"] > 9.75
                    and _lconf.get("font") == "證實"
                    and _lapp.get("word_wrap") is False
                    and _lconf.get("word_wrap") in (
                        "證實", "預設證實")
                    and inter[1] >= _lg[1]
                    + int(_font["size"] * 20 * 1.5 + 0.999)):
                return 3"""),
]

GUI_ONLY = [
("""                canvas.create_rectangle(
                    x0, y0, x1, y1, fill="white",
                    outline="" if _ibs == 0 else "black", tags=tag)
                _lh = max(12, self._text_measure(font, "Ag")[1])""",
 """                # 第三十二輪 D：清單面照 BackColor 有效值填底
                # （缺存預設白，MODEL 槽證實）
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill=back or "white",
                    outline="" if _ibs == 0 else "black", tags=tag)
                _lh = max(12, self._text_measure(font, "Ag")[1])"""),
("""            elif cls == "VBX:SSDrive":
                canvas.create_rectangle(x0, y0, x1, y1, fill="white",
                                        outline="black", tags=tag)""",
 """            elif cls == "VBX:SSDrive":
                canvas.create_rectangle(x0, y0, x1, y1,
                                        fill=back or "white",
                                        outline="black", tags=tag)"""),
]

def apply(path, pairs):
    s = open(path, encoding="utf-8").read()
    for old, new in pairs:
        n = s.count(old)
        if n != 1:
            raise SystemExit(f"{path}: anchor count {n} != 1: {old[:80]!r}")
        s = s.replace(old, new)
    open(path, "w", encoding="utf-8").write(s)
    print(path, "patched", len(pairs))

if __name__ == "__main__":
    apply(os.path.join(PKG, "vb1_decoder.py"), SHARED)
    apply(os.path.join(PKG, "vb1_gui.py"), SHARED + GUI_ONLY)
