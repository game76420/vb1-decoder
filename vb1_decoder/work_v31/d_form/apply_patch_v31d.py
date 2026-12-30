#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v31 D 套用: 對 pkg_before 副本套用本輪修正 -> pkg_after。
用法 apply_patch_v31d.py <decoder.py> <gui.py> (原地改)。"""
import sys

def rep(src, old, new, n=1):
    c = src.count(old)
    assert c == n, f"count {c} != {n} for {old[:80]!r}"
    return src.replace(old, new)

def patch_shared(src):
    # A. 型別表: MMControl19 PlayVisible u8 / TextBox42 DataField str /
    #    VScrollBar19 Tag str (HScrollBar19 既有)
    src = rep(src,
        '_fp_pt(["VBX:MMControl"], [16, 18, 20, 21, 22, 23, 24, 25, 27, 29,',
        '_fp_pt(["VBX:MMControl"], [16, 18, 19, 20, 21, 22, 23, 24, 25, 27, 29,')
    src = rep(src,
        '_fp_pt(["HScrollBar"], [19], "str")',
        '_fp_pt(["HScrollBar", "VScrollBar"], [19], "str")  # v31D Tag')
    # TextBox42: 找既有 TextBox str 型別行追加 (以 PasswordChar34 行錨定)
    # 先探測: 用通用追加在 MMControl 行後
    # TextBox42 DataField: 內容非文字串 (11 bytes 含零/指標形),
    # 型別未證, 不加型別表維持推定 (v31D 查證)
    # B. SSRibbon tail parser: 補 0x0D Tag str / 0x0E Value u8 /
    #    0x10 GroupAllowAllUp u8 (舊版遇未知 pid 即 break, AutoSize
    #    在其後者全漏讀: TicTacDrop/FontMonster 6 例)
    src = rep(src,
        """        sizes = {0x0F: 2, 0x14: 1, 0x15: 1,
                 0x17: 4, 0x18: 2, 0x19: 1}""",
        """        # 第三十一輪 D：補 Tag(0x0D str)/Value(0x0E u8)/
        # GroupAllowAllUp(0x10 u8)/PictureDnChange(0x13 u8)
        # （MODEL 序號+型別表證實）；
        # 舊版 tail 遇此三者即 break，其後 AutoSize(0x14)
        # 漏讀（TicTacDrop AutoSize=2、FontMonster=0，各 3 例，
        # appearance 循序文法皆已走完並存值）。
        sizes = {0x0E: 1, 0x0F: 2, 0x10: 1, 0x13: 1, 0x14: 1, 0x15: 1,
                 0x17: 4, 0x18: 2, 0x19: 1}""")
    src = rep(src,
        """            if pid not in sizes or i + 1 + sizes[pid] > len(tail):
                break
            props[pid] = int.from_bytes(
                tail[i + 1:i + 1 + sizes[pid]], "little")
            i += 1 + sizes[pid]
        autosize = props.get(0x14)""",
        """            if pid == 0x0D:  # Tag str <len><text>
                if i + 2 > len(tail) or i + 2 + tail[i + 1] > len(tail):
                    break
                i += 2 + tail[i + 1]
                continue
            if pid not in sizes or i + 1 + sizes[pid] > len(tail):
                break
            props[pid] = int.from_bytes(
                tail[i + 1:i + 1 + sizes[pid]], "little")
            i += 1 + sizes[pid]
        autosize = props.get(0x14)""")
    # C. ComboBox Text 缺存分級 (Style 缺存/1 時空省略證實)
    src = rep(src,
        """    # 缺存定案邏輯），判預設證實；ComboBox 已存空 98、缺存
    # 41，缺存語意未定維持推定不判空。舊版 GUI 以 caption""",
        """    # 缺存定案邏輯），判預設證實；ComboBox 已存空 98、缺存
    # 41，缺存語意未定維持推定不判空（第三十一輪 D 細分：
    # Style=2 已存空 98/缺存 2，Style 缺存（預設 0）已存空
    # 0/缺存 38/Text=名照存 25、Style=1 已存空 0/缺存 1——
    # 非 Style2 者同 TextBox 空省略序列化，判預設證實；
    # Style2 缺存 2 例維持推定）。舊版 GUI 以 caption""")
    src = rep(src,
        """        elif _app.get("parse_ok") \\
                and out["class_name"] == "TextBox":
            out["text"] = ""
            out["text_source"] = (
                "text-absent-empty-proven"
                "（prop11 缺存，空 Text 省略序列化）")
            out["text_confidence"] = "預設證實\"""",
        """        elif _app.get("parse_ok") and (
                out["class_name"] == "TextBox"
                or _props.get("31") in (None, 1)):
            # 第三十一輪 D：ComboBox Style 缺存/1 同上普查
            out["text"] = ""
            out["text_source"] = (
                "text-absent-empty-proven"
                "（prop11 缺存，空 Text 省略序列化）")
            out["text_confidence"] = "預設證實\"""")
    # D. 選單 caption 缺存證實子帶
    src = rep(src,
        """        _hidden = bool((_c.get("menu_level") or 0) == 0""",
        """        # 第三十一輪 D：下拉項 caption 缺存且串流走完
        # （unknown_tail 空）計證實。92 支普查：選單已存
        # caption 空字串 0 例、缺存走完 4 例（SimpleLauncher
        # L1-L4，皆有 Shortcut+事件）、缺存未走完 4 例
        # （bogusmenu 等，維持推定）——同 v26 caption 缺存
        # 定案邏輯，缺存=空 caption 省略序列化。
        _cap_absent = bool(
            (_c.get("menu_level") or 0) >= 1
            and _m.get("caption_absent")
            and not _m.get("unknown_tail")
            and all(_m.get(_k) in ("證實", "預設證實")
                    for _k in ("visible_confidence",
                               "enabled_confidence",
                               "checked_confidence",
                               "shortcut_confidence")))
        _hidden = bool((_c.get("menu_level") or 0) == 0""")
    src = rep(src,
        """            "confidence": "證實" if (_bar or _drop or _sep
                                     or _hidden) else "推定",""",
        """            "confidence": "證實" if (_bar or _drop or _sep
                                     or _hidden or _cap_absent)
            else "推定",""")
    src = rep(src,
        """                           else "menu_hidden_bar_state_proven"
                           if _hidden""",
        """                           else "menu_hidden_bar_state_proven"
                           if _hidden
                           else "menu_dropdown_caption_absent_"
                                "empty_proven"
                           if _cap_absent""")
    src = rep(src,
        """                      else "選單列 Visible=False stored 證實，"
                      "GUI 選單列不繪（第二十八輪 D）" if _hidden""",
        """                      else "選單列 Visible=False stored 證實，"
                      "GUI 選單列不繪（第二十八輪 D）" if _hidden
                      else "下拉項 caption 缺存且串流走完，空 "
                      "caption 省略序列化（已存空 0 例普查），"
                      "GUI 繪空白+Shortcut（第三十一輪 D）"
                      if _cap_absent""")
    # E. 顏色槽補齊 (MODEL 名表): Mh3dButn/MhCommand Back3 Fore26,
    #    StatusBar Back2, MhState Back14, Gauge Back12 Fore13
    src = rep(src,
        '''                    "VBX:VideoSoftIndexTab": 25}, "證實"),''',
        '''                    "VBX:VideoSoftIndexTab": 25,
                    # 第三十一輪 D：MODEL 名表 BackColor 槽
                    "VBX:Mh3dButn": 3, "VBX:MhCommand": 3,
                    "VBX:StatusBar": 2, "VBX:MhState": 14,
                    "VBX:Gauge": 12}, "證實"),''')
    src = rep(src,
        '''                    "VBX:VideoSoftIndexTab": 26}, "證實"),''',
        '''                    "VBX:VideoSoftIndexTab": 26,
                    # 第三十一輪 D：MODEL 名表 ForeColor 槽
                    "VBX:Mh3dButn": 26, "VBX:MhCommand": 26,
                    "VBX:Gauge": 13}, "證實"),''')
    src = rep(src,
        '''    "VBX:VideoSoftIndexTab": ("back_color", "fore_color"),
}''',
        '''    "VBX:VideoSoftIndexTab": ("back_color", "fore_color"),
    # 第三十一輪 D：按鈕類底色可能被按鈕面覆寫（同 SSCommand
    # 保留），只列 ForeColor 預設證實；狀態列/量表底色預設
    # 實際套繪，列 BackColor（Gauge 另列 ForeColor）。
    "VBX:Mh3dButn": ("fore_color",),
    "VBX:MhCommand": ("fore_color",),
    "VBX:StatusBar": ("back_color",),
    "VBX:MhState": ("back_color",),
    "VBX:Gauge": ("back_color", "fore_color"),
}''')
    # F. 無邊框 MODEL 類別擴充: MhCommand/MhInvisible
    src = rep(src,
        '''_FP_NO_BORDER_MODEL = {"VBX:MhCardDeck", "VBX:PictureClip",
                       "VBX:Spin", "VBX:MhState", "VBX:StatusBar",
                       "VBX:MhCommand", "VBX:HMeter", "VBX:Gauge"}''',
        '''_FP_NO_BORDER_MODEL = {"VBX:MhCardDeck", "VBX:PictureClip",
                       "VBX:Spin", "VBX:MhState", "VBX:StatusBar",
                       "VBX:MhCommand", "VBX:HMeter", "VBX:Gauge",
                       # 第三十一輪 D：MhCommand/MhInvisible
                       # MODEL 名表無 BorderStyle/bevel 槽
                       # （MhCommand 原已在表，MhInvisible 新增）
                       "VBX:MhInvisible"}''') \
        if '"VBX:MhCommand", "VBX:HMeter", "VBX:Gauge"}' in src else src
    # G. color/border 證據新子帶 (_fp_render_evidence)
    src = rep(src,
        """    _kinds = _fp_not_drawn_kinds(controls)
    for _c, _kind in zip(controls, _kinds):
        _nd = _kind is not None
        _c["color_evidence"] = {
            "confidence": "證實" if _nd else "推定",
            "basis_band": ("color_not_drawn_irrelevant" if _nd
                           else "color_render_as_classified"),
            "not_drawn_kind": _kind,
            "basis": ("clean 預覽不繪（Visible=False 證實/祖先"
                      "隱藏/表單外停放幾何證實），顏色對繪製"
                      "結果無效應（第二十九輪 D）" if _nd else
                      "繪製者顏色分級見 appearance 欄位")}""",
        """    _kinds = _fp_not_drawn_kinds(controls)
    for _c, _kind in zip(controls, _kinds):
        _nd = _kind is not None
        _cls = _c.get("class_name") or ""
        _app0 = _c.get("appearance") or {}
        # 第三十一輪 D：捲軸無顏色屬性（runtime propmap 無
        # Back/ForeColor 槽、視窗類別 Scrollbar 標準類別，
        # VBRUN300 資料段類別名字串證實），顏色為系統固定
        # chrome（同邊框 fixed chrome 邏輯；exact shade 為
        # 系統色近似，同儲存系統色對映口徑）。PictureClip/
        # MhInvisible MODEL 名表無 Back/ForeColor 槽，底色
        # 無設計時可調欄位（同 Image 透明/固定邏輯）。
        _fixed_color = bool(
            not _nd and _c.get("geometry")
            and _app0.get("parse_ok")
            and _cls in ("HScrollBar", "VScrollBar"))
        _no_color = bool(
            not _nd and _c.get("geometry")
            and _app0.get("parse_ok")
            and _cls in ("VBX:PictureClip", "VBX:MhInvisible"))
        _c["color_evidence"] = {
            "confidence": ("證實" if (_nd or _fixed_color
                                      or _no_color) else "推定"),
            "basis_band": ("color_not_drawn_irrelevant" if _nd
                           else "color_fixed_chrome_system_proven"
                           if _fixed_color
                           else "color_no_color_property_fixed_"
                                "proven" if _no_color
                           else "color_render_as_classified"),
            "not_drawn_kind": _kind,
            "basis": ("clean 預覽不繪（Visible=False 證實/祖先"
                      "隱藏/表單外停放幾何證實），顏色對繪製"
                      "結果無效應（第二十九輪 D）" if _nd else
                      "無顏色屬性、標準 Scrollbar 視窗類別系統"
                      "固定色，文法走完（第三十一輪 D）"
                      if _fixed_color else
                      "MODEL 無 Back/ForeColor 槽，底色為類別"
                      "固定外觀、文法走完（第三十一輪 D）"
                      if _no_color else
                      "繪製者顏色分級見 appearance 欄位")}""")
    # H. 邊框 bevel 顏色已存子帶 (Mh3dButn/MhThreed)
    src = rep(src,
        """        _cgbox = bool(
            not _nd and _c.get("geometry")
            and _c.get("class_name") == "VBX:CGroupBox"
            and _app.get("parse_ok")
            and "17" in _props and "18" in _props)""",
        """        _cgbox = bool(
            not _nd and _c.get("geometry")
            and _c.get("class_name") == "VBX:CGroupBox"
            and _app.get("parse_ok")
            and "17" in _props and "18" in _props)
        # 第三十一輪 D：Mh3dButn LightColor44/ShadowColor46/
        # OuterFillColor45、MhThreed ShadowColor21/LightColor22/
        # OuterFillColor23 已存值證實（MODEL 名表），GUI 照值
        # 繪斜邊（舊版一律白/灰近似、忽略已存色）。
        _bevel_col = bool(
            not _nd and _c.get("geometry")
            and _app.get("parse_ok")
            and ((_c.get("class_name") == "VBX:Mh3dButn"
                  and all(_k in _props
                          for _k in ("44", "45", "46")))
                 or (_c.get("class_name") == "VBX:MhThreed"
                     and all(_k in _props
                             for _k in ("21", "22", "23")))))""")
    src = rep(src,
        """            "confidence": ("證實" if (_nd or _no_border or _cgbox)
                           else "推定"),
            "basis_band": ("border_not_drawn_irrelevant" if _nd
                           else "border_no_border_property_"
                                "fixed_proven" if _no_border
                           else "border_cgroupbox_raised_shadow_"
                                "stored_proven" if _cgbox
                           else "border_render_as_classified"),""",
        """            "confidence": ("證實" if (_nd or _no_border or _cgbox
                                      or _bevel_col)
                           else "推定"),
            "basis_band": ("border_not_drawn_irrelevant" if _nd
                           else "border_no_border_property_"
                                "fixed_proven" if _no_border
                           else "border_cgroupbox_raised_shadow_"
                                "stored_proven" if _cgbox
                           else "border_bevel_colors_stored_"
                                "proven" if _bevel_col
                           else "border_render_as_classified"),""")
    src = rep(src,
        """                      "CGroupBox Raised/Shadow 已存值證實，"
                      "GUI 照值繪製（第三十輪 D）" if _cgbox else""",
        """                      "CGroupBox Raised/Shadow 已存值證實，"
                      "GUI 照值繪製（第三十輪 D）" if _cgbox else
                      "Light/Shadow/OuterFill 已存色證實，GUI "
                      "照值繪斜邊（第三十一輪 D）"
                      if _bevel_col else""")
    # I. z 繪製子集擴充: Image crop 子集 + 透明 Label 字形帶下
    src = rep(src,
        """    for _line, _rect_ctl in ((other, ctl), (ctl, other)):""",
        """    # 第三十一輪 D：Image（無 Stretch 證實）繪製子集為
    # 圖片原尺寸左上矩形（crop 證實同 picture_mode），
    # 重疊區與該矩形不交者 z 無效應；無圖且 BorderStyle
    # 0 證實者不繪（同 draws_nothing）。透明 Label
    # （BackStyle=0 stored 證實、BorderStyle 0 證實）僅繪
    # 字形，caption 單行且已存字型大小 <=9.75pt 時字形帶
    # 高 <=255 twips，重疊區全在字形帶下方者不交。
    for _img in (other, ctl):
        if _img.get("class_name") == "Image":
            _pm = _img.get("picture_mode") or {}
            _ig = _img.get("geometry_abs") or _img.get("geometry")
            _iapp = _img.get("appearance") or {}
            _iconf = _iapp.get("confidence") or {}
            if not _ig or _pm.get("stretch"):
                continue
            _pics = [p for p in _img.get("pictures") or []
                     if p.get("payload") and not p.get("sentinel")]
            if not _pics:
                _bs = _iapp.get("border_style")
                if _bs is None:
                    _bs = _iapp.get("border_style_default")
                if _bs == 0 and _iconf.get("border_style") in (
                        "證實", "預設證實"):
                    return True
                continue
            _p = _pics[0]
            if _p.get("width") and _p.get("height"):
                _pw, _ph = _p["width"] * 15, _p["height"] * 15
                if (inter[0] >= _ig[0] + _pw
                        or inter[1] >= _ig[1] + _ph
                        or inter[0] + inter[2] <= _ig[0]
                        or inter[1] + inter[3] <= _ig[1]):
                    return True
    for _lab in (other, ctl):
        if _lab.get("class_name") == "Label":
            _lapp = _lab.get("appearance") or {}
            _lconf = _lapp.get("confidence") or {}
            _lg = _lab.get("geometry_abs") or _lab.get("geometry")
            _cap = _lab.get("caption") or ""
            _font = _lapp.get("font") or {}
            _bs = _lapp.get("border_style")
            if _bs is None:
                _bs = _lapp.get("border_style_default")
            if (_lg and _cap and "\\n" not in _cap
                    and _lapp.get("back_style") == 0
                    and _lconf.get("back_style") == "證實"
                    and _bs == 0
                    and _lconf.get("border_style") in (
                        "證實", "預設證實")
                    and _font.get("size")
                    and _font["size"] <= 9.75
                    and _lconf.get("font") == "證實"
                    and inter[1] >= _lg[1] + 255):
                return True
    for _line, _rect_ctl in ((other, ctl), (ctl, other)):""")
    # J. 保守口徑標記: z 新子集回傳 2 / SSRibbon tail 新 pid 旗標
    src = rep(src,
        """                if _bs == 0 and _iconf.get("border_style") in (
                        "證實", "預設證實"):
                    return True""",
        """                if _bs == 0 and _iconf.get("border_style") in (
                        "證實", "預設證實"):
                    return 2  # v31D 新子集（保守口徑排除）""")
    src = rep(src,
        """                if (inter[0] >= _ig[0] + _pw
                        or inter[1] >= _ig[1] + _ph
                        or inter[0] + inter[2] <= _ig[0]
                        or inter[1] + inter[3] <= _ig[1]):
                    return True""",
        """                if (inter[0] >= _ig[0] + _pw
                        or inter[1] >= _ig[1] + _ph
                        or inter[0] + inter[2] <= _ig[0]
                        or inter[1] + inter[3] <= _ig[1]):
                    return 2""")
    src = rep(src,
        """                    and inter[1] >= _lg[1] + 255):
                return True""",
        """                    and inter[1] >= _lg[1] + 255):
                return 2""")
    src = rep(src,
        """        _z_proven = (_z_no_overlap or _z_ancestor or _z_notdrawn
                     or _z_nothing or _z_subset)""",
        """        _z_subset_v31 = bool(
            _z_subset and any(
                _fp_painted_subset_disjoint(ctl, _o, _inter) == 2
                for _o, _inter in zip(_ovl_others, _ovl_inters)
                if not (_pos_of[id(_o)] in _anc[pos]
                        or pos in _anc[_pos_of[id(_o)]]
                        or _fp_draws_nothing_proven(_o))))
        _z_proven = (_z_no_overlap or _z_ancestor or _z_notdrawn
                     or _z_nothing or _z_subset)""")
    src = rep(src,
        """                           else "overlap_painted_subset_"
                                "disjoint_z_irrelevant"
                           if _z_subset""",
        """                           else "overlap_painted_subset_"
                                "disjoint_v31_z_irrelevant"
                           if _z_subset_v31
                           else "overlap_painted_subset_"
                                "disjoint_z_irrelevant"
                           if _z_subset""")
    src = rep(src,
        """        autosize = props.get(0x14)
        if autosize is None:""",
        """        autosize = props.get(0x14)
        _autosize_v31d = bool(autosize is not None and (
            _v31d_tail or any(_k in props for _k in (0x0E, 0x10))))
        if autosize is None:""")
    src = rep(src,
        """        return dict(kind="ssribbon", mode=mode, autosize=autosize,""",
        """        return dict(kind="ssribbon", mode=mode, autosize=autosize,
                    autosize_v31d=_autosize_v31d,""")
    src = rep(src,
        """        props = {}
        i = 0""",
        """        props = {}
        i = 0
        _v31d_tail = False""")
    src = rep(src,
        """            if pid == 0x0D:  # Tag str <len><text>""",
        """            if pid == 0x0D:  # Tag str <len><text>
                _v31d_tail = True""")
    src = rep(src,
        """            if pid in (0x11, 0x12, 0x13):
                # PictureUp/Dn/DnChange：<i32 len><payload>""",
        """            if pid in (0x11, 0x12):
                # PictureUp/Dn：<i32 len><payload>；0x13
                # PictureDnChange 為 u8（型別表+語料值 0/1，
                # 第三十一輪 D 修正舊版誤當 pic 截斷 AutoSize）""")
    return src

