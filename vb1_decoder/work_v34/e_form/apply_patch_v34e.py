#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第三十四輪 E 路 patch 套用器（可重現）。
用法：apply_patch_v34e.py <decoder.py> <gui.py>
共用段編輯套兩檔，GUI 專屬編輯只套 gui。每處 old 必須恰出現
指定次數，否則中止不寫。"""
import sys

SHARED = [
    # 1) 型別表補齊：TextBox41 DataSource=str（Infothek Editform
    #    20/20 'Datacontrol' 整鏈走完）、CheckBox23 TabStop=bool
    #    （runtime propmap 序號，值 0 後接 ff 尾段，2 例）、
    #    FileListBox16 ReadOnly=bool（runtime propmap 序號，1 例）、
    #    GRAPH51 (Help)=u8（值 0 後接 prop61 i32 整鏈，1 例）
    ("""_fp_pt(["VBX:GRAPH"], [35, 37, 40, 41], "u8")""",
     """_fp_pt(["VBX:GRAPH"], [35, 37, 40, 41], "u8")
# 第三十四輪 E：0x80 型表單（v33 B 路收錄）串流型別補齊。
# TextBox41 DataSource=str（Infothek Editform 20 例皆
# 'Datacontrol'、整鏈走完；prop42 DataField 型別仍未證不補）、
# CheckBox23 TabStop=bool（runtime propmap 序號，BubbleChart
# 2 例值 0 後接 ff 事件尾段）、FileListBox16 ReadOnly=bool
# （runtime propmap 序號，1 例）、GRAPH51 (Help)=u8（Infothek
# Graphform 1 例值 0 後接 prop61 i32 整鏈走完）。
_fp_pt(["TextBox"], [41], "str")
_fp_pt(["CheckBox"], [23], "bool")
_fp_pt(["FileListBox"], [16], "bool")
_fp_pt(["VBX:GRAPH"], [51], "u8")""", 1),
    # 2) Form appearance：ControlBox/Max/MinButton 欄位
    ("""    out["scale_mode"] = props.get(25) if cls == "Form" else \\
        (props.get(26) if cls == "PictureBox" else None)""",
     """    # 第三十四輪 E：Form MaxButton38/MinButton39/ControlBox40
    # （runtime propmap 序號，u8 型別既有）。stored 值全語料
    # 僅 0（稀疏序列化，缺存=預設 True 推定不計證實）；stored
    # 0 且文法走完計證實。ControlBox=False 時標題列無系統
    # 選單圖示，GUI 不繪 Icon（picture 證據子帶）。
    for _fld, _pid in (("max_button", 38), ("min_button", 39),
                       ("control_box", 40)):
        if cls == "Form" and _pid in props:
            out[_fld] = bool(props[_pid])
            conf[_fld] = base
        elif cls == "Form":
            out[_fld] = None
            conf[_fld] = "未解"
        else:
            out[_fld] = None
            conf[_fld] = "不適用"
    out["scale_mode"] = props.get(25) if cls == "Form" else \\
        (props.get(26) if cls == "PictureBox" else None)""", 1),
    # 3) z 同色平塗 helper（插在 _fp_draws_nothing_proven 前）
    ("""def _fp_draws_nothing_proven(ctl):""",
     '''def _fp_flat_paint_color(ctl):
    """第三十四輪 E：控制項證實為單色平塗（回顏色 hex 或 None）。
    Label：caption 空證實、BackStyle 不透明（stored 1 或缺存
    預設 1 預設證實）、BorderStyle 0 證實/預設證實、底色
    stored/預設證實。PictureBox：無圖片 payload、BorderStyle
    0 證實/預設證實、底色 stored/預設證實。任一欄推定回 None。
    兩平塗同色者重疊區繪製結果與 z 序無關。"""
    _cls = ctl.get("class_name") or ""
    _app = ctl.get("appearance") or {}
    _conf = _app.get("confidence") or {}
    if not _app.get("parse_ok"):
        return None
    _col = _app.get("back_color") or _app.get("back_color_default")
    if not _col or _conf.get("back_color") not in ("證實", "預設證實"):
        return None
    _bs = _app.get("border_style")
    if _bs is None:
        _bs = _app.get("border_style_default")
    if _bs != 0 or _conf.get("border_style") not in ("證實", "預設證實"):
        return None
    if _cls == "Label":
        _cap_proven = bool(
            ctl.get("caption") == ""
            and (ctl.get("caption_confidence") in ("證實", "預設證實")
                 or ctl.get("caption_source") in (
                     "ff00", "ff00-ff-u16", "ff00-seq",
                     "caption-absent-empty-proven")))
        _back = _app.get("back_style")
        if _back is None:
            _back = _app.get("back_style_default")
        if _cap_proven and _back == 1 and _conf.get(
                "back_style") in ("證實", "預設證實"):
            return _col
        return None
    if _cls == "PictureBox":
        _has_pic = any(p.get("payload") and not p.get("sentinel")
                       for p in ctl.get("pictures") or [])
        if not _has_pic:
            return _col
    return None


def _fp_draws_nothing_proven(ctl):''', 1),
    # 4) z 證據：同色平塗子帶（_z_self_nothing 後）
    ("""        _z_proven = (_z_no_overlap or _z_ancestor or _z_notdrawn
                     or _z_nothing or _z_subset
                     or _z_self_nothing)""",
     """        # 第三十四輪 E：本體與全部重疊對象皆證實單色平塗且
        # 同色（空 Label/無圖 PictureBox，見
        # _fp_flat_paint_color），重疊區繪製結果與疊放次序
        # 無關，計證實子帶 overlap_flat_same_color_z_irrelevant。
        _flat_self = _fp_flat_paint_color(ctl)
        _z_flat = bool(
            geom and _clean(ctl) and _overlap_clean > 0
            and not _z_ancestor and not _z_nothing
            and not _z_subset and not _z_self_nothing
            and _flat_self
            and all(_pos_of[id(_o)] in _anc[pos]
                    or pos in _anc[_pos_of[id(_o)]]
                    or _fp_draws_nothing_proven(_o)
                    or _fp_flat_paint_color(_o) == _flat_self
                    for _o in _ovl_others))
        _z_proven = (_z_no_overlap or _z_ancestor or _z_notdrawn
                     or _z_nothing or _z_subset
                     or _z_self_nothing or _z_flat)""", 1),
    ("""                           else "overlap_nothing_self_"
                                "z_irrelevant"
                           if _z_self_nothing""",
     """                           else "overlap_nothing_self_"
                                "z_irrelevant"
                           if _z_self_nothing
                           else "overlap_flat_same_color_"
                                "z_irrelevant"
                           if _z_flat""", 1),
    ("""                      else "本體證實不繪任何像素，z 對繪製結果"
                      "無效應（第三十二輪 D）"
                      if _z_self_nothing""",
     """                      else "本體證實不繪任何像素，z 對繪製結果"
                      "無效應（第三十二輪 D）"
                      if _z_self_nothing
                      else "本體與重疊對象皆證實單色平塗且同色，"
                      "重疊區繪製結果與疊放次序無關"
                      "（第三十四輪 E）"
                      if _z_flat""", 1),
]

GUI_ONLY = [
    # 5) GUI form_preview_data magic 收 0x80 型（v33 B 路 decoder
    #    三處已收，GUI 漏改：0x80 表單退回報告 fallback，圖片
    #    payload 缺失、幾何/外觀非串流解析）
    ("""    magic = b"\\xff\\xcc\\x2b\\x00" if ver == 2 else b"\\xff\\xcc\\x2c\\x00\"""",
     """    # 第三十四輪 E：表單 magic 第 4 byte 0x00/0x80 兩型皆收
    # （v33 B 路 decoder 三處已收、GUI form_preview_data 漏改；
    # 0x80 型表單原退回報告 fallback，圖片 payload 缺失且
    # 幾何/外觀非串流解析，92 支 20 張表單受影響）。
    magic3 = b"\\xff\\xcc\\x2b" if ver == 2 else b"\\xff\\xcc\\x2c\"""", 1),
    ("""        if blob and blob[:4] == magic:""",
     """        if blob and blob[:3] == magic3 and len(blob) > 3 \\
                and blob[3] in (0x00, 0x80):""", 1),
    # 6) GUI Icon 繪製：ControlBox=False / BorderStyle=0 不繪
    ("""        draw_chrome()
        for pic in form.get("pictures") or []:
            if pic.get("prop") == 0x23 and pic.get("payload"):""",
     """        draw_chrome()
        # 第三十四輪 E：ControlBox=False 已存證實（prop40=0）
        # 或 BorderStyle=0 已存證實時，標題列無系統選單圖示，
        # 不繪 Icon（舊版一律繪製，63/213 例誤繪）。
        _icon_off = bool(
            (_fapp.get("control_box") is False
             and (_fapp.get("confidence") or {}).get(
                 "control_box") == "證實")
            or (_fapp.get("border_style") == 0
                and (_fapp.get("confidence") or {}).get(
                    "border_style") == "證實"))
        for pic in form.get("pictures") or []:
            if pic.get("prop") == 0x23 and pic.get("payload") \\
                    and not _icon_off:""", 1),
]


def apply(path, edits, label):
    src = open(path, encoding="utf-8").read()
    for old, new, cnt in edits:
        found = src.count(old)
        if found != cnt:
            raise SystemExit(
                f"{label}: old 出現 {found} 次（預期 {cnt}）："
                f"{old[:80]!r}")
        src = src.replace(old, new)
    open(path, "w", encoding="utf-8").write(src)
    print(label, "edits", len(edits), "ok")


if __name__ == "__main__":
    dec, gui = sys.argv[1], sys.argv[2]
    apply(dec, SHARED, "decoder")
    apply(gui, SHARED + GUI_ONLY, "gui")
