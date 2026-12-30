#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v29 D 路 patch 套用器：對 pkg_before 副本套用表單九維度修正，
產出 pkg_after（decoder/GUI 共用 _fp_* 段同步）。
用法 apply_patch_v29d.py <in_dir> <out_dir>。只靜態改碼，不執行樣本。"""
import os, shutil, sys

REPLACEMENTS = []

# --- 1. SSRibbon tail 解析：PictureDn/DnChange 亦為 picture 型別
# （<i32 len><payload>），舊版把 prop0x12 當 4-byte 值讀，
# 其後的 AutoSize(prop0x14) 永遠讀不到（TicTacDrop 16 例
# autosize=None 誤判 crop）。THREED.VBX 屬性序：PictureUp
# 0x11/PictureDn 0x12/PictureDnChange 0x13/AutoSize 0x14。
REPLACEMENTS.append((
"""        sizes = {0x0F: 2, 0x12: 4, 0x13: 1, 0x14: 1, 0x15: 1,
                 0x17: 4, 0x18: 2, 0x19: 1}
        while i < len(tail):
            pid = tail[i]
            if pid == 0x11:             # PictureUp：<i32 len><payload>""",
"""        sizes = {0x0F: 2, 0x14: 1, 0x15: 1,
                 0x17: 4, 0x18: 2, 0x19: 1}
        while i < len(tail):
            pid = tail[i]
            if pid in (0x11, 0x12, 0x13):
                # PictureUp/Dn/DnChange：<i32 len><payload>
                # （第二十九輪 D：舊版 0x12 當 4-byte 值，
                # 其後 AutoSize 0x14 被截斷，16 例誤判 crop）"""))


REPLACEMENTS.append((
"""        autosize = props.get(0x14)
        mode = {1: "stretch", 2: "natural", 0: "crop-top-left"}.get(
            autosize, "crop-top-left")""",
"""        autosize = props.get(0x14)
        if autosize is None:
            # 舊文法 fallback（0x12=4-byte 值/0x13=1-byte）：
            # picture 文法讀不到 AutoSize 時才試，避免合成/
            # 異版串流退步；真樣本 FontMonster 以 picture
            # 文法讀得 AutoSize=0，不走此路（第二十九輪 D）
            _old = {}
            _sizes = {0x0F: 2, 0x12: 4, 0x13: 1, 0x14: 1,
                      0x15: 1, 0x17: 4, 0x18: 2, 0x19: 1}
            _i = 0
            while _i < len(tail):
                _pid = tail[_i]
                if _pid == 0x11:
                    if _i + 5 > len(tail):
                        break
                    _ln = struct.unpack_from(
                        "<i", tail, _i + 1)[0]
                    if _ln < 0 or _i + 5 + _ln > len(tail):
                        break
                    _old[_pid] = _ln
                    _i += 5 + _ln
                    continue
                if _pid not in _sizes or \
                        _i + 1 + _sizes[_pid] > len(tail):
                    break
                _old[_pid] = int.from_bytes(
                    tail[_i + 1:_i + 1 + _sizes[_pid]], "little")
                _i += 1 + _sizes[_pid]
            if _old.get(0x14) in (0, 1, 2):
                props = {k: v for k, v in _old.items()
                         if k not in (0x11,)}
                props.update({k: v for k, v in
                              ((0x11, props.get(0x11)),)
                              if v is not None})
                autosize = _old.get(0x14)
        mode = {1: "stretch", 2: "natural", 0: "crop-top-left"}.get(
            autosize, "crop-top-left")"""))

# --- 2. DragIcon clean 不繪旗標（GUI _draw_control extras 僅
# 除錯模式繪 inset 徽章，clean 預覽不繪，模式無效應）
REPLACEMENTS.append((
"""                    dragicon=bool(drag),""",
"""                    dragicon=bool(drag),
                    dragicon_clean_not_drawn=bool(drag),"""))

