#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v30 D patch 套用：apply_patch_v30d.py <pkg_dir>。
SHARED 段同時套 vb1_decoder.py 與 vb1_gui.py（共用段同步）；
DECODER_ONLY 只套 decoder；GUI_ONLY 只套 gui。每段 old 必須恰出現一次。"""
import os, sys

SHARED = [
# --- 1. Grid/HMeter 移出 ff02 擴充類別（prop2=BackColor MODEL 證實）---
("""_FP_GEOM_EXTENSION_CLASSES = {"VBX:ClfFld100", "VBX:TxtWnd",
                              "VBX:HMeter", "VBX:Grid"}""",
 """# 第三十輪 D：Grid/HMeter 移出擴充類別——MODEL pprops 證實
# prop2=BackColor（Grid Left4/HMeter Left3，顏色槽型別 i32 與
# _FP_COLOR_MAP 證實對映一致），非語意未解的 ff02 擴充；
# 循序文法走完+錨定同意者計證實（Grid 8/HMeter 1）。
# ClfFld100/TxtWnd 無 MODEL 名表、prop2 語意未解，維持推定。
_FP_GEOM_EXTENSION_CLASSES = {"VBX:ClfFld100", "VBX:TxtWnd"}"""),
# --- 2. variant 調整後幾何 pid（MhFileList 主表 27 誤型假歧義）---
("""    pids = _fp_geom_pids(class_name)
    # 第二十五輪 B：variant 幾何槽（MhFileList2/MhCommand4）
    # 一併錨定；variant 把主表幾何槽改型別時（MhFileList27
    # geom8->u8）值非四元組，過濾避免誤認/崩潰。
    for _ov in _FP_PROP_VARIANTS.get(class_name, ()):
        for _pid, _typ in _ov.items():
            if _typ in ("geom8", "geom16") and _pid not in pids:
                pids.append(_pid)
    pids.sort()""",
 """    # 第三十輪 D：以實際採用的型別表（主表或整鏈走完的
    # variant）判定幾何 pid。舊版主表+variant 幾何槽並計，
    # MhFileList 主表 27=geom8（已定案誤型、variant 改 u8）
    # 與 variant 2=geom8 形成假歧義，3 例錨定同意+文法走完
    # 仍計推定；改以 props["VARIANT"] 覆寫後型別判定。
    _variant = props.get("VARIANT") or {}
    _cand = {pid for (c, pid) in _FP_PROP_TYPES if c == class_name}
    _cand |= {int(k) for k in _variant}
    pids = sorted(
        p for p in _cand
        if (_variant.get(str(p))
            or _FP_PROP_TYPES.get((class_name, p)))
        in ("geom8", "geom16"))"""),
# --- 3. anchored 加 prop2_present/variant_geom 標記（保守口徑鏡像用）---
("""            "unique_pid_table": len(pids) == 1
            and len(present) == 1,
            "extension_class": class_name
            in _FP_GEOM_EXTENSION_CLASSES and 2 in positions}""",
 """            "unique_pid_table": len(pids) == 1
            and len(present) == 1,
            "prop2_present": 2 in positions,
            "variant_geom": bool(
                (props.get("VARIANT") or {}).get(str(pid))
                in ("geom8", "geom16")),
            "extension_class": class_name
            in _FP_GEOM_EXTENSION_CLASSES and 2 in positions}"""),
# --- 4. 幾何證實 basis 標 v30D（保守口徑排除本輪新證實）---
("""            confidence = "證實"
            basis = ("循序文法走完，幾何屬性槽錨定"
                     "（prop %s @%d）" % (
                         anchored["pid"] if anchored["pid"] is not None
                         else "3-6", anchored["offset"]))""",
 """            confidence = "證實"
            basis = ("循序文法走完，幾何屬性槽錨定"
                     "（prop %s @%d）" % (
                         anchored["pid"] if anchored["pid"] is not None
                         else "3-6", anchored["offset"]))
            if (class_name in ("VBX:Grid", "VBX:HMeter")
                    and anchored.get("prop2_present")) or \\
                    anchored.get("variant_geom"):
                # 第三十輪 D 新證實（prop2=BackColor MODEL/
                # variant 型別判定），保守口徑鏡像以此標排除
                basis += "（v30D）\""""),
