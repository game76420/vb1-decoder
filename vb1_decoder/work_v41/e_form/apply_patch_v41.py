#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v41E 套用修改到 vb1_decoder.py + vb1_gui.py（共用段雙檔同步）。
證據: VB40016.DLL seg50 類別 propmap 靜態提取
(probe_vb4_propmap2.py / vb4_propmap.json)。"""
import sys

def sub(src, old, new, cnt=1):
    assert src.count(old) >= cnt, old[:80]
    return src.replace(old, new, cnt)

SHARED = []
# 1) EV map Dir/Drive/File 更正 (8,9)
SHARED.append((
    '"PictureBox": (9, 10), "DirListBox": (9, 10),\n'
    '    "DriveListBox": (9, 10), "FileListBox": (9, 10),',
    '"PictureBox": (9, 10),\n'
    '    # v41E 更正: Dir/Drive/File Enabled=8/Visible=9\n'
    '    # (VBRUN200/300 與 VB40016 propmap 序號; 舊 (9,10)\n'
    '    # 誤讀 Visible 為 Enabled、MousePointer 為 Visible,\n'
    '    # 92 支 Dir4+File8 例 Visible=False 誤繪)\n'
    '    "DirListBox": (8, 9), "DriveListBox": (8, 9),\n'
    '    "FileListBox": (8, 9),'))
# 2) VB4 顏色預設/Appearance 表 (加在 _FP_COLOR_DEFAULTS 後)
SHARED.append((
    '''_FP_COLOR_DEFAULTS = {
    "back_color": (0x80000005, "#ffffff", "COLOR_WINDOW"),
    "fore_color": (0x80000008, "#000000", "COLOR_WINDOWTEXT"),
    "border_color": (0x80000008, "#000000", "COLOR_WINDOWTEXT"),
    "fill_color": (0, "#000000", "RGB(0,0,0)"),
}''',
    '''_FP_COLOR_DEFAULTS = {
    "back_color": (0x80000005, "#ffffff", "COLOR_WINDOW"),
    "fore_color": (0x80000008, "#000000", "COLOR_WINDOWTEXT"),
    "border_color": (0x80000008, "#000000", "COLOR_WINDOWTEXT"),
    "fill_color": (0, "#000000", "RGB(0,0,0)"),
}
# v41E: VB4 顏色預設分兩套 (VB40016 seg50 propmap 共通碼:
# -4 BackColor 預設 0x80000005 COLOR_WINDOW / -59 BackColor
# 預設 0x8000000f COLOR_BTNFACE; -5 ForeColor 0x80000008 /
# -60 ForeColor 0x80000012 COLOR_BTNTEXT)。btnface 類:
# Form/MDIForm? (MDI -4) PictureBox/Label/Frame/
# CommandButton/CheckBox/OptionButton 用 -59/-60, 其餘
# (TextBox/ListBox/ComboBox/Dir/Drive/File/Data/Shape)
# 用 -4/-5 同 VB1-3。hex 為 Win3.1 系統色近似對映
# (_FP_SYS_COLORS), raw 值證實。
_VB4_BTNFACE_CLASSES = {"Form", "PictureBox", "Label", "Frame",
                        "CommandButton", "CheckBox",
                        "OptionButton"}
_VB4_COLOR_DEFAULTS = {
    "back_color": (0x8000000F, "#c0c0c0", "COLOR_BTNFACE"),
    "fore_color": (0x80000012, "#000000", "COLOR_BTNTEXT"),
}
# v41E: VB4 Appearance pid (propmap 證實, 共通碼 -57,
# 描述子預設 1=3D, 0=Flat; 11 支 stored 全為 0 稀疏序列化)
_VB4_APPEARANCE_PID = {
    "Form": 65, "MDIForm": 65, "PictureBox": 59, "Label": 39,
    "Frame": 29, "CommandButton": 31, "CheckBox": 34,
    "OptionButton": 31, "ComboBox": 43, "ListBox": 44,
    "TextBox": 48, "DriveListBox": 32, "DirListBox": 33,
    "FileListBox": 43, "Image": 21, "Data": 39}'''))
# 3) appearance 函式簽名 tier_cap -> vb4
SHARED.append((
    '''def _fp_appearance_from_props(props, class_name, ok, err,
                              font_override=None, tier_cap=None):
    """v40E：由已解析 props 衍生 appearance（VB4 屬性串流
    共用；tier_cap="推定" 時證實/預設證實一律降推定/預設推定，
    font_override 字型物件形證實除外）。"""''',
    '''def _fp_appearance_from_props(props, class_name, ok, err,
                              font_override=None, vb4=False):
    """v40E：由已解析 props 衍生 appearance（VB4 屬性串流
    共用）。v41E: VB4 pid 語意已由 VB40016.DLL seg50
    類別 propmap 靜態提取證實 (共通碼表+per-class 表,
    index=串流 pid), 不再整體降級; vb4=True 時顏色預設
    改 btnface/btntext 套、加 Appearance 欄位。"""'''))
# 4) 顏色預設套用
SHARED.append((
    '''            _cust = _FP_COLOR_DEFAULT_CUSTOM.get((cls, field))
            if _cust is not None:
                draw, dhex = _cust
            else:
                draw, dhex, _dname = _FP_COLOR_DEFAULTS[field]''',
    '''            _cust = _FP_COLOR_DEFAULT_CUSTOM.get((cls, field))
            if _cust is not None:
                draw, dhex = _cust
            elif vb4 and cls in _VB4_BTNFACE_CLASSES and \\
                    field in _VB4_COLOR_DEFAULTS:
                # v41E VB4 btnface/btntext 預設 (propmap -59/-60)
                draw, dhex, _dname = _VB4_COLOR_DEFAULTS[field]
            else:
                draw, dhex, _dname = _FP_COLOR_DEFAULTS[field]'''))
# 5) font_default VB4 類別擴充
SHARED.append((
    '''    if out["font"] is None and ok and (
            cls in _FP_FONT_PROP or cls in (
                "Label", "CheckBox", "OptionButton", "Frame",
                "TextBox", "ComboBox", "PictureBox",
                "VBX:SSCommand",
                "VBX:SSCheck", "VBX:SSOption", "VBX:SSFrame",
                "VBX:Label3D")):''',
    '''    if out["font"] is None and ok and (
            cls in _FP_FONT_PROP or cls in (
                "Label", "CheckBox", "OptionButton", "Frame",
                "TextBox", "ComboBox", "PictureBox",
                "VBX:SSCommand",
                "VBX:SSCheck", "VBX:SSOption", "VBX:SSFrame",
                "VBX:Label3D")
            # v41E VB4 有 Font 物件槽類別 (propmap -48)
            or (vb4 and cls in ("Form", "Data"))):'''))
# 6) Appearance 欄位 + 移除 tier_cap 降級 (函式尾)
SHARED.append((
    '''    if tier_cap:
        # v40E VB4：pid 語意為 VB3 propmap 同序推定，整體
        # 降級；font_override 字型物件形證實保留
        for _k in list(conf):
            if font_override and _k == "font":
                continue
            if conf[_k] == "證實":
                conf[_k] = tier_cap
            elif conf[_k] == "預設證實":
                conf[_k] = "預設" + tier_cap
    return out''',
    '''    # v41E: VB4 Appearance (0 Flat/1 3D, 預設 1 描述子證實;
    # stored 全為 0 稀疏序列化)。VB1-3 無此屬性。
    _apid = _VB4_APPEARANCE_PID.get(cls) if vb4 else None
    if _apid is None:
        out["appearance_style"] = None
        out["appearance_style_default"] = None
        out["appearance_style_source"] = "none"
        conf["appearance_style"] = "不適用" if not vb4 else "未解"
    elif _apid in props:
        out["appearance_style"] = props[_apid]
        out["appearance_style_default"] = None
        out["appearance_style_source"] = "stored"
        conf["appearance_style"] = base
    elif ok:
        out["appearance_style"] = None
        out["appearance_style_default"] = 1
        out["appearance_style_source"] = "default"
        conf["appearance_style"] = "預設證實"
    else:
        out["appearance_style"] = None
        out["appearance_style_default"] = None
        out["appearance_style_source"] = "none"
        conf["appearance_style"] = "未解"
    return out'''))

for path in ('vb1_decoder.py', 'vb1_gui.py'):
    src = open(path, encoding='utf-8').read()
    for old, new in SHARED:
        src = sub(src, old, new)
    open(path, 'w', encoding='utf-8').write(src)
    print(path, 'shared ok')

# --- decoder only: VB4 呼叫端 ---
src = open('vb1_decoder.py', encoding='utf-8').read()
src = sub(src,
    '''        # v40E: VB4 appearance 衍生（顏色/邊框/Visible/字型
        # 等欄位供預覽繪製；pid 語意 VB3 propmap 同序推定
        # 整體降級，Font 物件形證實，見 _fp_appearance_
        # from_props tier_cap）''',
    '''        # v40E: VB4 appearance 衍生（顏色/邊框/Visible/字型
        # 等欄位供預覽繪製）。v41E: pid 語意 VB40016
        # propmap 證實, vb4=True 不降級 (顏色預設 btnface
        # 套/Appearance 欄位見 _fp_appearance_from_props）''')
src = sub(src,
    'font_override=_parsed["font"], tier_cap="推定")',
    'font_override=_parsed["font"], vb4=True)')
src = sub(src,
    '''    _form_app = _fp_appearance_from_props(
        _head_parsed["props"], "Form", _head_parsed["parse_ok"],
        _head_parsed["error"], font_override=_head_parsed["font"],
        tier_cap="推定")''',
    '''    _form_app = _fp_appearance_from_props(
        _head_parsed["props"], "Form", _head_parsed["parse_ok"],
        _head_parsed["error"], font_override=_head_parsed["font"],
        vb4=True)''')
# Font pids Combo/Data
src = sub(src,
    '''_VB4_FONT_PIDS = {"Form": {64}, "Label": {37}, "Frame": {27},
                  "CommandButton": {29}, "CheckBox": {32},
                  "OptionButton": {29}, "TextBox": {46},
                  "ListBox": {39},
                  "PictureBox": {57}, "DriveListBox": {30},
                  "DirListBox": {31}, "FileListBox": {41}}''',
    '''# v41E: 全表由 VB40016 propmap 共通碼 -48 (Font) 位置證實,
# 補 ComboBox38/Data33 (v40 無已存例未列)。
_VB4_FONT_PIDS = {"Form": {64}, "Label": {37}, "Frame": {27},
                  "CommandButton": {29}, "CheckBox": {32},
                  "OptionButton": {29}, "TextBox": {46},
                  "ListBox": {39}, "ComboBox": {38},
                  "Data": {33},
                  "PictureBox": {57}, "DriveListBox": {30},
                  "DirListBox": {31}, "FileListBox": {41}}''')
# Menu 狀態分級升級
src = sub(src,
    '''                    # v40E: 選單狀態欄（pid2 Visible/4 Checked/
                    # 5 Enabled/8 Shortcut/11 WindowList/
                    # 12 HelpContextID，VB3 Menu 表同序推定）
                    "visible": bool(_mp[2]) if 2 in _mp else True,
                    "visible_confidence": (
                        "推定" if 2 in _mp else "預設推定"),
                    "enabled": bool(_mp[5]) if 5 in _mp else True,
                    "enabled_confidence": (
                        "推定" if 5 in _mp else "預設推定"),
                    "checked": bool(_mp.get(4)),
                    "checked_confidence": (
                        "推定" if 4 in _mp else "預設推定"),
                    "shortcut_code": _mp.get(8),
                    "shortcut": _fp_shortcut_name(_mp.get(8)),
                    "shortcut_confidence": (
                        "推定" if 8 in _mp else "預設推定"),
                    "caption_absent": cap is None,
                    "window_list": (bool(_mp[11])
                                    if 11 in _mp else None),
                    "help_context_id": _mp.get(12),''',
    '''                    # v40E: 選單狀態欄。v41E: VB40016 Menu
                    # propmap 證實 pid2 Visible(預設-1)/
                    # 4 Checked(0)/5 Enabled(-1)/8 Shortcut(0)/
                    # 11 WindowList(0)/12 HelpContextID(0)/
                    # 13 NegotiatePosition(0), 分級證實/
                    # 預設證實 (串流走完時; 未走完維持推定)
                    "visible": bool(_mp[2]) if 2 in _mp else True,
                    "visible_confidence": (
                        "證實" if 2 in _mp and _parsed["parse_ok"]
                        else "預設證實" if _parsed["parse_ok"]
                        else "推定"),
                    "enabled": bool(_mp[5]) if 5 in _mp else True,
                    "enabled_confidence": (
                        "證實" if 5 in _mp and _parsed["parse_ok"]
                        else "預設證實" if _parsed["parse_ok"]
                        else "推定"),
                    "checked": bool(_mp.get(4)),
                    "checked_confidence": (
                        "證實" if 4 in _mp and _parsed["parse_ok"]
                        else "預設證實" if _parsed["parse_ok"]
                        else "推定"),
                    "shortcut_code": _mp.get(8),
                    "shortcut": _fp_shortcut_name(_mp.get(8)),
                    "shortcut_confidence": (
                        "證實" if 8 in _mp and _parsed["parse_ok"]
                        else "預設證實" if _parsed["parse_ok"]
                        else "推定"),
                    "caption_absent": cap is None,
                    "window_list": (bool(_mp[11])
                                    if 11 in _mp else False),
                    "help_context_id": _mp.get(12, 0),
                    "negotiate_position": _mp.get(13, 0),''')
open('vb1_decoder.py', 'w', encoding='utf-8').write(src)
print('decoder vb4 ok')