# --- 3. z-order：重疊對象全為祖先/後代或「證實不繪任何像素」
# 者（Line/Shape BorderStyle=0 證實、Label 透明+空 caption+
# 無框證實、Image 無圖+無框證實），z 對繪製結果無效應。
REPLACEMENTS.append((
"""        _z_ancestor = bool(
            geom and _clean(ctl) and _overlap_clean > 0
            and all(_pos_of[id(_o)] in _anc[pos]
                    or pos in _anc[_pos_of[id(_o)]]
                    for _o in _ovl_others))""",
"""        _z_ancestor = bool(
            geom and _clean(ctl) and _overlap_clean > 0
            and all(_pos_of[id(_o)] in _anc[pos]
                    or pos in _anc[_pos_of[id(_o)]]
                    for _o in _ovl_others))
        # 第二十九輪 D：重疊對象全為祖先/後代或證實不繪任何
        # 像素者（見 _fp_draws_nothing_proven），疊放次序對
        # 繪製結果無效應，計證實子帶
        # overlap_nothing_z_irrelevant；含一般重疊者維持推定。
        _z_nothing = bool(
            geom and _clean(ctl) and _overlap_clean > 0
            and not _z_ancestor
            and all(_pos_of[id(_o)] in _anc[pos]
                    or pos in _anc[_pos_of[id(_o)]]
                    or _fp_draws_nothing_proven(_o)
                    for _o in _ovl_others))"""))
REPLACEMENTS.append((
"""        _z_proven = _z_no_overlap or _z_ancestor or _z_notdrawn""",
"""        _z_proven = (_z_no_overlap or _z_ancestor or _z_notdrawn
                     or _z_nothing)"""))
REPLACEMENTS.append((
"""                           else "not_drawn_z_irrelevant"
                           if _z_notdrawn
                           else "record_order_inferred"),""",
"""                           else "not_drawn_z_irrelevant"
                           if _z_notdrawn
                           else "overlap_nothing_z_irrelevant"
                           if _z_nothing
                           else "record_order_inferred"),"""))
REPLACEMENTS.append((
"""                      "結果無效應（第二十八輪 D）"
                      if _z_notdrawn
                      else "記錄序=繪製序（無顯式 z 欄位；容器樹\"""",
"""                      "結果無效應（第二十八輪 D）"
                      if _z_notdrawn
                      else "重疊對象全為祖先/後代或證實不繪任何"
                      "像素者，z 對繪製結果無效應"
                      "（第二十九輪 D）"
                      if _z_nothing
                      else "記錄序=繪製序（無顯式 z 欄位；容器樹\""""))