# --- 5. 無 BorderStyle 屬性 MODEL 類別表 ---
("""_FP_FIXED_CHROME = {"CommandButton", "Frame", "ListBox", "ComboBox",
                    "DriveListBox", "DirListBox", "FileListBox",
                    "HScrollBar", "VScrollBar"}""",
 """_FP_FIXED_CHROME = {"CommandButton", "Frame", "ListBox", "ComboBox",
                    "DriveListBox", "DirListBox", "FileListBox",
                    "HScrollBar", "VScrollBar"}
# 第三十輪 D：MODEL pprops 無 BorderStyle/bevel 槽的 VBX 類別
# （名表見 _EXP_VBX_PROP_NAMES，MODEL 證實；邊框為類別固定
# 外觀、無設計時可調欄位，同固定 chrome 邏輯）。文法走完才
# 計證實子帶 border_no_border_property_fixed_proven。
# CGroupBox（Raised/Shadow 槽）/Mh3dButn（Style/BorderColor）/
# MhThreed（BorderColor/Inner/Outer）有邊框相關槽，不入表。
_FP_NO_BORDER_MODEL = {"VBX:MhCardDeck", "VBX:PictureClip",
                       "VBX:Spin", "VBX:MhState", "VBX:StatusBar",
                       "VBX:MhCommand", "VBX:HMeter", "VBX:Gauge"}"""),
# --- 6. render evidence：邊框新子帶 ---
("""        _c["border_evidence"] = {
            "confidence": "證實" if _nd else "推定",
            "basis_band": ("border_not_drawn_irrelevant" if _nd
                           else "border_render_as_classified"),
            "not_drawn_kind": _kind,
            "basis": ("clean 預覽不繪（Visible=False 證實/祖先"
                      "隱藏/表單外停放幾何證實），邊框對繪製"
                      "結果無效應（第二十九輪 D）" if _nd else
                      "繪製者邊框分級見 appearance 欄位")}""",
 """        # 第三十輪 D：MODEL 無 BorderStyle 槽類別（固定邊框）
        # 與 CGroupBox Raised/Shadow 已存值（prop17/18，
        # GUI 照值繪凸起/內凹/平框）計邊框證實子帶。
        _app = _c.get("appearance") or {}
        _props = _app.get("props") or {}
        _no_border = bool(
            not _nd and _c.get("geometry")
            and _c.get("class_name") in _FP_NO_BORDER_MODEL
            and _app.get("parse_ok"))
        _cgbox = bool(
            not _nd and _c.get("geometry")
            and _c.get("class_name") == "VBX:CGroupBox"
            and _app.get("parse_ok")
            and "17" in _props and "18" in _props)
        _c["border_evidence"] = {
            "confidence": ("證實" if (_nd or _no_border or _cgbox)
                           else "推定"),
            "basis_band": ("border_not_drawn_irrelevant" if _nd
                           else "border_no_border_property_"
                                "fixed_proven" if _no_border
                           else "border_cgroupbox_raised_shadow_"
                                "stored_proven" if _cgbox
                           else "border_render_as_classified"),
            "not_drawn_kind": _kind,
            "basis": ("clean 預覽不繪（Visible=False 證實/祖先"
                      "隱藏/表單外停放幾何證實），邊框對繪製"
                      "結果無效應（第二十九輪 D）" if _nd else
                      "MODEL pprops 無 BorderStyle/bevel 槽，"
                      "邊框為類別固定外觀、文法走完"
                      "（第三十輪 D）" if _no_border else
                      "CGroupBox Raised/Shadow 已存值證實，"
                      "GUI 照值繪製（第三十輪 D）" if _cgbox else
                      "繪製者邊框分級見 appearance 欄位")}"""),
