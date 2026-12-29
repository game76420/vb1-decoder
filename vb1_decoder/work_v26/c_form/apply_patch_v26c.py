#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v26 C 路 patch 套用：對指定目錄 vb1_decoder.py/vb1_gui.py 原地修改。
用法 apply_patch_v26c.py <pkg_dir>。基線=v25 整合主程式。
共用段兩檔同步；GUI 繪製段只改 vb1_gui.py。每處 assert 命中數。"""
import os, sys
PKG = os.path.abspath(sys.argv[1])

SHARED = [
    # 1. VBX extra 欄位表（Font3D/Flood/ShadowColor，MODEL PROPINFO
    #    預設 + enum 字串證據，probe_threed_v26/probe_vbx2_v26）
    ("""_FP_BEVEL_MAP = {""",
     """# 第二十六輪 C：VBX 外觀 extra 槽（THREED.VBX MODEL PROPINFO
# +8 預設、+12 enum 字串表實測）：Font3D 0None/1Raised-light/
# 2Raised-heavy/3Inset-light/4Inset-heavy；SSPanel FloodType
# 0None/1L->R/2R->L/3T->B/4B->T/5Circle、FloodPercent 預設0、
# FloodShowPct 預設1、ShadowColor 0DarkGrey/1Black。舊版全忽略，
# Font3D 非零 394 例（92 支）文字陰影缺失。
_FP_VBX_EXTRA_MAP = {
    "VBX:SSPanel": {"flood_type": (30, 0), "flood_percent": (32, 0),
                    "shadow_color": (33, 0), "flood_show_pct": (34, 1),
                    "font3d": (35, 0)},
    "VBX:SSCommand": {"font3d": (29, 0)},
    "VBX:SSFrame": {"shadow_color": (24, 0), "font3d": (25, 0)},
    "VBX:SSCheck": {"font3d": (26, 0)},
    "VBX:SSOption": {"font3d": (26, 0)},
}
# 第二十六輪 C：固定 Windows chrome 類別（runtime propmap 無
# BorderStyle 槽，邊框由標準視窗類別樣式決定：Button 斜邊、
# Frame=BS_GROUPBOX、ListBox/ComboBox/Dir/Drive/FileListBox
# WS_BORDER、ScrollBar 固定框；GUI 已照此繪製）。文法走完才
# 標 fixed_chrome_proven，量測另列子帶（鏡像升版揭露）。
_FP_FIXED_CHROME = {"CommandButton", "Frame", "ListBox", "ComboBox",
                    "DriveListBox", "DirListBox", "FileListBox",
                    "HScrollBar", "VScrollBar"}
_FP_BEVEL_MAP = {""", 1),
    # 2. appearance: font_default（推定）+ transparent/fixed chrome
    ("""    else:
        out["font"] = None
        conf["font"] = "未解"
        conf["font_style"] = "未解\"""",
     """    else:
        out["font"] = None
        conf["font"] = "未解"
        conf["font_style"] = "未解"
    # 第二十六輪 C：字型缺存預設（推定不計證實）。文法走完且
    # 字型槽缺席=未儲存；預設名/大小證據：VB2/VB3 runtime
    # Helv->MS Sans Serif 別名表、GUI 既有 8.25pt 假設、缺存
    # Label 高度中位 255 twips。但儲存值含 MS Sans Serif
    # 8.25/regular 262 例（92 支），序列化非單純等值省略，
    # 故 font_default 只標推定，font_render 證實僅限解析字型。
    out["font_default"] = None
    if out["font"] is None and ok and cls in _FP_FONT_PROP:
        out["font_default"] = {
            "name": "MS Sans Serif", "size": 8.25, "flag": 0,
            "bold": False, "italic": False, "underline": False,
            "strikethrough": False, "style_bits": 0, "flag_high": 0}
        conf["font"] = "預設推定"
        conf["font_style"] = "預設推定"
    # 第二十六輪 C：Image 無 BackColor/ForeColor 屬性（runtime
    # 類別表），底透明為證實呈現（v25 已改透明繪製，量測鏡像
    # 仍計 approx）；固定 chrome 見 _FP_FIXED_CHROME。
    out["transparent_proven"] = bool(
        cls == "Image" and ok
        and out.get("color_classification") == "no_color_property")
    out["fixed_chrome_proven"] = bool(cls in _FP_FIXED_CHROME and ok)""", 1),
    # 3. appearance: VBX extra 欄位解析（接 bevel 迴圈後）
    ("""    # 第二十四輪 C：Label WordWrap=30/AutoSize=25、TextBox""",
     """    # 第二十六輪 C：VBX extra（Font3D/Flood/ShadowColor；
    # stored+走完=證實、缺存+走完=預設證實、其餘未解）。
    # FloodColor 為顏色槽（pid31，PROPINFO 預設 0x00FF0000
    # =VB BGR 藍），另以 hex 欄位呈現。
    for _fld, (_pid, _dflt) in _FP_VBX_EXTRA_MAP.get(cls, {}).items():
        if _pid in props:
            out[_fld] = props[_pid]
            out[_fld + "_default"] = None
            out[_fld + "_source"] = "stored"
            conf[_fld] = base
        elif ok:
            out[_fld] = None
            out[_fld + "_default"] = _dflt
            out[_fld + "_source"] = "default"
            conf[_fld] = "預設證實"
        else:
            out[_fld] = None
            out[_fld + "_default"] = None
            out[_fld + "_source"] = "none"
            conf[_fld] = "未解"
    if cls == "VBX:SSPanel":
        _fc = props.get(31)
        out["flood_color"] = _fp_color_hex(_fc) if _fc is not None \\
            else None
        out["flood_color_default"] = (
            None if _fc is not None else
            _fp_color_hex(0x00FF0000) if ok else None)
        conf["flood_color"] = base if _fc is not None else (
            "預設證實" if ok else "未解")
    # 第二十四輪 C：Label WordWrap=30/AutoSize=25、TextBox""", 1),
    # 4. caption absent-empty 證實（VB2/VB3 空 caption 省略序列化）
    ("""    out = dict(caption=None, caption_source=None, class_code=None,""",
     """    out = dict(caption=None, caption_source=None,
               caption_confidence=None, class_code=None,""", 1),
    ("""        if isinstance(_val, str):
            out["caption"] = _val
            out["caption_source"] = (
                "ff00-seq" if _cap_pid == 0 else
                f"vbx-prop{_cap_pid}-seq")
        elif out["class_name"].startswith("VBX:SS"):
            out["caption"] = ""
            out["caption_source"] = (
                f"vbx-prop{_cap_pid}-absent-empty（推定）")
        else:
            out["caption_source"] = "prop00-absent-seq（未儲存）\"""",
     """        if isinstance(_val, str):
            out["caption"] = _val
            out["caption_source"] = (
                "ff00-seq" if _cap_pid == 0 else
                f"vbx-prop{_cap_pid}-seq")
            out["caption_confidence"] = "證實"
        else:
            # 第二十六輪 C 定案：VB2/VB3 caption 缺存=空字串
            # （預設證實）。92 支普查：VB2/VB3 已存 caption
            # 4,330 例空字串 0 例、等於控制項名 186 例照存，
            # 證明序列化僅省略空 caption；舊版 intrinsic
            # 以控制項名冒充 caption（Label1/Twoscorebox 等
            # 875 例）為視覺缺陷，runtime 應為空白待程式設定。
            # VB1 恆儲存 caption（含空 196 例），缺存不入此路。
            out["caption"] = ""
            out["caption_source"] = (
                f"caption-absent-empty-proven"
                f"（prop{_cap_pid} 缺存，空 caption 省略序列化）")
            out["caption_confidence"] = "預設證實\"""", 1),
    # 5. z-order 證據：無重疊子集證實（z 無視覺效應）+ clean 重疊計數
    ("""    drawn = [c for c in controls if c.get("geometry")]
    sibling_counter = {}""",
     """    drawn = [c for c in controls if c.get("geometry")]
    # 第二十六輪 C：clean 繪製集（可見、非表單外停放）重疊計數。
    # 與任一 clean 控制項皆不重疊者，z-order 對繪製結果無效應，
    # 計證實子帶 no_overlap_z_irrelevant（同 picture_mode
    # mode_irrelevant_equal_size 先例）；有重疊者維持記錄序推定
    # （無顯式 z 欄、runtime 建立序未直接證實，不灌分）。
    def _clean(c):
        _a = c.get("appearance") or {}
        return bool(c.get("geometry")
                    and _a.get("visible") is not False
                    and not c.get("outside_form_full")
                    and c.get("class_name") not in (
                        "Menu", "Timer", "VBX:CommonDialog"))
    _clean_drawn = [c for c in controls if _clean(c)]
    sibling_counter = {}""", 1),
    ("""        app = ctl.get("appearance") or {}
        ctl["zorder_evidence"] = {""",
     """        app = ctl.get("appearance") or {}
        _overlap_clean = 0
        if geom and _clean(ctl):
            for other in _clean_drawn:
                if other is ctl:
                    continue
                og = other.get("geometry_abs") or other["geometry"]
                if min(geom[0] + geom[2], og[0] + og[2]) > \\
                        max(geom[0], og[0]) and \\
                        min(geom[1] + geom[3], og[1] + og[3]) > \\
                        max(geom[1], og[1]):
                    _overlap_clean += 1
        _z_proven = bool(geom and _clean(ctl)
                         and _overlap_clean == 0)
        ctl["zorder_evidence"] = {""", 1),
    ("""            "overlap_count": overlap,
            "confidence": "推定",
            "basis": ("記錄序=繪製序（無顯式 z 欄位；容器樹"
                      "深度優先序列化，同層序/父子序有結構證據）"),""",
     """            "overlap_count": overlap,
            "overlap_clean_count": _overlap_clean,
            "confidence": "證實" if _z_proven else "推定",
            "basis_band": ("no_overlap_z_irrelevant" if _z_proven
                           else "record_order_inferred"),
            "basis": ("與 clean 繪製集無重疊，z-order 對繪製"
                      "結果無效應（第二十六輪 C）" if _z_proven
                      else "記錄序=繪製序（無顯式 z 欄位；容器樹"
                      "深度優先序列化，同層序/父子序有結構證據）"),""", 1),

    # 5b. menu 證據 helper（VB1/VB2/VB3 共用）+ VB1 呼叫點
    ("""def _fp_zorder_evidence(controls):""",
     """def _fp_menu_evidence(controls):
    \"\"\"第二十六輪 C：選單證據分級（原地寫 menu_evidence）。
    level0 選單列：caption 已存（menu-ff03/menu-array-03，或
    menu-stream 非分隔非缺席）、Visible/Enabled 證實或預設
    證實（v25 描述子）、Visible 非 False 且繪於選單列者計
    證實；下拉階層 pop 演算法與 Win3.1 chrome 近似維持推定。\"\"\"
    for _c in controls:
        _m = _c.get("menu") or {}
        if _c.get("class_name") != "Menu" or not _m:
            continue
        _src = _c.get("caption_source") or ""
        _cap_stored = _src in ("menu-ff03", "menu-array-03") or (
            _src.startswith("menu-stream")
            and not _m.get("caption_absent")
            and (_c.get("caption") or "") not in ("", "-"))
        _bar = bool((_c.get("menu_level") or 0) == 0 and _cap_stored
                    and _m.get("visible") is not False
                    and _m.get("visible_confidence") in (
                        "證實", "預設證實")
                    and _m.get("enabled_confidence") in (
                        "證實", "預設證實"))
        _c["menu_evidence"] = {
            "confidence": "證實" if _bar else "推定",
            "basis_band": ("menu_bar_level0_state_proven" if _bar
                           else "menu_dropdown_hierarchy_inferred"),
            "basis": ("選單列 caption/Visible/Enabled 證實且繪於"
                      "選單列（第二十六輪 C）" if _bar else
                      "階層 pop 演算法/chrome 近似推定")}
    return controls


def _fp_zorder_evidence(controls):""", 1),
    ("""    _fp_zorder_evidence(controls)
    head_pics = [_fp_picture_meta(p, with_payload=True)""",
     """    _fp_menu_evidence(controls)  # 第二十六輪 C
    _fp_zorder_evidence(controls)
    head_pics = [_fp_picture_meta(p, with_payload=True)""", 1),
]

