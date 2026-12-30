#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v35D patch: 套用到 pkg_before 副本 -> pkg_after (decoder+gui 共用段)。
用法 apply_patch_v35d.py <dir>。每處替換次數斷言。"""
import os, sys
D = sys.argv[1]

# (old, new, count_decoder, count_gui)
PATCHES = [
# 1. Data 類別碼 0x25 (Infothek Datacontrol 串流與 VB3 Data propmap 吻合)
('''    0x17: "Line", 0x18: "Image",
}''',
 '''    0x17: "Line", 0x18: "Image",
    # 第三十五輪 D：Data 類別碼 0x25（Infothek Editform
    # Datacontrol 串流 25 ff02 geom8 後 prop7/18/19/22/23/24
    # u8、25 Caption str 'Data'、27 u16，整鏈走完且與 VB3
    # runtime Data propmap 序號吻合；舊表漏列判未知類別）
    0x25: "Data",
}''', 1, 1),
('''               0x10: 4, 0x11: 4, 0x12: 4, 0x16: 4, 0x18: 3}''',
 '''               0x10: 4, 0x11: 4, 0x12: 4, 0x16: 4, 0x18: 3, 0x25: 2}''', 1, 1),
('''    if out["class_name"] is None and stream[0] <= 0x20:''',
 '''    if out["class_name"] is None and stream[0] <= 0x25:''', 1, 1),
# 2. 型別表: Form48 MDIChild bool + Data 槽位
('''_fp_pt(["TextBox"], [41], "str")''',
 '''# 第三十五輪 D：Form48 MDIChild=bool（VB2/VB3 Form propmap
# 序號 48；92 支 prop48 表單值 255、整鏈走完至 ff 尾段，
# u16/i32/str 試走失敗或值不合理，probe8；舊漏型使 0x80 型
# 等表單 appearance parse_fail、BackColor prop3 已存值漏讀）
_fp_pt(["Form"], [48], "bool")
# 第三十五輪 D：Data 幾何 prop2 geom8（Left2 起合併序列化，
# 同 HScrollBar）、Connect18/DatabaseName19/Exclusive22/
# ReadOnly23/RecordSource24=u8、Caption25=str、Options27=u16、
# BackColor28/ForeColor29=color（VB3 Data propmap 序號，
# Infothek 1 例整鏈走完）
_fp_pt(["Data"], [2], "geom8")
_fp_pt(["Data"], [18, 19, 22, 23, 24], "u8")
_fp_pt(["Data"], [25], "str")
_fp_pt(["Data"], [27], "u16")
_fp_pt(["Data"], [28, 29], "color")
_fp_pt(["TextBox"], [41], "str")''', 1, 1),
# 3. Data 顏色槽對映
('''                    "VBX:ClfFld100": 2}, "證實"),''',
 '''                    "VBX:ClfFld100": 2,
                    # 第三十五輪 D：Data BackColor28 (propmap)
                    "Data": 28}, "證實"),''', 1, 1),
('''                    "VBX:SSMenu": 10}, "證實"),''',
 '''                    "VBX:SSMenu": 10,
                    # 第三十五輪 D：Data ForeColor29 (propmap)
                    "Data": 29}, "證實"),''', 1, 1),
('''    "CommandButton": ("back_color",),''',
 '''    "CommandButton": ("back_color",),
    "Data": ("back_color", "fore_color"),''', 1, 1),
# 4. Data caption 槽 25
('''                "VBX:FXLabel": 20}.get(out["class_name"])''',
 '''                "VBX:FXLabel": 20,
                # 第三十五輪 D：Data Caption25 (propmap)
                "Data": 25}.get(out["class_name"])''', 1, 1),
# 5. ControlBox/Max/Min 描述子預設 True 預設證實
('''    # 第三十四輪 E：Form MaxButton38/MinButton39/ControlBox40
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
            conf[_fld] = "未解"''',
 '''    # 第三十四輪 E：Form MaxButton38/MinButton39/ControlBox40
    # （runtime propmap 序號，u8 型別既有）。stored 值全語料
    # 僅 0（稀疏序列化）；stored 0 且文法走完計證實。
    # ControlBox=False 時標題列無系統選單圖示，GUI 不繪
    # Icon（picture 證據子帶）。
    # 第三十五輪 D：三者描述子 default=-1（VBRUN100/200/300
    # 靜態探針一致，Form 陣列鄰居 Icon/LinkTopic/LinkMode
    # 指紋，probe5），缺存且文法走完判 True 預設證實
    # （同 Visible/Enabled v25 標準）；Icon 繪製 fit 縮放
    # 仍推定，不因 ControlBox 證實晉級 picture。
    for _fld, _pid in (("max_button", 38), ("min_button", 39),
                       ("control_box", 40)):
        if cls == "Form" and _pid in props:
            out[_fld] = bool(props[_pid])
            conf[_fld] = base
        elif cls == "Form" and ok:
            out[_fld] = True
            conf[_fld] = "預設證實"
        elif cls == "Form":
            out[_fld] = None
            conf[_fld] = "未解"''', 1, 1),
# 6. Line 端點錨定覆寫 + 錨定幾何救援放寬 + 錯位掃描採用錨定
('''        if len(pts) == 4:
            x1, y1, x2, y2 = pts[3], pts[4], pts[5], pts[6]''',
 '''        if len(pts) == 4:
            x1, y1, x2, y2 = pts[3], pts[4], pts[5], pts[6]
            # 第三十五輪 D：循序文法錨定端點覆寫掃描首命中
            # （TurboThought LineWWW[5] 掃描 X2 誤取 512、
            # 錨定 props3-6=670/0/670/840 整鏈走完，真缺陷）
            _lanch = _fp_anchored_geometry(stream, "Line")
            if _lanch and _lanch["parse_ok"] and \\
                    _lanch.get("line_points"):
                x1, y1, x2, y2 = _lanch["line_points"]''', 1, 1),
('''    _anch = _fp_anchored_geometry(stream, out["class_name"])
    if _anch and _fp_geom_plausible(_anch["vals"], form_geom) and (
            out["geometry"] is None
            or (_anch["parse_ok"] and _anch["unique_pid_table"]
                and list(_anch["vals"]) != list(out["geometry"]))):''',
 '''    _anch = _fp_anchored_geometry(stream, out["class_name"])
    # 第三十五輪 D：錨定救援放寬 left/top 下限（掃描合理性
    # -3000 為假候選過濾，非證據門檻；文法走完+pid 唯一+
    # 尺寸正值的已存幾何即使停放表單外左側 -7320 仍是還原
    # 值，92 支 MDIChild/Frame/PictureBox 各 1 例舊判無幾何）。
    # 錯位掃描簽名（掃描值前三 = 錨定值後三，marker 落在
    # 幾何 span 內錯一欄）時採用錨定值，pid 歧義者分級
    # 維持推定（MhInvisible 1 例）。
    _anch_size_ok = bool(_anch and 0 < _anch["vals"][2] <= 40000
                         and 0 < _anch["vals"][3] <= 40000)
    _shifted = bool(_anch and out["geometry"]
                    and list(out["geometry"][:3])
                    == list(_anch["vals"][1:4])
                    and list(out["geometry"]) != list(_anch["vals"]))
    if _anch and _anch_size_ok and (
            _fp_geom_plausible(_anch["vals"], form_geom)
            or (_anch["parse_ok"] and _anch["unique_pid_table"])) and (
            out["geometry"] is None
            or (_anch["parse_ok"] and _anch["unique_pid_table"]
                and list(_anch["vals"]) != list(out["geometry"]))
            or (_anch["parse_ok"] and _shifted)):''', 1, 1),
# 7. z flat-at 內部平塗子帶
('''        _flat_self = _fp_flat_paint_color(ctl)''',
 '''        _flat_self = _fp_flat_paint_color(ctl)
        # 第三十五輪 D：重疊區逐對象平塗（內部平塗子帶，
        # 見 _fp_flat_paint_color_at）：本體與全部重疊對象
        # 在各自重疊區皆證實單色且同色者 z 無效應。
        _z_flat_at = bool(
            geom and _clean(ctl) and _overlap_clean > 0
            and not _z_ancestor and not _z_nothing
            and not _z_subset and not _z_self_nothing
            and all(_pos_of[id(_o)] in _anc[pos]
                    or pos in _anc[_pos_of[id(_o)]]
                    or _fp_draws_nothing_proven(_o)
                    or (_fp_flat_paint_color_at(ctl, _inter)
                        and _fp_flat_paint_color_at(ctl, _inter)
                        == _fp_flat_paint_color_at(_o, _inter))
                    for _o, _inter in zip(_ovl_others,
                                          _ovl_inters)))''', 1, 1),
('''        _z_proven = (_z_no_overlap or _z_ancestor or _z_notdrawn
                     or _z_nothing or _z_subset
                     or _z_self_nothing or _z_flat)''',
 '''        _z_proven = (_z_no_overlap or _z_ancestor or _z_notdrawn
                     or _z_nothing or _z_subset
                     or _z_self_nothing or _z_flat or _z_flat_at)''', 1, 1),
('''                           else "overlap_flat_same_color_"
                                "z_irrelevant"
                           if _z_flat''',
 '''                           else "overlap_flat_same_color_"
                                "z_irrelevant"
                           if _z_flat
                           else "overlap_flat_interior_"
                                "same_color_z_irrelevant"
                           if _z_flat_at''', 1, 1),
('''                      else "本體與重疊對象皆證實單色平塗且同色，"
                      "重疊區繪製結果與疊放次序無關"
                      "（第三十四輪 E）"
                      if _z_flat''',
 '''                      else "本體與重疊對象皆證實單色平塗且同色，"
                      "重疊區繪製結果與疊放次序無關"
                      "（第三十四輪 E）"
                      if _z_flat
                      else "本體與重疊對象在重疊區皆證實單色"
                      "平塗且同色（邊框/字形/斜邊內縮外），"
                      "z 對繪製結果無效應（第三十五輪 D）"
                      if _z_flat_at''', 1, 1),
('''    if _geom is not None and (_fp_valid_geometry(_geom) or _line_ok):''',
 '''    # 第三十五輪 D：錨定證實幾何（文法走完+pid 唯一）即使
    # left/top < -3000 停放表單外仍保留（合理性下限為掃描
    # 假候選過濾；舊版救援採用後在此被丟棄，3 例）
    _anchored_ok = bool(
        _geom and len(_geom) == 4 and _geom[2] > 0 and _geom[3] > 0
        and (ctl.get("geometry_evidence") or {}).get(
            "confidence") == "證實")
    if _geom is not None and (_fp_valid_geometry(_geom) or _line_ok
                              or _anchored_ok):''', 0, 1),
('''            _bg = "#808080"
            canvas.create_rectangle(0, 0, ox - 3, max_y + 60,
                                    fill=_bg, outline="")
            canvas.create_rectangle(ox + win_w + 3, 0, max_x + 400,
                                    max_y + 60, fill=_bg, outline="")
            canvas.create_rectangle(0, client_y + win_h + 3,
                                    max_x + 400, max_y + 60,
                                    fill=_bg, outline="")
            canvas.create_rectangle(0, 0, max_x + 400,
                                    oy - title_h - 3,
                                    fill=_bg, outline="")''',
 '''            _bg = "#808080"
            # 第三十五輪 D：遮罩範圍加大（錨定救援之巨大
            # Frame 高 19995 twips 溢出舊 max_y+60 遮罩外）
            _mx = max(max_x, ox + win_w) + 4000
            _my = max(max_y, client_y + win_h) + 4000
            canvas.create_rectangle(0, 0, ox - 3, _my,
                                    fill=_bg, outline="")
            canvas.create_rectangle(ox + win_w + 3, 0, _mx, _my,
                                    fill=_bg, outline="")
            canvas.create_rectangle(0, client_y + win_h + 3,
                                    _mx, _my,
                                    fill=_bg, outline="")
            canvas.create_rectangle(0, 0, _mx,
                                    oy - title_h - 3,
                                    fill=_bg, outline="")''', 0, 1),
]

FLAT_AT = '''

def _fp_flat_paint_color_at(ctl, inter):
    """第三十五輪 D：控制項在重疊區 inter 證實單色平塗回顏色。

    擴充 _fp_flat_paint_color（全矩形平塗）至內部平塗：
    Label 空 caption 不透明 BorderStyle1（內縮 30 twips 避
    邊框）、PictureBox 無圖 BorderStyle1 同理、Shape 矩形
    （shape 缺存預設 0）FillStyle0 實心 FillColor 證實/預設
    （內縮邊框寬+15）、TextBox Text 空證實底色證實/預設
    BorderStyle0/1（bs1 內縮 45）、Frame/SSPanel 空 caption
    底色證實/預設（內縮 120/90 避框線/斜邊/caption 缺口）、
    CheckBox/OptionButton 空 caption（重疊區全在字形盒右側
    270 twips 外）、CommandButton 空 caption 無圖底色已存
    證實（內縮 60 避按鈕斜邊；底色缺存預設繪製推定不入）。
    任一欄推定回 None，不灌分。"""
    _full = _fp_flat_paint_color(ctl)
    if _full:
        return _full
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

    def _cap_empty():
        return bool(ctl.get("caption") == "" and (
            ctl.get("caption_confidence") in ("證實", "預設證實")
            or ctl.get("caption_source") in (
                "ff00", "ff00-seq", "caption-absent-empty-proven",
                "vbx-prop11-seq", "vbx-prop15-seq")))

    _col = _app.get("back_color") or _app.get("back_color_default")
    _col_ok = bool(_col and _conf.get("back_color")
                   in ("證實", "預設證實"))
    _bs = _app.get("border_style")
    if _bs is None:
        _bs = _app.get("border_style_default")
    _bs_ok = _conf.get("border_style") in ("證實", "預設證實")
    if _cls == "Label" and _cap_empty() and _col_ok:
        _back = _app.get("back_style")
        if _back is None:
            _back = _app.get("back_style_default")
        if _back == 1 and _conf.get("back_style") in (
                "證實", "預設證實") and _bs == 1 and _bs_ok \\
                and _inset(30):
            return _col
        return None
    if _cls == "PictureBox" and _col_ok and _bs == 1 and _bs_ok \\
            and _inset(30) and not any(
                p.get("payload") and not p.get("sentinel")
                for p in ctl.get("pictures") or []):
        return _col
    if _cls == "Shape":
        _fcol = _app.get("fill_color") or _app.get(
            "fill_color_default")
        if (_app.get("shape") in (None, 0)
                and _app.get("fill_style") == 0 and _fcol
                and _conf.get("fill_color") in ("證實", "預設證實")
                and _inset(max(_app.get("border_width") or 1, 1)
                           * 15 + 15)):
            return _fcol
        return None
    if _cls == "TextBox" and _col_ok and ctl.get("text") == "" \\
            and ctl.get("text_confidence") in ("證實", "預設證實") \\
            and _bs in (0, 1) and _bs_ok \\
            and _inset(45 if _bs == 1 else 0):
        return _col
    if _cls == "Frame" and _cap_empty() and _col_ok and _inset(120):
        return _col
    if _cls == "VBX:SSPanel" and _cap_empty() and _col_ok \\
            and _inset(90):
        return _col
    if _cls in ("CheckBox", "OptionButton") and _cap_empty() \\
            and _col_ok and inter[0] >= _g[0] + 270:
        return _col
    if _cls == "CommandButton" and _cap_empty() \\
            and _app.get("back_color") \\
            and _conf.get("back_color") == "證實" and _inset(60) \\
            and not any(p.get("payload")
                        for p in ctl.get("pictures") or []):
        return _app["back_color"]
    return None
'''

for fname, idx in (("vb1_decoder.py", 2), ("vb1_gui.py", 3)):
    path = os.path.join(D, fname)
    src = open(path, encoding="utf-8").read()
    for old, new, cd, cg in PATCHES:
        want = cd if idx == 2 else cg
        got = src.count(old)
        assert got == want, (fname, got, want, old[:70])
        src = src.replace(old, new)
    # flat_at 函數接在 _fp_flat_paint_color 之後 (_fp_draws_nothing_proven 前)
    anchor = "\n\ndef _fp_draws_nothing_proven(ctl):"
    assert src.count(anchor) == 1, fname
    src = src.replace(anchor, FLAT_AT + anchor)
    open(path, "w", encoding="utf-8").write(src)
    print(fname, "patched", len(PATCHES) + 1)