# --- 7. font evidence：Text 空無字形子帶 ---
("""        # 第二十九輪 D：clean 預覽不繪者字型無效應（同 z
        # not_drawn；含 TextBox 等執行期輸入類，因整體不繪）
        _not_drawn = bool(_nd_kind is not None
                          and not _app.get("font"))
        _c["font_evidence"] = {
            "confidence": "證實" if (_no_glyphs or _not_drawn)
            else "推定",
            "basis_band": ("font_no_glyphs_empty_caption_proven"
                           if _no_glyphs
                           else "font_not_drawn_irrelevant"
                           if _not_drawn
                           else "font_default_or_parsed_inferred"),
            "not_drawn_kind": _nd_kind,
            "basis": ("caption 空且證實、無解析字型，設計時"
                      "預覽無字形，字型無效應（第二十八輪 D）"
                      if _no_glyphs else
                      "clean 預覽不繪（Visible=False 證實/祖先"
                      "隱藏/表單外停放幾何證實），字型對繪製"
                      "結果無效應（第二十九輪 D）"
                      if _not_drawn else
                      "解析字型證實或缺存預設推定，見 appearance"
                      " font/font_default 分級")}""",
 """        # 第二十九輪 D：clean 預覽不繪者字型無效應（同 z
        # not_drawn；含 TextBox 等執行期輸入類，因整體不繪）
        _not_drawn = bool(_nd_kind is not None
                          and not _app.get("font"))
        # 第三十輪 D：TextBox/ComboBox Text 空且證實（已存空
        # 字串，或 TextBox prop11 缺存=空省略序列化，見
        # _fp_parse_control_stream 普查）且無解析字型者，
        # 設計時預覽無字形，字型無效應。ComboBox Text 缺存
        # 語意未定（空字串照存）不入此帶；ListBox/Drive/
        # Dir/FileListBox 執行期/檔案系統字形不入此帶。
        _no_text = bool(
            _c.get("class_name") in ("TextBox", "ComboBox")
            and _c.get("geometry") and _c.get("text") == ""
            and _c.get("text_confidence") in ("證實", "預設證實")
            and not _app.get("font"))
        _c["font_evidence"] = {
            "confidence": "證實" if (_no_glyphs or _no_text
                                     or _not_drawn)
            else "推定",
            "basis_band": ("font_no_glyphs_empty_caption_proven"
                           if _no_glyphs
                           else "font_not_drawn_irrelevant"
                           if _not_drawn
                           else "font_no_glyphs_text_empty_proven"
                           if _no_text
                           else "font_default_or_parsed_inferred"),
            "not_drawn_kind": _nd_kind,
            "basis": ("caption 空且證實、無解析字型，設計時"
                      "預覽無字形，字型無效應（第二十八輪 D）"
                      if _no_glyphs else
                      "clean 預覽不繪（Visible=False 證實/祖先"
                      "隱藏/表單外停放幾何證實），字型對繪製"
                      "結果無效應（第二十九輪 D）"
                      if _not_drawn else
                      "Text 空且證實、無解析字型，設計時預覽"
                      "無字形，字型無效應（第三十輪 D）"
                      if _no_text else
                      "解析字型證實或缺存預設推定，見 appearance"
                      " font/font_default 分級")}"""),
# --- 8. parse control stream：text 欄位 + ff00 掃描限制 ---
("""    out = dict(caption=None, caption_source=None,
               caption_confidence=None, class_code=None,""",
 """    out = dict(caption=None, caption_source=None,
               caption_confidence=None,
               text_source=None, text_confidence=None,
               class_code=None,"""),