GUI_ONLY = [
    # G1. _preview_font 用 font_default（推定預設，呈現同舊假設）
    ("""        _fd = (app or {}).get("font")""",
     """        _fd = (app or {}).get("font") or \\
            (app or {}).get("font_default")""", 1),
    # G2. Font3D 文字陰影 helper（_draw_control 前插入方法）
    ("""    def _draw_control(self, canvas, ctl, ox, oy, scale):""",
     """    def _draw_text3d(self, canvas, x, y, text, font, fill,
                     font3d, anchor="center", justify=None,
                     tag=None):
        \"\"\"第二十六輪 C：THREED Font3D 文字效果（enum 證據
        probe_threed_v26：1 Raised-light/2 Raised-heavy/
        3 Inset-light/4 Inset-heavy；舊版忽略，394 例缺陰影）。
        Raised 陰影在右下（灰/黑）、Inset 高光在右下（白），
        heavy 偏移 2px 且陰影較深（近似明標）。\"\"\"
        if font3d:
            _off = 2 if font3d in (2, 4) else 1
            _shadow = ("#808080" if font3d == 1 else
                       "#404040" if font3d == 2 else "white")
            canvas.create_text(
                x + _off, y + _off, anchor=anchor, text=text,
                font=font, fill=_shadow, justify=justify, tags=tag)
        canvas.create_text(x, y, anchor=anchor, text=text, font=font,
                           fill=fill, justify=justify, tags=tag)

    def _draw_control(self, canvas, ctl, ox, oy, scale):""", 1),
    # G3. SSPanel Flood 填充 + Font3D（caption 繪製前插入 flood）
    ("""            _bevel_rect(x0, y0, x1, y1, _bo)""",
     """            # 第二十六輪 C：SSPanel Flood（FloodType enum 證據
            # probe_threed_v26；FloodPercent 缺存預設 0 時不填，
            # 語料 FloodType 非零僅 4 例且 Percent 未存，runtime
            # 多由程式設定；有 Percent 值時依方向填 FloodColor）
            _ft = app.get("flood_type")
            if _ft is None:
                _ft = app.get("flood_type_default") or 0
            _fpct = app.get("flood_percent")
            if _fpct is None:
                _fpct = app.get("flood_percent_default") or 0
            if _ft and _fpct:
                _frac = max(0.0, min(1.0, _fpct / 100.0))
                _fc = app.get("flood_color") or \
                    app.get("flood_color_default") or "#0000ff"
                if _ft == 1:
                    _fr = (x0, y0, x0 + (x1 - x0) * _frac, y1)
                elif _ft == 2:
                    _fr = (x1 - (x1 - x0) * _frac, y0, x1, y1)
                elif _ft == 3:
                    _fr = (x0, y0, x1, y0 + (y1 - y0) * _frac)
                elif _ft == 4:
                    _fr = (x0, y1 - (y1 - y0) * _frac, x1, y1)
                else:
                    _fr = None
                if _fr:
                    canvas.create_rectangle(*_fr, fill=_fc,
                                            outline="", tags=tag)
            _bevel_rect(x0, y0, x1, y1, _bo)""", 1),
    # G4. SSPanel caption Font3D
    ("""                canvas.create_text(
                    _tx, _ty, anchor=_anc,
                    text=self._wrap_clip(caption, font,
                                         max(x1 - x0 - 8, 1),
                                         max(y1 - y0 - 6, 1)),
                    font=font, fill=fore, justify=_just, tags=tag)""",
     """                _f3d = app.get("font3d")
                if _f3d is None:
                    _f3d = app.get("font3d_default") or 0
                self._draw_text3d(
                    canvas, _tx, _ty,
                    self._wrap_clip(caption, font,
                                    max(x1 - x0 - 8, 1),
                                    max(y1 - y0 - 6, 1)),
                    font, fore, _f3d, anchor=_anc, justify=_just,
                    tag=tag)""", 1),
    # G5. SSFrame caption Font3D + ShadowColor 框色
    ("""            canvas.create_rectangle(x0, y0 + 6, x1, y1, fill="",
                                    outline="#808080", tags=tag)""",
     """            # 第二十六輪 C：ShadowColor enum 0=DarkGrey/1=Black
            _shc = app.get("shadow_color")
            if _shc is None:
                _shc = app.get("shadow_color_default") or 0
            canvas.create_rectangle(
                x0, y0 + 6, x1, y1, fill="",
                outline="black" if _shc == 1 else "#808080",
                tags=tag)""", 1),
    ("""                canvas.create_text(
                    _bx + 4, y0 + 6, anchor="w", text=_txt,
                    font=font, fill=fore, tags=tag)""",
     """                _f3d = app.get("font3d")
                if _f3d is None:
                    _f3d = app.get("font3d_default") or 0
                self._draw_text3d(canvas, _bx + 4, y0 + 6, _txt,
                                  font, fore, _f3d, anchor="w",
                                  tag=tag)""", 1),
    # G6. SSCommand Font3D（NEDWORLD 方向按鈕 115 例 Inset-light）
    ("""            canvas.create_text(
                (x0 + x1) / 2, (y0 + y1) / 2,
                text=self._clip_single(label, font, x1 - x0 - 6),
                font=font, fill=fore, tags=tag)
        elif cls in ("VBX:SSCheck", "VBX:SSOption"):""",
     """            _f3d = app.get("font3d")
            if _f3d is None:
                _f3d = app.get("font3d_default") or 0
            self._draw_text3d(
                canvas, (x0 + x1) / 2, (y0 + y1) / 2,
                self._clip_single(label, font, x1 - x0 - 6),
                font, fore, _f3d, tag=tag)
        elif cls in ("VBX:SSCheck", "VBX:SSOption"):""", 1),
    # G7. 選單 mnemonic 底線 helper + 選單列套用
    ("""    def _draw_menu_dropdown(self, canvas, form, menus, ox, top_y):""",
     """    @staticmethod
    def _mnemonic(text):
        \"\"\"第二十六輪 C：VB 選單 &X 快捷鍵字元。回 (顯示文字,
        底線索引或 None)；&& 為字面 &。舊版直接刪 & 不畫底線，
        92 支選單 1,786 例含 mnemonic。\"\"\"
        out, under, i = [], None, 0
        text = text or ""
        while i < len(text):
            if text[i] == "&" and i + 1 < len(text):
                if text[i + 1] == "&":
                    out.append("&")
                    i += 2
                    continue
                if under is None:
                    under = len(out)
                out.append(text[i + 1])
                i += 2
                continue
            out.append(text[i])
            i += 1
        return "".join(out), under

    def _draw_menu_dropdown(self, canvas, form, menus, ox, top_y):""", 1),
    ("""                    text = (m.get("caption")
                            or ctl["name"]).replace("&", "")""",
     """                    text, _under = self._mnemonic(
                        m.get("caption") or ctl["name"])""", 1),
    ("""                    item = canvas.create_text(
                        mx, oy + menu_h / 2, anchor="w", text=text,
                        font=_mf, fill=fill, tags=tag)""",
     """                    item = canvas.create_text(
                        mx, oy + menu_h / 2, anchor="w", text=text,
                        font=_mf, fill=fill, tags=tag,
                        underline=_under if _under is not None
                        else -1)""", 1),
    # G8. 下拉選單寬度依內容 + mnemonic 底線（舊版固定 250px）
    ("""        row_h, width = 18, 250""",
     """        row_h = 18
        # 第二十六輪 C：下拉寬度依最長 caption+shortcut 度量
        # （舊版固定 250px，長 caption 與 shortcut 重疊/裁切）
        _dfont = ("Arial", -11)
        width = 160
        for _c in rows:
            _m = _c["menu"]
            _t, _u = self._mnemonic(_m.get("caption") or _c["name"])
            _w = self._text_measure(_dfont, _t)[0] + 44
            if _m.get("shortcut"):
                _w += self._text_measure(
                    _dfont, _m["shortcut"])[0] + 24
            width = max(width, min(_w, 520))""", 1),
    ("""                text = (m.get("caption") or ctl["name"]).replace(
                    "&", "")
                canvas.create_text(x0 + 22 + indent, ry + row_h / 2,
                                   anchor="w", text=text, font=font,
                                   fill=fill, tags=tag)""",
     """                text, _under = self._mnemonic(
                    m.get("caption") or ctl["name"])
                canvas.create_text(
                    x0 + 22 + indent, ry + row_h / 2, anchor="w",
                    text=text, font=font, fill=fill, tags=tag,
                    underline=_under if _under is not None else -1)""", 1),
    # G9. SSCheck/SSOption Font3D
    ("""            canvas.create_text(
                (x0 if _right else x0 + box + 4), (y0 + y1) / 2,
                anchor="w",
                # 第二十輪 B：比照 CheckBox 單行裁切（舊版不裁，
                # DBLMATCH/NEDWORLD 5 例文字溢出框外）
                text=self._clip_single(label, font,
                                       x1 - x0 - box - 6),
                font=font, fill=fore, tags=tag)""",
     """            _f3d = app.get("font3d")
            if _f3d is None:
                _f3d = app.get("font3d_default") or 0
            self._draw_text3d(
                canvas, (x0 if _right else x0 + box + 4),
                (y0 + y1) / 2,
                # 第二十輪 B：比照 CheckBox 單行裁切（舊版不裁，
                # DBLMATCH/NEDWORLD 5 例文字溢出框外）
                self._clip_single(label, font, x1 - x0 - box - 6),
                font, fore, _f3d, anchor="w", tag=tag)""", 1),
    # 6. form_preview_data: caption_confidence passthrough + menu 證據
    ("""                   "caption": rec.get("caption"),
                   "caption_source": rec.get("caption_source"),""",
     """                   "caption": rec.get("caption"),
                   "caption_source": rec.get("caption_source"),
                   "caption_confidence": rec.get(
                       "caption_confidence"),""", 1),
    ("""        _fp_zorder_evidence(controls)  # 第十五輪 E：z-order 證據""",
     """        _fp_menu_evidence(controls)  # 第二十六輪 C
        _fp_zorder_evidence(controls)  # 第十五輪 E：z-order 證據""", 1),

]