# --- 4. 新增共用 helper + render 證據，擴充 font 證據
REPLACEMENTS.append((
'''def _fp_font_evidence(controls):''',
'''def _fp_draws_nothing_proven(ctl):
    """第二十九輪 D：控制項證實不繪任何像素（clean 預覽）。
    Line/Shape BorderStyle=0（stored/預設證實）且 Shape
    BackStyle 透明（stored 0/預設 0 證實）、FillStyle 非實心；
    Label BackStyle=0 stored 證實、caption 空證實、BorderStyle
    0/預設證實；Image 無圖片 payload 且 BorderStyle 0/預設
    證實（底透明已證實）。任一欄位推定即回 False，不灌分。"""
    _cls = ctl.get("class_name") or ""
    _app = ctl.get("appearance") or {}
    _conf = _app.get("confidence") or {}
    _bs = _app.get("border_style")
    if _bs is None:
        _bs = _app.get("border_style_default")
    _bs_proven = _conf.get("border_style") in ("證實", "預設證實")
    if _cls == "Line":
        return bool(_bs == 0 and _bs_proven)
    if _cls == "Shape":
        _back = _app.get("back_style")
        if _back is None:
            _back = _app.get("back_style_default")
        return bool(_bs == 0 and _bs_proven and _back == 0
                    and _conf.get("back_style") in ("證實", "預設證實")
                    and _app.get("fill_style") != 0)
    if _cls == "Label":
        _cap_proven = bool(
            ctl.get("caption") == ""
            and (ctl.get("caption_confidence") in ("證實", "預設證實")
                 or ctl.get("caption_source") in (
                     "ff00", "ff00-ff-u16", "ff00-seq")))
        return bool(_app.get("back_style") == 0
                    and _conf.get("back_style") == "證實"
                    and _cap_proven and _bs == 0 and _bs_proven)
    if _cls == "Image":
        _has_pic = any(p.get("payload") and not p.get("sentinel")
                       for p in ctl.get("pictures") or [])
        return bool(not _has_pic and _bs == 0 and _bs_proven
                    and _app.get("transparent_proven"))
    return False


def _fp_not_drawn_kinds(controls):
    """第二十九輪 D：clean 預覽不繪種類（逐控制項，None=繪製）。
    own=本體 Visible=False 證實、anc=祖先 Visible=False 證實、
    outside=表單外停放且幾何證實（同 z not_drawn 判準，
    Visible/幾何推定者不計）。"""
    _anc = []
    for _c in controls:
        _s = set()
        _p = _c.get("parent_pos")
        _seen = 0
        while _p is not None and 0 <= _p < len(controls) \\
                and _seen < 64:
            _s.add(_p)
            _p = controls[_p].get("parent_pos")
            _seen += 1
        _anc.append(_s)
    _kinds = []
    for _i, _c in enumerate(controls):
        _app = _c.get("appearance") or {}
        _conf = _app.get("confidence") or {}
        _kind = None
        if _c.get("geometry"):
            if _app.get("visible") is False and _conf.get(
                    "visible") in ("證實", "預設證實"):
                _kind = "own"
            elif any(
                    (controls[_a].get("appearance") or {}).get(
                        "visible") is False
                    and ((controls[_a].get("appearance") or {}).get(
                        "confidence") or {}).get("visible") in (
                            "證實", "預設證實")
                    for _a in _anc[_i]):
                _kind = "anc"
            elif _c.get("outside_form_full") and (
                    _c.get("geometry_evidence") or {}).get(
                        "confidence") == "證實":
                _kind = "outside"
        _kinds.append(_kind)
    return _kinds


def _fp_render_evidence(controls):
    """第二十九輪 D：顏色/邊框證據（原地寫 color_evidence/
    border_evidence）。clean 預覽不繪者（Visible=False 證實/
    祖先隱藏/表單外停放幾何證實）顏色與邊框對繪製結果
    無效應，計證實子帶 color_not_drawn_irrelevant/
    border_not_drawn_irrelevant（同 z not_drawn、font
    no_glyphs 先例；v28 明列待鏡像裁決，本輪一致化）。
    繪製者維持原分級（stored/default 證實、其餘推定），
    本函數不晉級繪製者。"""
    _kinds = _fp_not_drawn_kinds(controls)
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
                      "繪製者顏色分級見 appearance 欄位")}
        _c["border_evidence"] = {
            "confidence": "證實" if _nd else "推定",
            "basis_band": ("border_not_drawn_irrelevant" if _nd
                           else "border_render_as_classified"),
            "not_drawn_kind": _kind,
            "basis": ("clean 預覽不繪（Visible=False 證實/祖先"
                      "隱藏/表單外停放幾何證實），邊框對繪製"
                      "結果無效應（第二十九輪 D）" if _nd else
                      "繪製者邊框分級見 appearance 欄位")}
    return controls


def _fp_font_evidence(controls):'''))

# font 證據擴充 not_drawn 子帶
REPLACEMENTS.append((
"""    _stored_src = ("ff00", "ff00-ff-u16", "ff00-seq",
                   "vbx-prop11-seq", "vbx-prop15-seq",
                   "vbx-prop22-seq", "vbx-prop33-seq",
                   "vbx-prop0-seq")
    for _c in controls:""",
"""    _stored_src = ("ff00", "ff00-ff-u16", "ff00-seq",
                   "vbx-prop11-seq", "vbx-prop15-seq",
                   "vbx-prop22-seq", "vbx-prop33-seq",
                   "vbx-prop0-seq")
    _nd_kinds = _fp_not_drawn_kinds(controls)
    for _c, _nd_kind in zip(controls, _nd_kinds):"""))