("""    if out["class_name"] == "VBX:VideoSoftElastic" \\
            and out["caption"] is None:""",
 """    # 第三十輪 D：TextBox/ComboBox Text（prop11，runtime
    # propmap VB1/VB2/VB3 一致）。92 支普查（有幾何者）：
    # TextBox 已存空字串 0、缺存 834、Text=控制項名照存 42、
    # 其他已存 239——缺存=空 Text 省略序列化（同 v26 caption
    # 缺存定案邏輯），判預設證實；ComboBox 已存空 98、缺存
    # 41，缺存語意未定維持推定不判空。舊版 GUI 以 caption
    # （ff00 假命中空/截斷）繪 TextBox，Text 從未繪出。
    if out["class_name"] in ("TextBox", "ComboBox"):
        _tv = _props.get("11")
        if isinstance(_tv, str):
            out["text"] = _tv
            out["text_source"] = (
                "prop11-seq" if _app.get("parse_ok")
                else "prop11-seq-partial（推定）")
            out["text_confidence"] = (
                "證實" if _app.get("parse_ok") else "推定")
        elif _app.get("parse_ok") \\
                and out["class_name"] == "TextBox":
            out["text"] = ""
            out["text_source"] = (
                "text-absent-empty-proven"
                "（prop11 缺存，空 Text 省略序列化）")
            out["text_confidence"] = "預設證實"
        elif _app.get("parse_ok"):
            out["text_source"] = (
                "text-absent-ambiguous"
                "（ComboBox 空 Text 照存，缺存未定）")
            out["text_confidence"] = "推定"
    if out["class_name"] == "VBX:VideoSoftElastic" \\
            and out["caption"] is None:"""),
("""    cap_span = None
    limit = spans[0][0] if spans else min(len(stream), pos + 64)
    i = pos
    while not _seq_done and i < limit - 2:""",
 """    cap_span = None
    limit = spans[0][0] if spans else min(len(stream), pos + 64)
    i = pos
    # 第三十輪 D：ff00 caption 掃描僅限 intrinsic caption
    # 類別（prop0）。92 支普查 ff00 命中全為非 caption 類別
    # 假命中（TextBox 81/ComboBox 21/PictureBox 14/Line 12/
    # Shape 5/ListBox 3/Timer 1/Gauge 1，多為空字串、
    # BCRYP 一例 Text 截斷冒充 caption），真 caption 類別
    # 皆由循序槽取得，掃描不再製造假 caption。
    while not _seq_done and _cap_pid == 0 and i < limit - 2:"""),
# --- 9. VB1 payload / scan named：text 傳遞 ---
("""    return {"index": idx, "name": name_b.decode("latin1"),
            "caption": info["caption"],
            "caption_source": info.get("caption_source"),""",
 """    return {"index": idx, "name": name_b.decode("latin1"),
            "caption": info["caption"],
            "caption_source": info.get("caption_source"),
            "caption_confidence": info.get("caption_confidence"),
            "text": info.get("text"),
            "text_source": info.get("text_source"),
            "text_confidence": info.get("text_confidence"),"""),
("""                    out.append({"index": blob[i],
                                "name": name_b.decode("latin1"),
                                "caption": info["caption"],
                                "caption_source": info.get("caption_source"),""",
 """                    out.append({"index": blob[i],
                                "name": name_b.decode("latin1"),
                                "caption": info["caption"],
                                "caption_source": info.get("caption_source"),
                                "caption_confidence": info.get(
                                    "caption_confidence"),
                                "text": info.get("text"),
                                "text_source": info.get("text_source"),
                                "text_confidence": info.get(
                                    "text_confidence"),"""),
# --- 10. z-order：繪製子集不交子帶 ---
("""        _overlap_clean = 0
        _ovl_others = []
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
                    _ovl_others.append(other)""",
 """        _overlap_clean = 0
        _ovl_others = []
        _ovl_inters = []
        if geom and _clean(ctl):
            for other in _clean_drawn:
                if other is ctl:
                    continue
                og = other.get("geometry_abs") or other["geometry"]
                _ix0 = max(geom[0], og[0])
                _iy0 = max(geom[1], og[1])
                _ix1 = min(geom[0] + geom[2], og[0] + og[2])
                _iy1 = min(geom[1] + geom[3], og[1] + og[3])
                if _ix1 > _ix0 and _iy1 > _iy0:
                    _overlap_clean += 1
                    _ovl_others.append(other)
                    _ovl_inters.append(
                        (_ix0, _iy0, _ix1 - _ix0, _iy1 - _iy0))"""),