def patch_gui(src):
    src = patch_shared(src)
    # GUI 專屬: Mh3dButn 照已存 Light/Shadow/OuterFill 色繪斜邊/底
    src = rep(src,
        """        elif cls == "VBX:Mh3dButn":
            canvas.create_rectangle(x0, y0, x1, y1,
                                    fill=back or "#c0c0c0",
                                    outline="black", tags=tag)
            canvas.create_line(x0 + 1, y0 + 1, x1 - 1, y0 + 1,
                               fill="white", tags=tag)
            canvas.create_line(x0 + 1, y0 + 1, x0 + 1, y1 - 1,
                               fill="white", tags=tag)
            canvas.create_line(x0 + 1, y1 - 1, x1 - 1, y1 - 1,
                               fill="#808080", tags=tag)
            canvas.create_line(x1 - 1, y0 + 1, x1 - 1, y1 - 1,
                               fill="#808080", tags=tag)""",
        """        elif cls == "VBX:Mh3dButn":
            # 第三十一輪 D：照已存 OuterFillColor45/LightColor44/
            # ShadowColor46 繪底與斜邊（MODEL 名表證實；舊版
            # 一律灰底白/灰斜邊、忽略已存色）
            _props = app.get("props") or {}
            def _mhc(_pid, _dflt):
                _v = _props.get(_pid)
                return (_fp_color_hex(_v) if isinstance(_v, int)
                        else _dflt)
            canvas.create_rectangle(
                x0, y0, x1, y1,
                fill=_mhc("45", back or "#c0c0c0"),
                outline="black", tags=tag)
            canvas.create_line(x0 + 1, y0 + 1, x1 - 1, y0 + 1,
                               fill=_mhc("44", "white"), tags=tag)
            canvas.create_line(x0 + 1, y0 + 1, x0 + 1, y1 - 1,
                               fill=_mhc("44", "white"), tags=tag)
            canvas.create_line(x0 + 1, y1 - 1, x1 - 1, y1 - 1,
                               fill=_mhc("46", "#808080"), tags=tag)
            canvas.create_line(x1 - 1, y0 + 1, x1 - 1, y1 - 1,
                               fill=_mhc("46", "#808080"), tags=tag)""")
    return src

if __name__ == "__main__":
    dec_path, gui_path = sys.argv[1], sys.argv[2]
    src = open(dec_path, encoding="utf-8").read()
    open(dec_path, "w", encoding="utf-8").write(patch_shared(src))
    src = open(gui_path, encoding="utf-8").read()
    open(gui_path, "w", encoding="utf-8").write(patch_gui(src))
    print("patched", dec_path, gui_path)
