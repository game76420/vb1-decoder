#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v26 C 量化鏡像：讀 collect_v26 rows pkl，九維度同 v25 分母/分帶。
新證據欄（font_default/caption_default/zorder_evidence.confidence/
menu_evidence/no_color_property 透明等）存在才進新分帶；修前 rows
無新欄時應重現 v25 修後數字（57.74%/覆蓋99.91%）作鏡像驗證。
用法 measure_v26.py rows.pkl label [out.json]。只靜態讀快取。"""
import collections, json, os, pickle, sys
MIRROR_V25 = os.environ.get("MIRROR") == "v25"
# v27D 保守口徑: MIRROR=v26conservative 排除 v27 新子帶,
# 應重現 71.84%; v28D: MIRROR=v27conservative 排除 v28 新子帶
# (menu_separator/menu_hidden_bar/not_drawn_z/font_no_glyphs),
# 應重現 v27 新鏡像 82.74%; 預設新鏡像含全部新子帶, 並列不擇高。
MIRROR_CONS = os.environ.get("MIRROR") in ("v26conservative",
                                           "v27conservative",
                                           "v28conservative",
                                           "v29conservative",
                                           "v30conservative",
                                           "v31conservative")
MIRROR_CONS_OLD = os.environ.get("MIRROR") in (
    "v26conservative", "v27conservative", "v28conservative",
    "v29conservative", "v30conservative")
CONS_V32 = MIRROR_CONS  # v32 新證實在所有保守口徑皆排除
NEW_BANDS_V27 = {"menu_dropdown_state_proven",
                 "ancestor_descendant_z_proven"}
NEW_BANDS_V28 = {"menu_separator_state_proven",
                 "menu_hidden_bar_state_proven",
                 "not_drawn_z_irrelevant",
                 "font_no_glyphs_empty_caption_proven"}
# v29D 新子帶: font/color/border not_drawn 一致化 +
# z overlap_nothing + dragicon clean 不繪 + ssribbon
# AutoSize 解析修正後 stretch 證實。保守口徑
# MIRROR=v28conservative 排除本輪子帶, 應重現 85.78%。
NEW_BANDS_V29 = {"font_not_drawn_irrelevant",
                 "color_not_drawn_irrelevant",
                 "border_not_drawn_irrelevant",
                 "overlap_nothing_z_irrelevant",
                 "dragicon_clean_not_drawn_proven",
                 "ssribbon_autosize_stored_proven"}
# v30D 新子帶: font Text 空無字形 + border 無 BorderStyle
# 槽/CGroupBox Raised-Shadow + z 繪製子集不交。保守口徑
# MIRROR=v29conservative 排除本輪子帶與 v30D 幾何新證實
# (Grid/HMeter/MhFileList, basis 標 v30D), 應重現 86.76%。
NEW_BANDS_V30 = {"font_no_glyphs_text_empty_proven",
                 "border_no_border_property_fixed_proven",
                 "border_cgroupbox_raised_shadow_stored_proven",
                 "overlap_painted_subset_disjoint_z_irrelevant"}
# v31D 新子帶: menu caption 缺存空 + color 固定 chrome/無顏色槽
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
# v32D 新子帶: font 空白 caption/Text + ClfFld100 無字型槽
# + z 本體不繪/子集對稱與大字型。保守口徑
# MIRROR=v31conservative 排除本輪子帶與 v32 新證實 (長尾
# VBX 文法補齊/MODEL 顏色邊框槽/Mh3dButn ForeColor26,
# 各以類別/欄位標記排除), 應重現 88.00%。兩口徑並列不擇高。
NEW_BANDS_V32 = {"font_no_glyphs_whitespace_proven",
                 "font_no_font_property_fixed_proven",
                 "overlap_nothing_self_z_irrelevant",
                 "overlap_painted_subset_disjoint_v32_z_irrelevant"}
# v34E 新子帶: z 同色平塗 + form icon ControlBox 不繪。
# 保守口徑 MIRROR=v33conservative 排除本輪子帶與文法補齊
# 連帶 (TextBox41/CheckBox23/FileListBox16/GRAPH51);
# GUI magic 0x80 真缺陷修正無法以欄位標記排除, 保守口徑
# 含該修正, 與修前差異即 magic 修正效應, 並列不擇高。
NEW_BANDS_V34 = {"overlap_flat_same_color_z_irrelevant",
                 "form_icon_controlbox_not_drawn_proven"}
CONS_V34 = os.environ.get("MIRROR") == "v33conservative"
# v35D 新子帶: z 內部平塗。保守口徑 MIRROR=v34conservative
# 排除本輪子帶與文法/救援連帶 (Form48/Data/錨定救援負座標);
# Line 端點錨定覆寫無法以欄位標記排除, 保守口徑含該修正
# (coord/size 各 +1), 並列不擇高。
NEW_BANDS_V35 = {"overlap_flat_interior_same_color_z_irrelevant"}
CONS_V35 = os.environ.get("MIRROR") == "v34conservative"
# v36D 新子帶: z 裁切/對齊/橢圓角子集 + 有字平塗。保守口徑
# MIRROR=v35conservative 排除本輪子帶與文法補齊連帶
# (MhTool/VBMsg/IndexTab/vsPrinter/Mh3dCalendar/CSFORM/CSPict/
# vsInForm/MhInvisible/Form32/GRAPH36-51), 應重現 88.88%。
NEW_BANDS_V36 = {"overlap_painted_subset_disjoint_v36_z_irrelevant",
                 "overlap_flat_interior_v36_same_color_z_irrelevant"}
CONS_V36 = os.environ.get("MIRROR") == "v35conservative"
# v37D 新子帶: z 組合子集/平塗 + 字型同色 + vsInForm 邊框。
# 保守口徑 MIRROR=v36conservative 排除本輪子帶與文法補齊
# 連帶 (MhInput/Mh3dCalendar/IndexTab/vsPrinter/vsInForm/
# VBMsg/TextBox42), 應重現 88.90%。兩口徑並列不擇高。
NEW_BANDS_V37 = {"overlap_v37_z_irrelevant",
                 "font_same_color_invisible_proven",
                 "border_vsinform_frame_stored_proven"}
CONS_V37 = os.environ.get("MIRROR") == "v36conservative"
# v38D 保守口徑 MIRROR=v37conservative: 排除 v38 文法補齊/
# 誤型修正連帶 (CurTimeCtl/MhInput28/vsPrinter/MhSpread/
# MHChart/MhTool picarr/VBMsg fixed510/Form scale 區塊/
# IndexTab BorderWidth/MhTool+Mh3dCalendar 邊框鏡像補列),
# 應重現修前基線 88.92% pooled 71590/81147。兩口徑並列不擇高。
CONS_V38 = os.environ.get("MIRROR") == "v37conservative"
# v39E 保守口徑 MIRROR=v38conservative: 排除 v39 顏色對映
# (ImageMan2/vsInForm Bar38+Cap43/MhTool Fill41)、無顏色/
# 無邊框 MODEL 補列 (VBMsg/Awk/CSFORM/CSPict)、設計圖示
# 幾何組裝連帶, 應重現 v38 88.99% pooled 71645/81147。
CONS_V39 = os.environ.get("MIRROR") == "v38conservative"
# v40E 保守口徑 MIRROR=v39conservative: 排除 v40 新帶
# (CSPict BorderEffect 邊框、Mh3dCalendar TextColor 顏色),
# 應重現 v39 89.01% pooled 71667/81147。兩口徑並列不擇高。
CONS_V40 = os.environ.get("MIRROR") == "v39conservative"
NEW_BANDS_V40 = {"border_cspict_effect_stored_proven"}
V39_COLOR_CLASSES = {"VBX:ImageMan", "VBX:vsInForm",
                     "VBX:MhTool", "VBX:VBMsg",
                     "VBX:VideoSoftAwk", "VBX:CSFORM",
                     "VBX:CSPict"}
V39_GEOM_ASSEMBLY = {"VBX:CSFORM", "VBX:CSPict"}
V38_GRAMMAR_CLASSES = {"VBX:CurTimeCtl", "VBX:MhInput",
                       "VBX:MhSpread", "VBX:MHChart",
                       "VBX:MhTool", "VBX:VBMsg",
                       "VBX:VideoSoftAwk"}
def _v38_grammar_ctl(ctl):
    return ctl.get("class_name") in V38_GRAMMAR_CLASSES
def _v38_form_scale(form_app):
    _p = (form_app or {}).get("props") or {}
    return isinstance(_p.get("25"), list) or "96" in _p
V37_GRAMMAR_CLASSES = {"VBX:MhInput", "VBX:Mh3dCalendar",
                       "VBX:VideoSoftIndexTab", "VBX:vsPrinter",
                       "VBX:vsInForm", "VBX:VBMsg"}
def _v37_grammar_ctl(ctl):
    # props>=3 標記本輪新走完整鏈者; 修前已走完的
    # vsPrinter[99] props={4,TAIL} 不過度排除
    _p = (ctl.get("appearance") or {}).get("props") or {}
    _c = ctl.get("class_name")
    return ((_c in V37_GRAMMAR_CLASSES
             or (_c == "TextBox" and "42" in _p))
            and len([k for k in _p if k != "TAIL"]) >= 3)
V36_GRAMMAR_CLASSES = {"VBX:MhTool", "VBX:VBMsg",
                       "VBX:VideoSoftIndexTab", "VBX:vsPrinter",
                       "VBX:Mh3dCalendar", "VBX:CSFORM",
                       "VBX:CSPict", "VBX:vsInForm",
                       "VBX:MhInvisible"}
def _v36_grammar_ctl(ctl):
    _p = (ctl.get("appearance") or {}).get("props") or {}
    _c = ctl.get("class_name")
    return (_c in V36_GRAMMAR_CLASSES
            or (_c == "VBX:GRAPH" and "36" in _p))
def _v35_rescue_ctl(ctl):
    g = ctl.get("geometry") or [0, 0]
    return bool(g and (g[0] < -3000 or g[1] < -3000))
def _v34_grammar_ctl(ctl):
    _p = (ctl.get("appearance") or {}).get("props") or {}
    _c = ctl.get("class_name")
    return ((_c == "TextBox" and "41" in _p)
            or (_c == "CheckBox" and "23" in _p)
            or (_c == "FileListBox" and "16" in _p)
            or (_c == "VBX:GRAPH" and "51" in _p))
NEW_BANDS = (NEW_BANDS_V27 | NEW_BANDS_V28 | NEW_BANDS_V29
             | NEW_BANDS_V30 | NEW_BANDS_V31 | NEW_BANDS_V32
             if os.environ.get("MIRROR") == "v26conservative"
             else NEW_BANDS_V28 | NEW_BANDS_V29 | NEW_BANDS_V30
             | NEW_BANDS_V31 | NEW_BANDS_V32
             if os.environ.get("MIRROR") == "v27conservative"
             else NEW_BANDS_V29 | NEW_BANDS_V30 | NEW_BANDS_V31
             | NEW_BANDS_V32
             if os.environ.get("MIRROR") == "v28conservative"
             else NEW_BANDS_V30 | NEW_BANDS_V31 | NEW_BANDS_V32
             if os.environ.get("MIRROR") == "v29conservative"
             else NEW_BANDS_V31 | NEW_BANDS_V32
             if os.environ.get("MIRROR") == "v30conservative"
             else NEW_BANDS_V32)
# v32D 文法補齊類別 (修前文法未走完/幾何推定, 保守排除連帶)
V32_GRAMMAR_CLASSES = {"VBX:SSDir", "VBX:SSFile", "VBX:SSDrive",
                       "VBX:SSMenu", "VBX:VBAScroll", "VBX:Gauge",
                       "VBX:ClfFld100", "VBX:Init",
                       "VBX:VBMailslots"}
def _v32_combo_ctl(ctl):
    # v32D TabStop29 補型別後整鏈走完的 ComboBox (FontMonster
    # 2 例, TAIL 空); TurboThought 2 例修前已走完 (TAIL 11B)
    # 不排除, 避免保守口徑誤扣修前已證實者
    _p = (ctl.get("appearance") or {}).get("props") or {}
    return (ctl.get("class_name") == "ComboBox"
            and "29" in _p and _p.get("TAIL") == [0, ""])
def _v32_mh3dbutn_ctl(ctl):
    # v32D ForeColor26 補型別後整鏈走完的 Mh3dButn (1 例)
    return (ctl.get("class_name") == "VBX:Mh3dButn"
            and "26" in ((ctl.get("appearance") or {}).get(
                "props") or {}))

NONVISUAL = {"Menu", "Timer", "VBX:CommonDialog"}
CAPTION_BEARING = {"Label", "CommandButton", "CheckBox", "OptionButton",
                   "Frame", "VBX:SSCommand", "VBX:SSPanel", "VBX:SSFrame",
                   "VBX:SSCheck", "VBX:SSOption", "VBX:MhThreed",
                   "VBX:Label3D", "VBX:Mh3dButn", "VBX:CGroupBox"}
TEXT_BEARING = CAPTION_BEARING | {
    "TextBox", "ListBox", "ComboBox", "DriveListBox", "DirListBox",
    "FileListBox", "VBX:Grid", "VBX:GRAPH", "VBX:ClfFld100", "VBX:TxtWnd"}
BORDER_EXCLUDE = {"CheckBox", "OptionButton", "VBX:SSCheck", "VBX:SSOption"}
PICTURE_DRAW = {"PictureBox", "Image", "VBX:PictureClip", "VBX:SSRibbon"}
HEADLINE = ["coord_control", "size_control", "caption_control",
            "color_render", "font_render", "border_render",
            "zorder_instance", "picture_mode", "menu_render"]
COLOR_FIELDS = ("back_color", "fore_color", "border_color", "fill_color")
COLOR_USED = {
    "Label": ("back_color", "fore_color"),
    "CommandButton": ("back_color", "fore_color"),
    "Frame": ("back_color", "fore_color"),
    "CheckBox": ("back_color", "fore_color"),
    "OptionButton": ("back_color", "fore_color"),
    "TextBox": ("back_color", "fore_color"),
    "ListBox": ("back_color", "fore_color"),
    "ComboBox": ("back_color", "fore_color"),
    "DriveListBox": ("back_color", "fore_color"),
    "DirListBox": ("back_color", "fore_color"),
    "FileListBox": ("back_color", "fore_color"),
    "PictureBox": ("back_color",), "Image": ("back_color",),
    "Shape": ("border_color", "fill_color"), "Line": ("border_color",),
    "VBX:SSPanel": ("back_color", "fore_color"),
    "VBX:SSFrame": ("back_color", "fore_color"),
    "VBX:MhThreed": ("back_color", "fore_color"),
    "VBX:SSCommand": ("back_color", "fore_color"),
    "VBX:SSCheck": ("fore_color",), "VBX:SSOption": ("fore_color",),
    "VBX:SSRibbon": ("back_color",),
    "VBX:Label3D": ("back_color", "fore_color"),
    "VBX:MhCardDeck": ("back_color",),
    "VBX:Grid": ("back_color", "fore_color"),
    "VBX:VideoSoftElastic": ("back_color", "fore_color"),
    "VBX:VideoSoftIndexTab": ("back_color", "fore_color"),
    "VBX:CGroupBox": ("back_color",), "VBX:Spin": ("back_color",),
    "VBX:HMeter": ("back_color",), "VBX:MDIChild": ("back_color",),
    "VBX:Mh3dLabel": ("back_color", "fore_color"),
    "VBX:vsPrinter": ("back_color",),
    # v31D MODEL 顏色槽 (GUI 實際套繪; 保守口徑排除)
    "VBX:Mh3dButn": ("back_color", "fore_color"),
    "VBX:MhCommand": ("back_color", "fore_color"),
    "VBX:StatusBar": ("back_color",),
    "VBX:MhState": ("back_color",),
    "VBX:Gauge": ("back_color", "fore_color"),
    # v32D MODEL 顏色槽 (GUI 實際套繪; 保守口徑排除)
    "VBX:MhFileList": ("back_color", "fore_color"),
    "VBX:csPicture": ("back_color", "fore_color"),
    "VBX:SSDir": ("back_color", "fore_color"),
    "VBX:SSFile": ("back_color", "fore_color"),
    "VBX:SSDrive": ("back_color", "fore_color"),
    "VBX:SSMenu": ("fore_color",),
    "VBX:ClfFld100": ("back_color",),
    # v38D MODEL 顏色槽 (保守口徑排除)
    "VBX:CurTimeCtl": ("back_color", "fore_color"),
    "VBX:MhInput": ("back_color", "fore_color"),
    "VBX:MhSpread": ("back_color", "fore_color"),
    "VBX:MHChart": ("back_color", "fore_color"),
    # v39E MODEL 顏色槽 (保守口徑排除)
    "VBX:ImageMan": ("back_color",),
    "VBX:vsInForm": ("back_color", "fore_color"),
    "VBX:MhTool": ("back_color", "fill_color"),
    # v40E MODEL 顏色槽 (保守口徑排除)
    "VBX:Mh3dCalendar": ("back_color", "fore_color"),
    "VBX:GRAPH": ("back_color", "fore_color"),
}
NEW_COLOR_CLASSES_V31 = {"VBX:Mh3dButn", "VBX:MhCommand",
                         "VBX:StatusBar", "VBX:MhState", "VBX:Gauge"}
NEW_COLOR_CLASSES_V32 = {"VBX:MhFileList", "VBX:csPicture",
                         "VBX:SSDir", "VBX:SSFile", "VBX:SSDrive",
                         "VBX:SSMenu", "VBX:ClfFld100"}
def _v31_grammar_ctl(ctl):
    # v31D 未知 prop 型別補齊後文法走完的控制項 (連帶證實
    # 保守口徑一併排除, 重現修前)
    _props = (ctl.get("appearance") or {}).get("props") or {}
    _cls = ctl.get("class_name")
    return ((_cls == "VBX:MMControl" and "19" in _props)
            or (_cls == "VScrollBar" and "19" in _props))
# v26: 無顏色屬性類別（runtime 類別表/MODEL 無 Back/ForeColor 槽，
# GUI 透明/不填色）— Image 透明底已繪，計證實分帶另列
NO_COLOR_TRANSPARENT = {"Image"}
BEVEL_FIELDS = {
    "VBX:SSPanel": ("bevel_outer", "bevel_inner"),
    "VBX:SSCommand": ("bevel_width", "outline"),
    "VBX:SSRibbon": ("bevel_width", "outline"),
    "VBX:SSFrame": ("shadow_style",),
    "VBX:Label3D": ("border_state", "border_thickness"),
    "VBX:VideoSoftElastic": ("bevel_outer", "bevel_inner"),
    "VBX:SSMenu": ("bevel_topmenu", "bevel_dropdown"),
    # v38D IndexTab BorderWidth47 (保守口徑排除)
    "VBX:VideoSoftIndexTab": ("border_width",),
}
BORDER_STYLE_CLASSES = ("Label", "TextBox", "PictureBox", "Image",
                        "Shape", "Line", "VBX:Grid", "VBX:GRAPH",
                        "VBX:MMControl", "VBX:ImageMan", "VBX:vsPrinter",
                        "VBX:MDIChild", "VBX:Mh3dLabel", "VBX:MhInput",
                        "VBX:SSDir", "VBX:SSFile",
                        "VBX:MhFileList", "VBX:csPicture",
                        # v38D MODEL Border 槽 + 鏡像補列
                        "VBX:CurTimeCtl", "VBX:MhSpread",
                        "VBX:MHChart", "VBX:MhTool",
                        "VBX:Mh3dCalendar")
# v26: 固定 Windows chrome 類別（runtime 描述子無 BorderStyle 槽，
# 邊框由標準視窗類別樣式決定；appearance 帶 fixed_chrome 證據欄
# 才計證實，修前無欄維持推定）
FIXED_CHROME = {"CommandButton", "Frame", "ListBox", "ComboBox",
                "DriveListBox", "DirListBox", "FileListBox",
                "HScrollBar", "VScrollBar"}


class Metric:
    def __init__(self):
        self.proven = self.inferred = self.unresolved = 0
        self.breakdown = collections.Counter()

    def add(self, tier, band=None):
        setattr(self, tier, getattr(self, tier) + 1)
        if band:
            self.breakdown[f"{tier}:{band}"] += 1

    @property
    def denominator(self):
        return self.proven + self.inferred + self.unresolved

    def to_dict(self):
        d = self.denominator
        pct = lambda x: round(100.0 * x / d, 2) if d else None
        return {"denominator": d, "proven": self.proven,
                "inferred": self.inferred, "unresolved": self.unresolved,
                "proven_pct": pct(self.proven),
                "coverage_pct": pct(self.proven + self.inferred),
                "breakdown": dict(sorted(self.breakdown.items()))}


def is_ph(ctl):
    miss = ctl.get("missing") or ""
    return "空名槽" in miss or "無控制項記錄" in miss


def geom_tier(ctl):
    _gev = ctl.get("geometry_evidence") or {}
    conf = _gev.get("confidence")
    if conf == "證實" and MIRROR_CONS_OLD and \
            NEW_BANDS_V30 & NEW_BANDS and \
            "v30D" in (_gev.get("basis") or ""):
        return "inferred", "anchored_or_scan_inferred"
    if conf == "證實" and MIRROR_CONS_OLD:
        # v31D 未知 prop 型別補齊後文法走完 (保守排除)
        _props = (ctl.get("appearance") or {}).get("props") or {}
        _cls = ctl.get("class_name")
        if ((_cls == "TextBox" and "42" in _props)
                or (_cls == "VBX:MMControl" and "19" in _props)
                or (_cls == "VScrollBar" and "19" in _props)):
            return "inferred", "anchored_or_scan_inferred"
    if conf == "證實" and CONS_V32:
        # v32D 文法補齊/ClfFld100 移出擴充/Mh3dButn26 (保守排除)
        if (ctl.get("class_name") in V32_GRAMMAR_CLASSES
                or _v32_mh3dbutn_ctl(ctl)
                or _v32_combo_ctl(ctl)):
            return "inferred", "anchored_or_scan_inferred"
    if conf == "證實" and CONS_V34 and _v34_grammar_ctl(ctl):
        return "inferred", "anchored_or_scan_inferred"
    if CONS_V35 and _v35_rescue_ctl(ctl):
        return "unresolved", "geometry_none_rescue_excluded"
    if conf == "證實" and CONS_V35 and ctl.get("class_name") == "Data":
        return "inferred", "anchored_or_scan_inferred"
    if conf == "證實" and CONS_V36 and _v36_grammar_ctl(ctl):
        return "inferred", "anchored_or_scan_inferred"
    if conf == "證實" and CONS_V37 and _v37_grammar_ctl(ctl):
        return "inferred", "anchored_or_scan_inferred"
    if conf == "證實" and CONS_V38 and (_v38_grammar_ctl(ctl)
            or (ctl.get("class_name") == "VBX:vsPrinter"
                and "4" in ((ctl.get("appearance") or {})
                            .get("props") or {}))):
        return "inferred", "anchored_or_scan_inferred"
    if CONS_V39 and _gev.get("kind") == "design-icon":
        return (("unresolved", "geometry_none_assembly_excluded")
                if ctl.get("class_name") in V39_GEOM_ASSEMBLY
                else ("inferred", "anchored_or_scan_inferred"))
    if conf == "證實":
        return "proven", "anchored_grammar_proven"
    if conf == "推定":
        return "inferred", "anchored_or_scan_inferred"
    if conf == "未解":
        return "unresolved", "geometry_evidence_unresolved"
    return "inferred", "source_unrecorded"


def caption_tier(ctl):
    cap = ctl.get("caption")
    if CONS_V32 \
            and _v32_mh3dbutn_ctl(ctl):
        return "inferred", "vbx-prop11-seq-partial（推定）"
    if cap is None:
        return "unresolved", "caption_none"
    # v26: caption_default 證據欄（缺存=描述子/設計預設，證實）
    if not MIRROR_V25 and ctl.get("caption_confidence") in ("證實", "預設證實"):
        src = str(ctl.get("caption_source"))
        if "absent-empty-proven" in src:
            return "proven", "caption_absent_empty_proven"
        return "proven", src + ("_empty" if cap == "" else "")
    src = ctl.get("caption_source")
    if src in ("ff00", "ff00-ff-u16", "menu-ff03", "ff00-seq",
               "vbx-prop11-seq", "vbx-prop15-seq", "vbx-prop22-seq",
               "vbx-prop33-seq", "vbx-prop0-seq"):
        return "proven", src + ("_empty" if cap == "" else "")
    if src:
        return "inferred", src
    return "inferred", "source_unrecorded"


def color_tiers(app, cls):
    app = app or {}
    conf = app.get("confidence") or {}
    present = [f for f in COLOR_FIELDS if app.get(f) is not None]
    defaults = [f for f in COLOR_FIELDS
                if app.get(f + "_default") is not None]
    if any(conf.get(f) == "證實" for f in present):
        parse = ("proven", "stored_proven_field")
    elif defaults:
        parse = ("proven", "default_proven_not_stored")
    elif present:
        parse = ("inferred", "stored_inferred_field_only")
    else:
        parse = ("unresolved", app.get("color_classification")
                 or "no_color_field")
    used = COLOR_USED.get(cls, ())
    if MIRROR_CONS_OLD and cls in NEW_COLOR_CLASSES_V31:
        used = ()  # v31D 新顏色槽, 保守口徑不計
    if CONS_V32 \
            and cls in NEW_COLOR_CLASSES_V32:
        used = ()  # v32D 新顏色槽, 保守口徑不計
    if cls == "Shape":
        used = ("back_color", "border_color", "fill_color")
    if any(app.get(f) is not None and conf.get(f) == "證實"
           for f in used):
        render = ("proven", "stored_color_used")
    elif not MIRROR_V25 and cls in NO_COLOR_TRANSPARENT and \
            app.get("color_classification") == "no_color_property" and \
            app.get("transparent_proven"):
        render = ("proven", "no_color_property_transparent_proven")
    elif any(f in defaults and not (
            f == "back_color" and cls in (
                "CommandButton", "Label", "Frame", "CheckBox",
                "OptionButton", "Image", "VBX:SSPanel", "VBX:SSFrame",
                "VBX:SSCommand", "VBX:Label3D", "VBX:MhThreed",
                "VBX:Mh3dLabel", "VBX:CGroupBox", "VBX:Spin",
                "VBX:HMeter", "VBX:MDIChild")) for f in used):
        render = ("proven", "default_color_used")
    elif any(app.get(f) is not None for f in used):
        render = ("inferred", "stored_inferred_used")
    elif defaults:
        render = ("inferred", "default_property_paint_inferred")
    else:
        render = ("inferred", "approx_hardcoded_palette")
    return parse + render


def measure(rows):
    M = collections.defaultdict(Metric)
    C = collections.Counter()
    for r in rows:
        if r.get("error"):
            C["errors"] += 1
            continue
        for form in r["forms"]:
            C["forms"] += 1
            fgeom = form.get("geometry")
            _fapp = form.get("appearance") or {}
            _pt, _pb, _rt, _rb = color_tiers(_fapp, "Label")
            M["color_parse"].add(_pt, _pb)
            if CONS_V38 and _v38_form_scale(_fapp):
                M["color_render"].add("inferred", "approx_hardcoded_form")
            elif CONS_V35 and "48" in (_fapp.get("props") or {}) \
                    and (_fapp.get("back_color") is not None
                         or _fapp.get("back_color_default") is not None):
                M["color_render"].add("inferred", "approx_hardcoded_form")
            elif fgeom and _fapp.get("back_color") is not None:
                M["color_render"].add(
                    "proven" if (_fapp.get("confidence") or {}).get(
                        "back_color") == "證實" else "inferred",
                    "parsed_form_back_color_used")
            elif fgeom and _fapp.get("back_color_default") is not None:
                M["color_render"].add("proven", "default_form_back_used")
            elif fgeom:
                M["color_render"].add("inferred", "approx_hardcoded_form")
            else:
                M["color_render"].add("unresolved", "form_not_drawn")
            ctls = form.get("controls") or []
            drawn = []
            for ctl in ctls:
                if is_ph(ctl):
                    continue
                cls = ctl.get("class_name") or ""
                geom = ctl.get("geometry")
                C["instances"] += 1
                if cls == "Menu":
                    C["menus"] += 1
                    tier, band = caption_tier(ctl)
                    M["caption_menu"].add(tier, band)
                    _menu = ctl.get("menu")
                    # v26: menu_evidence 證實子集（level0 選單列，
                    # caption/visible/enabled 皆證實且實際繪於選單列）
                    _mev = ctl.get("menu_evidence") or {}
                    if _menu and ctl.get("menu_level") is not None:
                        if not MIRROR_V25 and _mev.get("confidence") in ("證實", "預設證實") \
                                and not (MIRROR_CONS and _mev.get("basis_band") in NEW_BANDS):
                            M["menu_render"].add(
                                "proven", _mev.get("basis_band")
                                or "menu_bar_level0_state_proven")
                        else:
                            M["menu_render"].add(
                                "inferred",
                                "menu_bar_dropdown_drawn_state_inferred")
                    else:
                        M["menu_render"].add("unresolved", "menu_not_parsed")
                    continue
                if cls in NONVISUAL:
                    C["nonvisual"] += 1
                    continue
                C["visual"] += 1
                if geom:
                    drawn.append(ctl)
                if geom and geom[0] is not None and geom[1] is not None:
                    M["coord_control"].add(*geom_tier(ctl))
                else:
                    M["coord_control"].add(
                        "unresolved", "geometry_none_" + (cls or "unknown"))
                if geom and geom[2] is not None and geom[3] is not None \
                        and ((geom[2] > 0 and geom[3] > 0)
                             or ctl.get("line_points")):
                    M["size_control"].add(*geom_tier(ctl))
                elif geom:
                    M["size_control"].add("unresolved", "size_zero_or_missing")
                else:
                    M["size_control"].add(
                        "unresolved", "geometry_none_" + (cls or "unknown"))
                if cls in CAPTION_BEARING:
                    tier, band = caption_tier(ctl)
                    M["caption_parse"].add(tier, band)
                    if tier == "unresolved" and geom:
                        M["caption_control"].add(
                            "inferred", "name_label_fallback_approx")
                    elif tier == "unresolved":
                        M["caption_control"].add("unresolved", "not_drawn")
                    else:
                        M["caption_control"].add(tier, band)
                _app = ctl.get("appearance") or {}
                _pt, _pb, _rt, _rb = color_tiers(_app, cls)
                M["color_parse"].add(_pt, _pb)
                if geom:
                    _cev = ctl.get("color_evidence") or {}
                    if CONS_V35 and _v35_rescue_ctl(ctl):
                        M["color_render"].add("unresolved", "not_drawn")
                    elif CONS_V35 and cls == "Data":
                        M["color_render"].add(
                            "inferred", "approx_hardcoded_palette")
                    elif CONS_V39 and cls in V39_GEOM_ASSEMBLY:
                        M["color_render"].add(
                            "unresolved", "not_drawn")
                    elif CONS_V39 and cls in V39_COLOR_CLASSES:
                        M["color_render"].add(
                            "inferred", "approx_hardcoded_palette")
                    elif CONS_V40 and cls == "VBX:Mh3dCalendar":
                        M["color_render"].add(
                            "inferred", "approx_hardcoded_palette")
                    elif _rt == "inferred" and not MIRROR_V25 and \
                            _cev.get("basis_band") in (
                                NEW_BANDS_V29 | NEW_BANDS_V31) \
                            and not (MIRROR_CONS and
                                     _cev.get("basis_band")
                                     in NEW_BANDS) \
                            and not (MIRROR_CONS_OLD
                                     and _v31_grammar_ctl(ctl)) \
                            and not (CONS_V32
                                     and (cls in V32_GRAMMAR_CLASSES
                                          or _v32_mh3dbutn_ctl(ctl)
                                          or _v32_combo_ctl(ctl)
                                          or cls == "VBX:Gauge")):
                        M["color_render"].add(
                            "proven", _cev.get("basis_band"))
                    elif _rb == "approx_hardcoded_palette" and cls in (
                            "VBX:SSPanel", "VBX:MhThreed") and \
                            (ctl.get("vbx") or {}).get("color03"):
                        M["color_render"].add(
                            "inferred", "vbx_color03_fallback_used")
                    elif CONS_V35 and _v35_rescue_ctl(ctl):
                        M["color_render"].add("unresolved", "not_drawn")
                    elif CONS_V35 and cls == "Data":
                        M["color_render"].add(
                            "inferred", "approx_hardcoded_palette")
                    elif CONS_V38 and _rt == "proven" and \
                            _v38_grammar_ctl(ctl):
                        M["color_render"].add(
                            "inferred", "approx_hardcoded_palette")
                    elif CONS_V37 and _rt == "proven" and \
                            _v37_grammar_ctl(ctl):
                        M["color_render"].add(
                            "inferred", "approx_hardcoded_palette")
                    elif CONS_V36 and _rt == "proven" and cls in (
                            "VBX:MhTool", "VBX:Mh3dCalendar",
                            "VBX:GRAPH"):
                        M["color_render"].add(
                            "inferred", "approx_hardcoded_palette")
                    elif CONS_V34 and _rt == "proven" \
                            and _v34_grammar_ctl(ctl):
                        M["color_render"].add(
                            "inferred", "approx_hardcoded_palette")
                    elif CONS_V32 \
                            and _rt == "proven" and (
                                cls == "VBX:Gauge"
                                or _v32_mh3dbutn_ctl(ctl)
                                or _v32_combo_ctl(ctl)):
                        # v32D 文法走完連帶顏色證實, 保守排除
                        M["color_render"].add(
                            "inferred", "approx_hardcoded_palette")
                    else:
                        M["color_render"].add(_rt, _rb)
                else:
                    M["color_render"].add("unresolved", "not_drawn")
                if cls in TEXT_BEARING:
                    _fd = _app.get("font") or ctl.get("font_detail")
                    _fconf = (_app.get("confidence") or {}).get("font")
                    _fdefault = _app.get("font_default")
                    if _fd:
                        M["font_name_parse"].add(
                            "proven", "parsed_font_name_size")
                    elif _fdefault:
                        M["font_name_parse"].add(
                            "proven", "default_font_name_size_proven")
                    elif ctl.get("font"):
                        M["font_name_parse"].add(
                            "inferred", "font_name_0x0c_scan_only")
                    else:
                        M["font_name_parse"].add(
                            "unresolved", "font_name_none")
                    _fev = ctl.get("font_evidence") or {}
                    if CONS_V35 and _v35_rescue_ctl(ctl):
                        M["font_render"].add("unresolved", "not_drawn")
                    elif geom and not _fd and not MIRROR_V25 and \
                            _fev.get("basis_band") in (
                                NEW_BANDS_V28 | NEW_BANDS_V29
                                | NEW_BANDS_V30 | NEW_BANDS_V32
                                | NEW_BANDS_V37) \
                            and not (CONS_V37 and _fev.get(
                                "basis_band") in NEW_BANDS_V37) \
                            and not (CONS_V37
                                     and _v37_grammar_ctl(ctl)) \
                            and not (MIRROR_CONS and
                                     _fev.get("basis_band")
                                     in NEW_BANDS) \
                            and not (MIRROR_CONS_OLD
                                     and cls == "ComboBox"
                                     and _fev.get("basis_band")
                                     == "font_no_glyphs_text_"
                                        "empty_proven"
                                     and str(ctl.get("text_source"))
                                     .startswith(
                                         "text-absent-empty")) \
                            and not (MIRROR_CONS_OLD
                                     and _v31_grammar_ctl(ctl)) \
                            and not (CONS_V32
                                     and (_v32_mh3dbutn_ctl(ctl)
                                          or _v32_combo_ctl(ctl))):
                        # v28D: 空 caption 證實無字形, 字型無效應
                        M["font_render"].add(
                            "proven", _fev.get("basis_band"))
                    elif geom and _fd and _fconf == "證實" and not MIRROR_V25 \
                            and not (CONS_V34 and _v34_grammar_ctl(ctl)) \
                            and not (CONS_V37 and _v37_grammar_ctl(ctl)) \
                            and not (CONS_V36 and cls in (
                                "VBX:Mh3dCalendar", "VBX:vsPrinter",
                                "VBX:VideoSoftIndexTab")):
                        # v26: 解析字型名/大小/樣式證實且 GUI 實際
                        # 套用（字族替代度量近似，子帶明標）
                        M["font_render"].add(
                            "proven",
                            "parsed_font_used_family_substituted")
                    elif geom and _fdefault and _fconf == "預設證實" and not MIRROR_V25:
                        M["font_render"].add(
                            "proven",
                            "default_font_used_family_substituted")
                    elif geom and _fd:
                        M["font_render"].add(
                            "inferred",
                            "parsed_font_used_family_substituted_"
                            "style_proven")
                    elif geom:
                        M["font_render"].add(
                            "inferred", "approx_hardcoded_no_parsed_font")
                    else:
                        M["font_render"].add("unresolved", "not_drawn")
                if cls not in BORDER_EXCLUDE:
                    _bs = _app.get("border_style")
                    _aconf = _app.get("confidence") or {}
                    _bconf = _aconf.get("border_style")
                    _bev = BEVEL_FIELDS.get(cls, ())
                    _bev_proven = bool(_bev) and all(
                        _aconf.get(_f) in ("證實", "預設證實")
                        for _f in _bev)
                    _bev_any = any(_app.get(_f) is not None
                                   or _app.get(_f + "_default") is not None
                                   for _f in _bev)
                    M["border_parse"].add(
                        "proven" if _bconf in ("證實", "預設證實")
                        or _bev_proven
                        else "inferred" if _bs is not None or _bev_any
                        else "unresolved",
                        "stored_proven" if _bconf == "證實"
                        else "default_proven" if _bconf == "預設證實"
                        else "bevel_stored_or_default_proven"
                        if _bev_proven
                        else "parsed_border_style_inferred"
                        if _bs is not None or _bev_any
                        else "border_style_not_stored_or_unparsed")
                    if CONS_V35 and _v35_rescue_ctl(ctl):
                        M["border_render"].add("unresolved", "not_drawn")
                    elif CONS_V39 and cls in V39_GEOM_ASSEMBLY:
                        M["border_render"].add(
                            "unresolved", "not_drawn")
                    elif CONS_V39 and cls in (
                            "VBX:VBMsg", "VBX:VideoSoftAwk"):
                        M["border_render"].add(
                            "inferred",
                            "approx_hardcoded_per_class")
                    elif CONS_V38 and (_v38_grammar_ctl(ctl)
                                       or cls in (
                                           "VBX:Mh3dCalendar",
                                           "VBX:VideoSoftIndexTab")):
                        M["border_render"].add(
                            "inferred", "approx_hardcoded_per_class")
                    elif CONS_V37 and _v37_grammar_ctl(ctl):
                        M["border_render"].add(
                            "inferred", "approx_hardcoded_per_class")
                    elif CONS_V36 and cls in (
                            "VBX:MhTool", "VBX:Mh3dCalendar"):
                        M["border_render"].add(
                            "inferred", "approx_hardcoded_per_class")
                    elif CONS_V35 and cls == "Data":
                        M["border_render"].add(
                            "inferred", "approx_hardcoded_per_class")
                    elif geom and cls in BORDER_STYLE_CLASSES and \
                            _bconf in ("證實", "預設證實") and not (
                                CONS_V34 and _v34_grammar_ctl(ctl)) and not (
                                MIRROR_CONS_OLD
                                and _v31_grammar_ctl(ctl)) and not (
                                CONS_V32
                                and cls in ("VBX:SSDir", "VBX:SSFile",
                                            "VBX:MhFileList",
                                            "VBX:csPicture")):
                        M["border_render"].add(
                            "proven",
                            "stored_border_used" if _bs is not None
                            else "default_border_used")
                    elif geom and _bev_proven and not (
                            MIRROR_CONS_OLD and _v31_grammar_ctl(ctl)) \
                            and not (CONS_V32
                                     and cls == "VBX:SSMenu"):
                        M["border_render"].add(
                            "proven", "bevel_effective_value_used")
                    elif geom and not MIRROR_V25 and cls in FIXED_CHROME and \
                            _app.get("fixed_chrome_proven") and not (
                                MIRROR_CONS_OLD
                                and _v31_grammar_ctl(ctl)) and not (
                                CONS_V32 and _v32_combo_ctl(ctl)):
                        M["border_render"].add(
                            "proven", "fixed_windows_chrome_proven")
                    elif geom and not MIRROR_V25 and \
                            (ctl.get("border_evidence") or {}).get(
                                "basis_band") in (
                                NEW_BANDS_V29 | NEW_BANDS_V30
                                | NEW_BANDS_V31 | NEW_BANDS_V37
                                | NEW_BANDS_V40) \
                            and not (CONS_V40 and (ctl.get(
                                "border_evidence") or {}).get(
                                "basis_band") in NEW_BANDS_V40) \
                            and not (CONS_V37 and (ctl.get(
                                "border_evidence") or {}).get(
                                "basis_band") in NEW_BANDS_V37) \
                            and not (MIRROR_CONS and
                                     (ctl.get("border_evidence")
                                      or {}).get("basis_band")
                                     in NEW_BANDS) \
                            and not (MIRROR_CONS_OLD
                                     and cls == "VBX:MhInvisible") \
                            and not (MIRROR_CONS_OLD
                                     and _v31_grammar_ctl(ctl)) \
                            and not (CONS_V32
                                     and (cls in V32_GRAMMAR_CLASSES
                                          or _v32_mh3dbutn_ctl(ctl))):
                        M["border_render"].add(
                            "proven",
                            (ctl.get("border_evidence") or {}).get(
                                "basis_band"))
                    elif geom:
                        M["border_render"].add(
                            "inferred", "approx_hardcoded_per_class")
                    else:
                        M["border_render"].add("unresolved", "not_drawn")
                if geom and CONS_V39 and cls in V39_GEOM_ASSEMBLY:
                    M["zorder_instance"].add("unresolved", "not_drawn")
                elif geom and CONS_V35 and _v35_rescue_ctl(ctl):
                    M["zorder_instance"].add("unresolved", "not_drawn")
                elif geom:
                    _zev = ctl.get("zorder_evidence") or {}
                    if not MIRROR_V25 and _zev.get("confidence") in ("證實", "預設證實") \
                            and not (MIRROR_CONS and _zev.get("basis_band") in NEW_BANDS) \
                            and not (CONS_V34 and (_zev.get("basis_band") in NEW_BANDS_V34 or _v34_grammar_ctl(ctl))) \
                            and not (CONS_V35 and (_zev.get("basis_band") in NEW_BANDS_V35 or cls == "Data")) \
                            and not (CONS_V36 and (_zev.get("basis_band") in NEW_BANDS_V36 or (_v36_grammar_ctl(ctl) and _zev.get("basis_band") == "ancestor_descendant_z_proven"))) \
                            and not (CONS_V37 and (_zev.get("basis_band") in NEW_BANDS_V37 or (_v37_grammar_ctl(ctl) and (_zev.get("basis_band") == "not_drawn_z_irrelevant" or (_zev.get("basis_band") == "ancestor_descendant_z_proven" and cls == "VBX:MhInput"))))) \
                            and not (MIRROR_CONS_OLD and _v31_grammar_ctl(ctl)
                                     and _zev.get("basis_band")
                                     == "not_drawn_z_irrelevant") \
                            and not (CONS_V38
                                     and _zev.get("basis_band")
                                     == "not_drawn_z_irrelevant"
                                     and cls in ("VBX:VideoSoftAwk",
                                                 "VBX:vsPrinter")):
                        M["zorder_instance"].add(
                            "proven", _zev.get("basis_band")
                            or "zorder_evidence_proven")
                    else:
                        M["zorder_instance"].add(
                            "inferred", "record_order_z_index_assigned")
                else:
                    M["zorder_instance"].add("unresolved", "not_drawn")
                if cls.startswith("VBX:"):
                    M["vbx_appearance"].add(
                        "inferred" if geom else "unresolved",
                        "vbx_kind_approx_drawn" if geom else "not_drawn")
            # pictures
            def pic_item(pic, mode, target, owner):
                if pic.get("sentinel"):
                    C["picture_sentinel"] += 1
                    return
                C["pictures"] += 1
                payload = pic.get("payload_present", True)
                if mode and payload and pic.get("decode_ok"):
                    nat = (pic["width"] * 15, pic["height"] * 15) \
                        if pic.get("width") else None
                    if pic.get("prop") == 0x2B:
                        if pic.get("_dragicon_clean_not_drawn") \
                                and not MIRROR_V25 and not (
                                    MIRROR_CONS and
                                    "dragicon_clean_not_drawn_proven"
                                    in NEW_BANDS):
                            # v29D: clean 預覽不繪 DragIcon
                            # (extras 僅除錯模式), 模式無效應
                            M["picture_mode"].add(
                                "proven",
                                "dragicon_clean_not_drawn_proven")
                        else:
                            M["picture_mode"].add(
                                "inferred",
                                "dragicon_inset_badge_inferred")
                    elif pic.get("decode_partial"):
                        M["picture_mode"].add(
                            "inferred", "partial_decode_drawn_" + owner)
                    elif owner == "Image":
                        M["picture_mode"].add(
                            "proven", "image_stretch_flag_proven_" + mode)
                    elif owner == "PictureBox":
                        M["picture_mode"].add(
                            "proven", "picturebox_crop_or_metafile_proven")
                    elif owner == "form_icon" and not CONS_V34 and not (
                            CONS_V38 and _v38_form_scale(_fapp)) and not (
                            CONS_V35 and "48" in (_fapp.get("props") or {})) and (
                            (_fapp.get("control_box") is False
                             and (_fapp.get("confidence") or {}).get(
                                 "control_box") == "證實")
                            or (_fapp.get("border_style") == 0
                                and (_fapp.get("confidence") or {}).get(
                                    "border_style") == "證實")):
                        M["picture_mode"].add(
                            "proven",
                            "form_icon_controlbox_not_drawn_proven")
                    elif owner == "form_picture":
                        M["picture_mode"].add(
                            "proven", "form_picture_crop_no_tile_proven")
                    elif nat and target and nat == tuple(target):
                        M["picture_mode"].add(
                            "proven", "mode_irrelevant_equal_size")
                    elif owner == "VBX:PictureClip":
                        M["picture_mode"].add(
                            "inferred",
                            "pictureclip_rows_cols_proven_cell_inferred")
                    elif owner == "VBX:SSRibbon":
                        if pic.get("_ssribbon_autosize") in (0, 1, 2) and \
                                not MIRROR_V25 and not (
                                    MIRROR_CONS and
                                    "ssribbon_autosize_stored_proven"
                                    in NEW_BANDS) and not (
                                    MIRROR_CONS_OLD
                                    and pic.get("_ssribbon_v31d")):
                            M["picture_mode"].add(
                                "proven",
                                "ssribbon_autosize_stored_proven")
                        else:
                            M["picture_mode"].add(
                                "inferred", "ssribbon_crop_inferred")
                    else:
                        M["picture_mode"].add(
                            "inferred",
                            f"approx_mode_assumed_{mode}_{owner}")
                else:
                    M["picture_mode"].add(
                        "unresolved",
                        "not_drawn" if not mode
                        else "decode_or_payload_fail")
            for pic in form.get("pictures") or []:
                if pic.get("prop") == 0x21:
                    pic_item(pic, "crop" if fgeom else None,
                             (fgeom[2], fgeom[3]) if fgeom else None,
                             "form_picture")
                elif pic.get("prop") == 0x23:
                    pic_item(pic, "fit", (240, 240), "form_icon")
                else:
                    pic_item(pic, None, None, "form_other_prop")
            for ctl in ctls:
                if is_ph(ctl):
                    continue
                pics = ctl.get("pictures") or []
                cls = ctl.get("class_name") or ""
                geom = ctl.get("geometry")
                first = next((p for p in pics
                              if p.get("payload_present", True)
                              and not p.get("sentinel")), None)
                for pic in pics:
                    if cls == "VBX:SSRibbon":
                        pic["_ssribbon_autosize"] = (
                            ctl.get("picture_mode") or {}).get(
                                "autosize")
                        pic["_ssribbon_v31d"] = bool(
                            (ctl.get("picture_mode") or {}).get(
                                "autosize_v31d"))
                    pic["_dragicon_clean_not_drawn"] = bool(
                        (ctl.get("picture_mode") or {}).get(
                            "dragicon_clean_not_drawn"))
                    mode = None
                    if geom and pic is first and (
                            cls in PICTURE_DRAW or cls.startswith("VBX:")):
                        _pm = ctl.get("picture_mode") or {}
                        if cls == "Image":
                            mode = "stretch" if _pm.get("stretch") else "crop"
                        elif _pm.get("mode") == "stretch-metafile":
                            mode = "stretch"
                        else:
                            mode = "crop"
                    elif geom and pic.get("payload_present", True) and \
                            cls in PICTURE_DRAW:
                        mode = "inset"
                    pic_item(pic, mode,
                             (geom[2], geom[3]) if geom else None,
                             cls or "unknown")
    metrics = {k: M[k].to_dict() for k in sorted(M)}
    hs = [metrics[k] for k in HEADLINE]
    pooled_p = sum(h["proven"] for h in hs)
    pooled_d = sum(h["denominator"] for h in hs)
    composite = {
        "equal_weight_proven_pct": round(
            sum(h["proven_pct"] for h in hs) / len(hs), 2),
        "equal_weight_coverage_pct": round(
            sum(h["coverage_pct"] for h in hs) / len(hs), 2),
        "pooled_proven_pct": round(100.0 * pooled_p / pooled_d, 2),
        "pooled_proven": pooled_p, "pooled_denominator": pooled_d}
    return {"counters": dict(sorted(C.items())), "metrics": metrics,
            "composite": composite}


if __name__ == "__main__":
    rows = pickle.load(open(sys.argv[1], "rb"))
    label = sys.argv[2] if len(sys.argv) > 2 else ""
    out = measure(rows)
    print(label, "samples", len(rows), "counters", out["counters"])
    for k in HEADLINE:
        m = out["metrics"][k]
        print(f"  {k:18s} denom={m['denominator']:5d} "
              f"proven={m['proven']} ({m['proven_pct']}%) "
              f"inferred={m['inferred']} unresolved={m['unresolved']} "
              f"coverage={m['coverage_pct']}%")
        print(f"    {m['breakdown']}")
    print("composite", out["composite"])
    if len(sys.argv) > 3:
        json.dump(out, open(sys.argv[3], "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