("""        _z_notdrawn = bool(geom and (_own_inv or _anc_inv
                                     or _outside))
        _z_proven = (_z_no_overlap or _z_ancestor or _z_notdrawn
                     or _z_nothing)""",
 """        _z_notdrawn = bool(geom and (_own_inv or _anc_inv
                                     or _outside))
        # 第三十輪 D：重疊對象全為祖先/後代、證實不繪像素，
        # 或繪製子集與重疊區不交者（Shape 透明填色僅框線、
        # 重疊區嚴格在框內；Line 線段與對方矩形距離大於
        # 線寬，見 _fp_painted_subset_disjoint），z 無效應。
        _z_subset = bool(
            geom and _clean(ctl) and _overlap_clean > 0
            and not _z_ancestor and not _z_nothing
            and all(_pos_of[id(_o)] in _anc[pos]
                    or pos in _anc[_pos_of[id(_o)]]
                    or _fp_draws_nothing_proven(_o)
                    or _fp_painted_subset_disjoint(
                        ctl, _o, _inter)
                    for _o, _inter in zip(_ovl_others,
                                          _ovl_inters)))
        _z_proven = (_z_no_overlap or _z_ancestor or _z_notdrawn
                     or _z_nothing or _z_subset)"""),
("""                           else "overlap_nothing_z_irrelevant"
                           if _z_nothing
                           else "record_order_inferred"),""",
 """                           else "overlap_nothing_z_irrelevant"
                           if _z_nothing
                           else "overlap_painted_subset_"
                                "disjoint_z_irrelevant"
                           if _z_subset
                           else "record_order_inferred"),"""),
("""                      else "重疊對象全為祖先/後代或證實不繪任何"
                      "像素者，z 對繪製結果無效應"
                      "（第二十九輪 D）"
                      if _z_nothing
                      else "記錄序=繪製序（無顯式 z 欄位；容器樹"
                      "深度優先序列化，同層序/父子序有結構證據）"),""",
 """                      else "重疊對象全為祖先/後代或證實不繪任何"
                      "像素者，z 對繪製結果無效應"
                      "（第二十九輪 D）"
                      if _z_nothing
                      else "重疊對象繪製子集與重疊區不交"
                      "（Shape 透明框內/Line 線段不交），"
                      "z 對繪製結果無效應（第三十輪 D）"
                      if _z_subset
                      else "記錄序=繪製序（無顯式 z 欄位；容器樹"
                      "深度優先序列化，同層序/父子序有結構證據）"),"""),