REPLACEMENTS.append((
"""        _no_glyphs = bool(
            _c.get("class_name") in _cap_only
            and _c.get("geometry") and _cap_proven
            and not _app.get("font"))
        _c["font_evidence"] = {
            "confidence": "證實" if _no_glyphs else "推定",
            "basis_band": ("font_no_glyphs_empty_caption_proven"
                           if _no_glyphs
                           else "font_default_or_parsed_inferred"),
            "basis": ("caption 空且證實、無解析字型，設計時"
                      "預覽無字形，字型無效應（第二十八輪 D）"
                      if _no_glyphs else
                      "解析字型證實或缺存預設推定，見 appearance"
                      " font/font_default 分級")}""",
"""        _no_glyphs = bool(
            _c.get("class_name") in _cap_only
            and _c.get("geometry") and _cap_proven
            and not _app.get("font"))
        # 第二十九輪 D：clean 預覽不繪者字型無效應（同 z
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
                      " font/font_default 分級")}"""))


# --- 4b. SSRibbon AutoSize=0/2 小圖置中原尺寸（舊版 crop
# 左上；AutoSize 已存證實後模式為 natural-centered）
_GUI_PNG1 = (
"""        elif mode == "crop":
            dw, dh = w, h""",
"""        elif mode in ("crop", "center"):
            dw, dh = w, h""")
_GUI_PNG2 = (
"""        ox = (tw - dw) // 2 if mode == "fit" else 0
        oy = (th - dh) // 2 if mode == "fit" else 0""",
"""        ox = (tw - dw) // 2 if mode in ("fit", "center") else 0
        oy = (th - dh) // 2 if mode in ("fit", "center") else 0""")

# GUI 專屬：SSRibbon 繪製模式（套用位置 vb1_gui.py
# _draw_control 圖片分支；decoder 無此段，略過）
_GUI_OLD = (
    '                if cls == "Image":\n'
    '                    mode = "stretch" if pm.get("stretch")'
    ' else "crop"\n'
    '                elif pm.get("mode") in ("stretch-metafile",\n'
    '                                        "stretch"):\n'
    '                    mode = "stretch"\n'
    '                else:\n'
    '                    mode = "crop"')
_GUI_NEW = (
    '                if cls == "Image":\n'
    '                    mode = "stretch" if pm.get("stretch")'
    ' else "crop"\n'
    '                elif cls == "VBX:SSRibbon" and \\\n'
    '                        pm.get("autosize") != 1:\n'
    '                    # 第二十九輪 D：AutoSize 0/2/缺存預設 2\n'
    '                    # 圖原尺寸置中（舊版 crop 左上）\n'
    '                    mode = "center"\n'
    '                elif pm.get("mode") in ("stretch-metafile",\n'
    '                                        "stretch"):\n'
    '                    mode = "stretch"\n'
    '                else:\n'
    '                    mode = "crop"')
GUI_ONLY = [_GUI_PNG1, _GUI_PNG2, (_GUI_OLD, _GUI_NEW)]

# --- 5. 呼叫點（VB1 + VB2/3 兩處，兩檔同形）
REPLACEMENTS.append((
"""\n    _fp_font_evidence(controls)  # 第二十八輪 D\n""",
"""\n    _fp_font_evidence(controls)  # 第二十八輪 D\n    _fp_render_evidence(controls)  # 第二十九輪 D\n"""))
REPLACEMENTS.append((
"""        _fp_font_evidence(controls)  # 第二十八輪 D""",
"""        _fp_font_evidence(controls)  # 第二十八輪 D
        _fp_render_evidence(controls)  # 第二十九輪 D"""))


def patch_file(src, dst):
    text = open(src, encoding="utf-8").read()
    reps = REPLACEMENTS + (GUI_ONLY if "gui" in os.path.basename(src)
                           else [])
    for old, new in reps:
        n = text.count(old)
        assert n == 1, f"{src}: replacement count {n} for {old[:60]!r}"
        text = text.replace(old, new)
    open(dst, "w", encoding="utf-8").write(text)
    print("patched", dst)


if __name__ == "__main__":
    in_dir, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    for name in ("vb1_decoder.py", "vb1_gui.py"):
        patch_file(os.path.join(in_dir, name),
                   os.path.join(out_dir, name))