DECODER_ONLY = [
    ("""                "caption": info["caption"],
                "caption_source": info.get("caption_source"),""",
     """                "caption": info["caption"],
                "caption_source": info.get("caption_source"),
                "caption_confidence": info.get(
                    "caption_confidence"),""", 1),
    ("""        form["control_records"] = controls""",
     """        # 第二十六輪 C：選單列 level0 證據子集（同 GUI 共用段）
        for _c in controls:
            _m = _c.get("menu") or {}
            if _m:
                _bar_proven = bool(
                    (_c.get("menu_level") or 0) == 0
                    and _c.get("caption_source") in (
                        "menu-ff03", "menu-array-03")
                    and _m.get("visible_confidence") in (
                        "證實", "預設證實")
                    and _m.get("enabled_confidence") in (
                        "證實", "預設證實"))
                _c["menu_evidence"] = {
                    "confidence": "證實" if _bar_proven else "推定",
                    "basis_band": ("menu_bar_level0_state_proven"
                                   if _bar_proven else
                                   "menu_dropdown_hierarchy_inferred")}
        form["control_records"] = controls""", 1),
]

for fname in ("vb1_decoder.py", "vb1_gui.py"):
    path = os.path.join(PKG, fname)
    src = open(path, encoding="utf-8").read()
    for old, new, cnt in SHARED:
        assert src.count(old) == cnt, (fname, old[:60], src.count(old))
        src = src.replace(old, new)
    if fname == "vb1_decoder.py":
        for old, new, cnt in DECODER_ONLY:
            assert src.count(old) == cnt, (fname, old[:60],
                                           src.count(old))
            src = src.replace(old, new)
    if fname == "vb1_gui.py":
        for old, new, cnt in GUI_ONLY:
            assert src.count(old) == cnt, (fname, old[:60],
                                           src.count(old))
            src = src.replace(old, new)
    open(path, "w", encoding="utf-8").write(src)
    print(fname, "patched")