# --- 11. painted subset helper（插在 _fp_draws_nothing_proven 前）---
("""def _fp_draws_nothing_proven(ctl):""",
 """def _fp_seg_rect_dist(p, q, rect):
    \"\"\"線段 p-q 到矩形 rect 的距離（twips，交疊回 0）。\"\"\"
    def _pt_seg(pt, a, b):
        vx, vy = b[0] - a[0], b[1] - a[1]
        wx, wy = pt[0] - a[0], pt[1] - a[1]
        _den = vx * vx + vy * vy
        t = 0.0 if not _den else max(
            0.0, min(1.0, (wx * vx + wy * vy) / _den))
        dx, dy = wx - t * vx, wy - t * vy
        return (dx * dx + dy * dy) ** 0.5
    def _seg_seg(a, b, c, d):
        def _orient(o, u, v):
            return (u[0] - o[0]) * (v[1] - o[1]) - \\
                (u[1] - o[1]) * (v[0] - o[0])
        if (_orient(a, b, c) * _orient(a, b, d) < 0
                and _orient(c, d, a) * _orient(c, d, b) < 0):
            return 0.0
        return min(_pt_seg(a, c, d), _pt_seg(b, c, d),
                   _pt_seg(c, a, b), _pt_seg(d, a, b))
    x0, y0, w, h = rect
    if x0 <= p[0] <= x0 + w and y0 <= p[1] <= y0 + h:
        return 0.0
    if x0 <= q[0] <= x0 + w and y0 <= q[1] <= y0 + h:
        return 0.0
    _corners = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h),
                (x0, y0 + h)]
    return min(_seg_seg(p, q, _corners[k], _corners[(k + 1) % 4])
               for k in range(4))


def _fp_painted_subset_disjoint(ctl, other, inter):
    \"\"\"第三十輪 D：other 繪製子集與重疊區 inter 不交（證實）。

    Shape：BackStyle 透明證實且 FillStyle 非實心（同
    _fp_draws_nothing_proven 判準）時僅繪框線，重疊區嚴格
    位於框線內側（內縮大於 BorderWidth）者不交。
    Line：線段（line_points 證實端點）與對方矩形距離大於
    BorderWidth 者不交（任一方向：other 為 Line 或 ctl 為
    Line）。任一欄位推定即回 False，不灌分。\"\"\"
    _ocls = other.get("class_name") or ""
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
        return False
    for _line, _rect_ctl in ((other, ctl), (ctl, other)):
        if (_line.get("class_name") == "Line"
                and _line.get("line_points")):
            _lg = _line.get("geometry_abs") \\
                or _line.get("geometry")
            _rg = _rect_ctl.get("geometry_abs") \\
                or _rect_ctl.get("geometry")
            if not _lg or not _rg:
                continue
            _off = (_lg[0] - _line["geometry"][0],
                    _lg[1] - _line["geometry"][1])
            _lp = _line["line_points"]
            _p = (_lp[0] + _off[0], _lp[1] + _off[1])
            _q = (_lp[2] + _off[0], _lp[3] + _off[1])
            _bw = max((_line.get("appearance") or {}).get(
                "border_width") or 1, 1) * 15
            if _fp_seg_rect_dist(_p, _q, _rg) > _bw:
                return True
    return False


def _fp_draws_nothing_proven(ctl):"""),
]

DECODER_ONLY = [
# control_records text 傳遞
("""                "caption": info["caption"],
                "caption_source": info.get("caption_source"),
                "caption_confidence": info.get(
                    "caption_confidence"),
                "class_guess": cls, "class_code": info["class_code"],""",
 """                "caption": info["caption"],
                "caption_source": info.get("caption_source"),
                "caption_confidence": info.get(
                    "caption_confidence"),
                "text": info.get("text"),
                "text_source": info.get("text_source"),
                "text_confidence": info.get("text_confidence"),
                "class_guess": cls, "class_code": info["class_code"],"""),
]

GUI_ONLY = [
# form_preview_data ctl text 傳遞
("""                   "caption": rec.get("caption"),
                   "caption_source": rec.get("caption_source"),
                   "caption_confidence": rec.get(
                       "caption_confidence"),""",
 """                   "caption": rec.get("caption"),
                   "caption_source": rec.get("caption_source"),
                   "caption_confidence": rec.get(
                       "caption_confidence"),
                   "text": rec.get("text"),
                   "text_source": rec.get("text_source"),
                   "text_confidence": rec.get(
                       "text_confidence"),"""),
# 屬性欄 Text 行
("""    if ctl.get("caption_source"):
        lines.append(f"Caption 來源：{ctl['caption_source']}")""",
 """    if ctl.get("caption_source"):
        lines.append(f"Caption 來源：{ctl['caption_source']}")
    if ctl.get("class_name") in ("TextBox", "ComboBox"):
        lines.append(f"Text：{ctl.get('text')!r}"
                     f"（{ctl.get('text_source')}／"
                     f"{ctl.get('text_confidence')}）")"""),
# TextBox/ComboBox 繪 Text 而非 caption
("""            _txt = caption if clean else label
            # 第二十四輪 C：TextBox MultiLine=False 單行裁切""",
 """            # 第三十輪 D：TextBox/ComboBox 繪 Text（prop11
            # 證實/預設證實），舊版繪 caption（ff00 假命中
            # 空/截斷）致 Text 從未顯示；ComboBox Text 缺存
            # 語意未定 clean 繪空白、除錯模式以名稱標示。
            if cls in ("TextBox", "ComboBox"):
                _txt = ctl.get("text") or ""
                if not clean and not _txt:
                    _txt = label
            else:
                _txt = caption if clean else label
            # 第二十四輪 C：TextBox MultiLine=False 單行裁切"""),
# 選單列空 caption 不以名稱冒充
("""                    m = ctl["menu"]
                    text, _under = self._mnemonic(
                        m.get("caption") or ctl["name"])""",
 """                    m = ctl["menu"]
                    # 第三十輪 D：空/缺 caption 選單列不以控制項
                    # 名稱冒充（bogusmenu 等假文字）；clean 繪
                    # 空白，除錯模式才以名稱標示。
                    text, _under = self._mnemonic(
                        m.get("caption") or
                        ("" if clean else ctl["name"]))"""),
("""                    bbox = canvas.bbox(item) or (mx, oy, mx + 40, oy)""",
 """                    bbox = canvas.bbox(item) or (mx, oy, mx + 8, oy)
                    if not text:
                        bbox = (mx, oy, mx + 8, oy)"""),
# 下拉選單空 caption 不以名稱冒充（寬度量測+繪製兩處）
("""            _t, _u = self._mnemonic(_m.get("caption") or _c["name"])""",
 """            _t, _u = self._mnemonic(
                _m.get("caption") or
                ("" if getattr(self, "preview_clean", True)
                 else _c["name"]))"""),
("""                text, _under = self._mnemonic(
                    m.get("caption") or ctl["name"])""",
 """                text, _under = self._mnemonic(
                    m.get("caption") or
                    ("" if getattr(self, "preview_clean", True)
                     else ctl["name"]))"""),
# CGroupBox Raised/Shadow 照值繪製
("""            elif cls == "VBX:CGroupBox":
                canvas.create_rectangle(
                    x0, y0 + 6, x1, y1, fill="",
                    outline="#808080", tags=tag)
                canvas.create_line(x0 + 1, y0 + 7, x1 - 1, y0 + 7,
                                   fill="white", tags=tag)""",
 """            elif cls == "VBX:CGroupBox":
                # 第三十輪 D：Raised（prop17）/Shadow（prop18）
                # 已存值照繪：Raised 凸起（灰框+內白線）、
                # Shadow 內凹（白框+內灰線）、皆否平框；
                # 舊版一律凸起。缺存維持舊近似。
                _cgp = app.get("props") or {}
                _raised = _cgp.get("17")
                _shadow = _cgp.get("18")
                if _shadow and not _raised:
                    _cg_out, _cg_in = "white", "#808080"
                elif _raised is not None and not _raised \\
                        and not _shadow:
                    _cg_out, _cg_in = "#808080", None
                else:
                    _cg_out, _cg_in = "#808080", "white"
                canvas.create_rectangle(
                    x0, y0 + 6, x1, y1, fill="",
                    outline=_cg_out, tags=tag)
                if _cg_in:
                    canvas.create_line(
                        x0 + 1, y0 + 7, x1 - 1, y0 + 7,
                        fill=_cg_in, tags=tag)"""),
]


def apply_to(path, groups):
    src = open(path, encoding="utf-8").read()
    for old, new in groups:
        n = src.count(old)
        assert n == 1, f"{path}: old occurs {n}x: {old[:80]!r}"
        src = src.replace(old, new)
    open(path, "w", encoding="utf-8").write(src)
    print("patched", path)


if __name__ == "__main__":
    pkg = sys.argv[1]
    apply_to(os.path.join(pkg, "vb1_decoder.py"),
             SHARED + DECODER_ONLY)
    apply_to(os.path.join(pkg, "vb1_gui.py"), SHARED + GUI_ONLY)
