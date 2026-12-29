#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v25 C 路 patch 套用（錨點式，斷言唯一）。
用法: apply_patch_v25c.py <目標目錄>  # 目錄內需有 vb1_decoder.py/vb1_gui.py
共用段兩檔同步；GUI 繪製段只改 vb1_gui.py。
證據: work_v25/c_form/probe_defaults_v25.log（runtime 描述子）、
probe_vbx_model_v25.log（VBX MODEL common 代碼/PROPINFO 預設）、
candidate_census_v25.log（語料 stored/absent 分布）。"""
import os, sys

TARGET = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "pkg_after")

def sub(text, old, new, label):
    n = text.count(old)
    assert n == 1, f"{label}: anchor count={n}"
    return text.replace(old, new)

def sub_block(text, start, end, new, label):
    i = text.find(start); j = text.find(end, i)
    assert i >= 0 and j > i, f"{label}: block not found"
    assert text.count(start) == 1, f"{label}: start not unique"
    return text[:i] + new + text[j:]

SHARED = []

# 1. 型別表補槽（MODEL 序號；color=i32 寬，i32->color 不改解析寬度）
SHARED.append((
    '_fp_pt(["VBX:SSPanel"], [22], "color")\n',
    '_fp_pt(["VBX:SSPanel"], [22], "color")\n'
    '# 第二十五輪 C：VBX MODEL common 顏色槽型別（probe_vbx_model_v25：\n'
    '# Label3D Back-4/Fore-5、Grid Back-4、Mh3dLabel Fore-5、\n'
    '# Spin/CGroupBox/HMeter/MDIChild Back-4；VideoSoftElastic/\n'
    '# IndexTab 為 custom PROPINFO 顏色槽，預設見 _FP_COLOR_DEFAULT_CUSTOM）\n'
    '_fp_pt(["VBX:Label3D"], [3, 23], "color")\n'
    '_fp_pt(["VBX:Grid", "VBX:Spin", "VBX:HMeter", "VBX:MDIChild"],\n'
    '       [2], "color")\n'
    '_fp_pt(["VBX:CGroupBox"], [4], "color")\n'
    '_fp_pt(["VBX:VideoSoftElastic"], [1, 2], "color")\n'
    '_fp_pt(["VBX:VideoSoftIndexTab"], [25, 26], "color")\n'
    '_fp_pt(["VBX:Mh3dLabel"], [13], "color")\n'
    '_fp_pt(["VBX:vsPrinter"], [3], "color")\n'
    '# 第二十五輪 C：VBX BorderStyle 槽型別（common -29：Grid41/\n'
    '# GRAPH14/ImageMan18/vsPrinter2；custom PROPINFO：MDIChild14/\n'
    '# MhInput1；MMControl1 既有 u16、Mh3dLabel28 既有 u8）\n'
    '_fp_pt(["VBX:Grid"], [41], "u8")\n'
    '_fp_pt(["VBX:GRAPH", "VBX:MDIChild"], [14], "u8")\n'
    '_fp_pt(["VBX:ImageMan"], [18], "u8")\n'
    '_fp_pt(["VBX:vsPrinter"], [2], "u8")\n'
    '_fp_pt(["VBX:MhInput"], [1], "u8")\n',
    "type-table"))

# 2. 顏色對映表（整塊換；decoder/GUI 原塊僅 PicBtn 一行差異，一併同步）
COLOR_MAP = '''_FP_COLOR_MAP = {
    "back_color": ({"Label": 3, "Frame": 3, "CheckBox": 3,
                    "OptionButton": 3, "Form": 3, "TextBox": 2,
                    "ListBox": 2, "ComboBox": 2, "DriveListBox": 2,
                    "DirListBox": 2, "FileListBox": 2,
                    "PictureBox": 1, "CommandButton": 3, "Shape": 2,
                    "VBX:SSPanel": 3, "VBX:SSRibbon": 3,
                    "VBX:PicBtn": 3,
                    # 第二十五輪 C：VBX MODEL common -4 BackColor
                    # （probe_vbx_model_v25）+ Elastic/IndexTab custom
                    "VBX:Label3D": 3, "VBX:MhCardDeck": 18,
                    "VBX:Grid": 2, "VBX:MhThreed": 18,
                    "VBX:CGroupBox": 4, "VBX:Spin": 2,
                    "VBX:VideoSoftElastic": 1, "VBX:HMeter": 2,
                    "VBX:MDIChild": 2, "VBX:Mh3dLabel": 2,
                    "VBX:vsPrinter": 3,
                    "VBX:VideoSoftIndexTab": 25}, "證實"),
    "fore_color": ({"Label": 4, "Frame": 4, "CheckBox": 4,
                    "OptionButton": 4, "Form": 4, "TextBox": 3,
                    "ListBox": 3, "ComboBox": 3, "DriveListBox": 3,
                    "DirListBox": 3, "FileListBox": 3,
                    "PictureBox": 4, "VBX:SSCommand": 3,
                    "VBX:SSFrame": 3, "VBX:SSCheck": 3,
                    "VBX:SSOption": 3, "VBX:SSPanel": 22,
                    # 第二十五輪 C：VBX MODEL common -5 ForeColor
                    "VBX:Label3D": 23, "VBX:Grid": 3,
                    "VBX:MhThreed": 19, "VBX:Mh3dLabel": 13,
                    "VBX:VideoSoftElastic": 2,
                    "VBX:VideoSoftIndexTab": 26}, "證實"),
    "border_color": ({"Shape": 3, "Line": 2}, "證實"),
    "fill_color": ({"Shape": 15, "PictureBox": 31, "Form": 30},
                   "證實"),
}
'''
APPLICABLE = '''_FP_COLOR_APPLICABLE = {
    "Form": ("back_color", "fore_color", "fill_color"),
    "PictureBox": ("back_color", "fore_color", "fill_color"),
    "Label": ("back_color", "fore_color"),
    "Frame": ("back_color", "fore_color"),
    "CheckBox": ("back_color", "fore_color"),
    "OptionButton": ("back_color", "fore_color"),
    "TextBox": ("back_color", "fore_color"),
    "ListBox": ("back_color", "fore_color"),
    "ComboBox": ("back_color", "fore_color"),
    "DriveListBox": ("back_color", "fore_color"),
    "DirListBox": ("back_color", "fore_color"),
    "FileListBox": ("back_color", "fore_color"),
    "CommandButton": ("back_color",),
    "Shape": ("back_color", "border_color", "fill_color"),
    "Line": ("border_color",),
    # 第二十五輪 C：VBX common 顏色預設（MODEL common -4/-5 =
    # runtime 描述子預設 Back 0x80000005/Fore 0x80000008）。
    # 面板/按鈕類底色實際塗色可能被按鈕面覆寫（同 CommandButton
    # 保留，v15 color 報告），只列 ForeColor 預設證實；
    # 清單/格線/牌組/預覽面底色預設實際套繪，列 BackColor。
    "VBX:SSPanel": ("fore_color",),
    "VBX:SSCommand": ("fore_color",),
    "VBX:SSFrame": ("fore_color",),
    "VBX:SSCheck": ("fore_color",),
    "VBX:SSOption": ("fore_color",),
    "VBX:Label3D": ("fore_color",),
    "VBX:MhThreed": ("fore_color",),
    "VBX:Mh3dLabel": ("fore_color",),
    "VBX:Grid": ("back_color", "fore_color"),
    "VBX:MhCardDeck": ("back_color",),
    "VBX:vsPrinter": ("back_color",),
    # custom PROPINFO 預設（GS.VBX：Elastic Back 0xc0c0c0/Fore 0、
    # IndexTab Back 0xc0c0c0/Fore 0，probe_vbx_model_v25）
    "VBX:VideoSoftElastic": ("back_color", "fore_color"),
    "VBX:VideoSoftIndexTab": ("back_color", "fore_color"),
}
# 第二十五輪 C：custom PROPINFO 顏色預設覆寫（非 common 描述子值）
_FP_COLOR_DEFAULT_CUSTOM = {
    ("VBX:VideoSoftElastic", "back_color"): (0xC0C0C0, "#c0c0c0"),
    ("VBX:VideoSoftElastic", "fore_color"): (0, "#000000"),
    ("VBX:VideoSoftIndexTab", "back_color"): (0xC0C0C0, "#c0c0c0"),
    ("VBX:VideoSoftIndexTab", "fore_color"): (0, "#000000"),
}
'''

# 3. 邊框對映 + 預設 + bevel 表
BORDER_MAP = '''_FP_BORDER_MAP = {  # prop id -> (有值時語意, 分級)
    "Form": (34, "證實"), "Label": (19, "證實"),
    "TextBox": (19, "證實"),
    "PictureBox": (36, "證實"), "Image": (15, "證實"),
    # 第二十四輪 C：Shape13/Line11（runtime propmap 序號，
    # 型別 u8 既有；語料儲存 Shape=0 透明、Line=3 點線，
    # 舊版未指派欄位、GUI 一律實線繪製）
    "Shape": (13, "證實"), "Line": (11, "證實"),
    # 第二十五輪 C：VBX BorderStyle（MODEL common -29：
    # Grid41/GRAPH14/MMControl1/ImageMan18/vsPrinter2；
    # custom PROPINFO：MDIChild14/Mh3dLabel28/MhInput1，
    # probe_vbx_model_v25）
    "VBX:Grid": (41, "證實"), "VBX:GRAPH": (14, "證實"),
    "VBX:MMControl": (1, "證實"), "VBX:ImageMan": (18, "證實"),
    "VBX:vsPrinter": (2, "證實"), "VBX:MDIChild": (14, "證實"),
    "VBX:Mh3dLabel": (28, "證實"), "VBX:MhInput": (1, "證實"),
}
'''
BORDER_DEFAULT = '''_FP_BORDER_DEFAULT = {"Form": 2, "Label": 0, "TextBox": 1,
                      "PictureBox": 1, "Image": 0,
                      "Shape": 1, "Line": 1,
                      # 第二十五輪 C：common -29 預設 1（同
                      # PictureBox 共通代碼，v15 定案）；custom
                      # PROPINFO 預設 MDIChild2/Mh3dLabel0/MhInput0
                      "VBX:Grid": 1, "VBX:GRAPH": 1,
                      "VBX:MMControl": 1, "VBX:ImageMan": 1,
                      "VBX:vsPrinter": 1, "VBX:MDIChild": 2,
                      "VBX:Mh3dLabel": 0, "VBX:MhInput": 0}
# 第二十五輪 C：VBX 斜邊/邊框狀態槽（MODEL PROPINFO 預設欄 +8，
# probe_propinfo_v25/probe_vbx_model_v25；stored 值語料分布見
# candidate_census_v25.log。SSPanel BevelOuter stored 0/1/2=
# 115/239/25、缺存預設 2，舊 GUI 一律凸起斜邊為視覺缺陷）。
# 欄位 -> (prop id, PROPINFO 預設)
_FP_BEVEL_MAP = {
    "VBX:SSPanel": {"bevel_outer": (25, 2), "bevel_inner": (26, 0),
                    "bevel_width": (23, 1),
                    "bevel_border_width": (24, 3),
                    "outline": (28, 0)},
    "VBX:SSCommand": {"bevel_width": (24, 2), "outline": (26, 1)},
    "VBX:SSRibbon": {"bevel_width": (24, 2), "outline": (25, 1)},
    "VBX:SSFrame": {"shadow_style": (26, 0)},
    "VBX:Label3D": {"border_state": (25, 0),
                    "border_thickness": (26, 1)},
    "VBX:VideoSoftElastic": {"bevel_inner": (29, 3),
                             "bevel_outer": (30, 2),
                             "bevel_border_width": (26, 6)},
}
'''

ALIGN_MAP = '''_FP_ALIGN_MAP = {"Label": (20, "證實", 0),
                 "TextBox": (36, "證實", 0),
                 "CheckBox": (25, "證實", 0),
                 "OptionButton": (25, "證實", 0),
                 "VBX:SSCheck": (23, "證實", 0),
                 "VBX:SSOption": (23, "證實", 0),
                 "VBX:SSFrame": (22, "證實", 0),
                 "VBX:SSPanel": (36, "證實", 7),
                 "VBX:ctCHECK": (29, "證實", 0),
                 "VBX:BL3DPush": (27, "證實", 0),
                 "VBX:Label3D": (24, "證實", 0),
                 "VBX:MhThreed": (32, "證實", 0)}
# 第二十五輪 C：Alignment 預設（runtime 描述子 default=0，
# Label/TextBox/Check/Option 四變體一致，probe_defaults_v25；
# SSPanel PROPINFO 預設 7=中中，其餘 VBX PROPINFO 預設 0）。
# TextBox Alignment36 由推定升證實（描述子+序號+stored 值 1/2）。
'''

for fname in ("vb1_decoder.py", "vb1_gui.py"):
    path = os.path.join(TARGET, fname)
    text = open(path, encoding="utf-8").read()
    for old, new, label in SHARED:
        text = sub(text, old, new, f"{fname}:{label}")
    text = sub_block(text, "_FP_COLOR_MAP = {", "# 顏色屬性適用類別",
                     COLOR_MAP, f"{fname}:color-map")
    text = sub_block(text, "_FP_COLOR_APPLICABLE = {",
                     "# 設計預設（runtime 屬性描述子",
                     APPLICABLE, f"{fname}:color-applicable")
    text = sub_block(text, "_FP_BORDER_MAP = {",
                     "# 第二十四輪 C：BorderStyle 描述子預設",
                     BORDER_MAP, f"{fname}:border-map")
    text = sub_block(text, "_FP_BORDER_DEFAULT = {",
                     "# 第十五輪 C：Enabled/Visible 槽",
                     BORDER_DEFAULT, f"{fname}:border-default")
    text = sub_block(text, "_FP_ALIGN_MAP = {", "\n\n\ndef _fp_appearance",
                     ALIGN_MAP.rstrip("\n"), f"{fname}:align-map")
    # 顏色預設 custom 覆寫
    text = sub(text,
        "            draw, dhex, _dname = _FP_COLOR_DEFAULTS[field]\n",
        "            _cust = _FP_COLOR_DEFAULT_CUSTOM.get((cls, field))\n"
        "            if _cust is not None:\n"
        "                draw, dhex = _cust\n"
        "            else:\n"
        "                draw, dhex, _dname = _FP_COLOR_DEFAULTS[field]\n",
        f"{fname}:color-custom-default")
    # MhCardDeck 特殊推定覆寫移除（已入顏色對映表，stored 證實）
    text = sub(text,
        '''    if cls == "VBX:MhCardDeck" and 18 in props:
        out["back_color"] = _fp_color_hex(props[18])
        out["back_color_raw"] = props[18]
        conf["back_color"] = "推定"
        out["back_color_source"] = "stored"
        out["color_classification"] = "stored"
''',
        "    # 第二十五輪 C：MhCardDeck BackColor18 已入 _FP_COLOR_MAP\n"
        "    # （MODEL common -4），舊推定覆寫移除，stored 計證實。\n",
        f"{fname}:mhcarddeck-override")
    # bevel 欄位解析（邊框區塊後、WordWrap 區塊前）
    text = sub(text,
        "    # 第二十四輪 C：Label WordWrap=30/AutoSize=25、TextBox\n",
        '''    # 第二十五輪 C：VBX 斜邊/邊框狀態（PROPINFO 預設證實；
        # stored+文法走完=證實、缺存+走完=預設證實、其餘推定/未解）
    for _fld, (_pid, _dflt) in _FP_BEVEL_MAP.get(cls, {}).items():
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
    # 第二十四輪 C：Label WordWrap=30/AutoSize=25、TextBox
''',
        f"{fname}:bevel-parse")
    # WordWrap/AutoSize/MultiLine 缺存預設證實（描述子 default=0）
    text = sub(text,
        '''        elif ok:
            out[_fld] = False
            conf[_fld] = "推定"
''',
        '''        elif ok:
            # 第二十五輪 C：描述子 default=0（probe_defaults_v25：
            # WordWrap/AutoSize/MultiLine 三變體皆 0），預設證實
            out[_fld] = False
            conf[_fld] = "預設證實"
''',
        f"{fname}:wordwrap-default")
    # Alignment 解析（stored/預設證實）
    text = sub(text,
        '''    if cls in _FP_ALIGN_MAP:
        pid, tier = _FP_ALIGN_MAP[cls]
        out["alignment"] = props.get(pid)
        conf["alignment"] = tier if pid in props else "未解"
    else:
        out["alignment"] = None
        conf["alignment"] = "未解"
''',
        '''    if cls in _FP_ALIGN_MAP:
        pid, tier, _adflt = _FP_ALIGN_MAP[cls]
        out["alignment"] = props.get(pid)
        if pid in props:
            out["alignment_default"] = None
            out["alignment_source"] = "stored"
            conf["alignment"] = tier if ok else "推定"
        elif ok:
            out["alignment_default"] = _adflt
            out["alignment_source"] = "default"
            conf["alignment"] = "預設證實"
        else:
            out["alignment_default"] = None
            out["alignment_source"] = "none"
            conf["alignment"] = "未解"
    else:
        out["alignment"] = None
        out["alignment_default"] = None
        out["alignment_source"] = "none"
        conf["alignment"] = "未解"
''',
        f"{fname}:alignment-parse")
    # Enabled/Visible 缺存預設證實（描述子 default=-1，與邊框/顏色同級）
    text = sub(text,
        '''            elif ok:
                out[_field] = True
                conf[_field] = "推定"
                out[_field + "_source"] = (
                    "未存（預設 True，runtime 描述子 default=-1）")
''',
        '''            elif ok:
                # 第二十五輪 C：描述子 default=-1 證實（同邊框/
                # 顏色預設分級，probe_defaults_v25），預設證實
                out[_field] = True
                conf[_field] = "預設證實"
                out[_field + "_source"] = (
                    "未存（預設 True，runtime 描述子 default=-1）")
''',
        f"{fname}:ev-default")
    # BackStyle 解析（Label 預設 1 不透明、Shape 預設 0 透明）
    text = sub(text,
        '''    out["back_style"] = props.get(31) if cls == "Label" else \\
        (props.get(16) if cls == "Shape" else None)
    conf["back_style"] = ("證實" if ok else "推定") \\
        if out["back_style"] is not None else "未解"
''',
        '''    # 第二十五輪 C：BackStyle 描述子預設 Label=1（不透明）/
    # Shape=0（透明），probe_defaults_v25；stored 全為非預設
    # （Label 只存 0、Shape 只存 1，稀疏序列化吻合）
    _bspid = 31 if cls == "Label" else (16 if cls == "Shape" else None)
    out["back_style"] = props.get(_bspid) if _bspid else None
    if _bspid is None:
        out["back_style_default"] = None
        out["back_style_source"] = "none"
        conf["back_style"] = "未解"
    elif _bspid in props:
        out["back_style_default"] = None
        out["back_style_source"] = "stored"
        conf["back_style"] = base
    elif ok:
        out["back_style_default"] = 1 if cls == "Label" else 0
        out["back_style_source"] = "default"
        conf["back_style"] = "預設證實"
    else:
        out["back_style_default"] = None
        out["back_style_source"] = "none"
        conf["back_style"] = "未解"
''',
        f"{fname}:backstyle-parse")
    # Menu 預設證實（描述子 Visible/Enabled=-1、Checked/Shortcut=0）
    text = sub(text,
        '''            "enabled_source": ("無 prop05（預設 True，推定）"
                               if prop05 is None else
                               f"prop05={prop05}"
                               "（Enabled stored 值，證實）"),
''',
        '''            "enabled_source": ("無 prop05（預設 True，描述子 "
                               "default=-1 預設證實）"
                               if prop05 is None else
                               f"prop05={prop05}"
                               "（Enabled stored 值，證實）"),
            "enabled_confidence": ("預設證實" if prop05 is None
                                   else "證實"),
            "visible_confidence": ("預設證實" if prop02 is None
                                   else "證實"),
            "checked_confidence": "證實" if checked else "預設證實",
            "shortcut_confidence": ("證實" if shortcut is not None
                                    else "預設證實"),
''',
        f"{fname}:menu-default")
    text = sub(text,
        '''            "visible_source": ("無 prop02（預設 True，推定）"
''',
        '''            "visible_source": ("無 prop02（預設 True，描述子 "
                               "default=-1 預設證實）"
''',
        f"{fname}:menu-visible-source")
    open(path, "w", encoding="utf-8").write(text)
    print(fname, "shared ok")

# ---- GUI 繪製段 ----
path = os.path.join(TARGET, "vb1_gui.py")
text = open(path, encoding="utf-8").read()

# CheckBox/OptionButton Alignment=1 右置方框
text = sub(text,
    '''            box = max(8, min(13, round(13 * scale * 15),
                              max(y1 - y0 - 2, 8)))
            _by = y0 + max(0, (y1 - y0 - box) / 2)
            if cls == "CheckBox":
                canvas.create_rectangle(x0, _by, x0 + box, _by + box,
                                        fill="white", outline="black",
                                        tags=tag)
            else:
                canvas.create_oval(x0, _by, x0 + box, _by + box,
                                   fill="white", outline="black", tags=tag)
            if app.get("value"):
                if cls == "CheckBox":
                    # Win3.1 勾選是對角 X，不是 ✓
                    canvas.create_line(x0 + 2, _by + 2, x0 + box - 2,
                                       _by + box - 2, fill=fore,
                                       width=2, tags=tag)
                    canvas.create_line(x0 + box - 2, _by + 2, x0 + 2,
                                       _by + box - 2, fill=fore,
                                       width=2, tags=tag)
                else:
                    canvas.create_oval(x0 + box * 0.3, _by + box * 0.3,
                                       x0 + box * 0.7, _by + box * 0.7,
                                       fill=fore, outline="", tags=tag)
            canvas.create_text(
                x0 + box + 4, (y0 + y1) / 2, anchor="w",
                text=self._clip_single(label, font,
                                       x1 - x0 - box - 6),
                font=font, fill=fore, tags=tag)
''',
    '''            box = max(8, min(13, round(13 * scale * 15),
                              max(y1 - y0 - 2, 8)))
            _by = y0 + max(0, (y1 - y0 - box) / 2)
            # 第二十五輪 C：Alignment=1 方框右置（runtime 描述子
            # 序號 Check25/Option25，舊版一律左置）
            _al = app.get("alignment")
            if _al is None:
                _al = app.get("alignment_default") or 0
            _bx = x1 - box if _al == 1 else x0
            if cls == "CheckBox":
                canvas.create_rectangle(_bx, _by, _bx + box, _by + box,
                                        fill="white", outline="black",
                                        tags=tag)
            else:
                canvas.create_oval(_bx, _by, _bx + box, _by + box,
                                   fill="white", outline="black", tags=tag)
            if app.get("value"):
                if cls == "CheckBox":
                    # Win3.1 勾選是對角 X，不是 ✓
                    canvas.create_line(_bx + 2, _by + 2, _bx + box - 2,
                                       _by + box - 2, fill=fore,
                                       width=2, tags=tag)
                    canvas.create_line(_bx + box - 2, _by + 2, _bx + 2,
                                       _by + box - 2, fill=fore,
                                       width=2, tags=tag)
                else:
                    canvas.create_oval(_bx + box * 0.3, _by + box * 0.3,
                                       _bx + box * 0.7, _by + box * 0.7,
                                       fill=fore, outline="", tags=tag)
            canvas.create_text(
                (x0 if _al == 1 else x0 + box + 4), (y0 + y1) / 2,
                anchor="w",
                text=self._clip_single(label, font,
                                       x1 - x0 - box - 6),
                font=font, fill=fore, tags=tag)
''',
    "gui:check-align")

# Image 透明底（無 BackColor 屬性，runtime 類別表證實）
text = sub(text,
    '''            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "#e8e8e8",
                # 第二十四輪 C：Image BorderStyle 預設 0（無框），
                # 舊版缺存時誤畫黑框；PictureBox 預設 1 有框。
                outline="" if _bs == 0 else "black",
                tags=tag)
''',
    '''            canvas.create_rectangle(
                x0, y0, x1, y1,
                # 第二十五輪 C：Image 無 BackColor 屬性（runtime
                # 類別表），底透明透出父背景，舊版誤填 #e8e8e8
                fill=back or ("" if cls == "Image" else "#e8e8e8"),
                # 第二十四輪 C：Image BorderStyle 預設 0（無框），
                # 舊版缺存時誤畫黑框；PictureBox 預設 1 有框。
                outline="" if _bs == 0 else "black",
                tags=tag)
''',
    "gui:image-transparent")

# SSRibbon Outline=0 不畫斜邊
text = sub(text,
    '''                if cls == "VBX:SSRibbon":
                    # 第二十二輪 B：Ribbon 為切換按鈕（THREED MODEL
                    # Value prop14/PictureUp prop17），圖片外補斜邊；
                    # Value 非 0 為按下態（內凹，推定）
                    _pressed = bool((app.get("props") or {}).get("14"))
''',
    '''                _ribbon_outline = app.get("outline")
                if _ribbon_outline is None:
                    _ribbon_outline = app.get("outline_default")
                if cls == "VBX:SSRibbon" and _ribbon_outline != 0:
                    # 第二十二輪 B：Ribbon 為切換按鈕（THREED MODEL
                    # Value prop14/PictureUp prop17），圖片外補斜邊；
                    # Value 非 0 為按下態（內凹，推定）。
                    # 第二十五輪 C：Outline=0（語料 stored 55 例）
                    # 不畫斜邊，舊版一律畫。
                    _pressed = bool((app.get("props") or {}).get("14"))
''',
    "gui:ribbon-outline")

# SSPanel/MhThreed 斜邊依 BevelOuter/Inner 有效值
text = sub(text,
    '''            fill = back or (ctl.get("vbx") or {}).get("color03") \\
                or "#c0c0c0"
            canvas.create_rectangle(x0, y0, x1, y1, fill=fill,
                                    outline="#808080", tags=tag)
            canvas.create_line(x0, y0, x1, y0, fill="white", tags=tag)
            canvas.create_line(x0, y0, x0, y1, fill="white", tags=tag)
            canvas.create_line(x0, y1, x1, y1, fill="#404040", tags=tag)
            canvas.create_line(x1, y0, x1, y1, fill="#404040", tags=tag)
            canvas.create_line(x0 + 2, y0 + 2, x1 - 2, y0 + 2,
                               fill="#e8e8e8", tags=tag)
            canvas.create_line(x0 + 2, y1 - 2, x1 - 2, y1 - 2,
                               fill="#606060", tags=tag)
''',
    '''            fill = back or (ctl.get("vbx") or {}).get("color03") \\
                or "#c0c0c0"
            canvas.create_rectangle(x0, y0, x1, y1, fill=fill,
                                    outline="#808080", tags=tag)
            # 第二十五輪 C：BevelOuter 0=無/1=內凹/2=凸起、
            # BevelInner 同（PROPINFO 預設 Outer2/Inner0）；
            # 語料 stored Outer 0/1 共 354 例舊版誤畫凸起。
            def _bev(_fld, _dflt):
                _v = app.get(_fld)
                return _dflt if _v is None else _v
            _bo = _bev("bevel_outer", app.get("bevel_outer_default"))
            _bi = _bev("bevel_inner", app.get("bevel_inner_default"))
            if cls == "VBX:MhThreed":
                _bo, _bi = 2, 0
            def _bevel_rect(_rx0, _ry0, _rx1, _ry1, _style):
                if _style == 2:      # 凸起：左上亮、右下暗
                    _hi, _lo = "white", "#404040"
                elif _style == 1:    # 內凹：左上暗、右下亮
                    _hi, _lo = "#404040", "white"
                else:
                    return
                canvas.create_line(_rx0, _ry0, _rx1, _ry0,
                                   fill=_hi, tags=tag)
                canvas.create_line(_rx0, _ry0, _rx0, _ry1,
                                   fill=_hi, tags=tag)
                canvas.create_line(_rx0, _ry1, _rx1, _ry1,
                                   fill=_lo, tags=tag)
                canvas.create_line(_rx1, _ry0, _rx1, _ry1,
                                   fill=_lo, tags=tag)
            _bevel_rect(x0, y0, x1, y1, _bo)
            if _bi:
                _bw2 = max(2, min(6, (_bev(
                    "bevel_border_width",
                    app.get("bevel_border_width_default")) or 3)))
                _bevel_rect(x0 + _bw2, y0 + _bw2, x1 - _bw2,
                            y1 - _bw2, _bi)
''',
    "gui:sspanel-bevel")

# SSFrame ShadowStyle
text = sub(text,
    '''        elif cls == "VBX:SSFrame":
            # SSFrame 近似：斜邊框 + 左上 caption（非置中面板）
            canvas.create_rectangle(x0, y0 + 6, x1, y1, fill="",
                                    outline="#808080", tags=tag)
            canvas.create_rectangle(x0 + 1, y0 + 7, x1 - 1, y1 - 1,
                                    fill="", outline="white", tags=tag)
''',
    '''        elif cls == "VBX:SSFrame":
            # SSFrame 近似：斜邊框 + 左上 caption（非置中面板）。
            # 第二十五輪 C：ShadowStyle stored 1=陰影雙框（50 例）、
            # 缺存預設 0=單框（PROPINFO），舊版一律雙框。
            _ss = app.get("shadow_style")
            if _ss is None:
                _ss = app.get("shadow_style_default") or 0
            canvas.create_rectangle(x0, y0 + 6, x1, y1, fill="",
                                    outline="#808080", tags=tag)
            if _ss:
                canvas.create_rectangle(x0 + 1, y0 + 7, x1 - 1, y1 - 1,
                                        fill="", outline="white",
                                        tags=tag)
''',
    "gui:ssframe-shadow")

# SSCommand Outline
text = sub(text,
    '''        elif cls == "VBX:SSCommand":
            canvas.create_rectangle(x0, y0, x1, y1,
                                    fill=back or "#c0c0c0",
                                    outline="black", tags=tag)
''',
    '''        elif cls == "VBX:SSCommand":
            # 第二十五輪 C：Outline 缺存預設 1（PROPINFO），
            # stored 0 時不畫外框
            _ol = app.get("outline")
            if _ol is None:
                _ol = app.get("outline_default")
            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "#c0c0c0",
                outline="" if _ol == 0 else "black", tags=tag)
''',
    "gui:sscommand-outline")

# MhCardDeck 外框底色用 BackColor 有效值
text = sub(text,
    '''            else:
                palette = ["#3050a0", "#a03030", "#308050", "#7050a0",
''',
    '''            else:
                # 第二十五輪 C：外框填 BackColor 有效值（stored
                # 綠 14 例/缺存預設白），舊版一律白
                _deck_back = app.get("back_color") or \\
                    app.get("back_color_default") or "white"
                palette = ["#3050a0", "#a03030", "#308050", "#7050a0",
''',
    "gui:carddeck-back-var")
text = sub(text,
    '''                fill = palette[back % len(palette)]
                canvas.create_rectangle(x0, y0, x1, y1, fill="white",
                                        outline="black", tags=tag)
''',
    '''                fill = palette[back % len(palette)]
                canvas.create_rectangle(x0, y0, x1, y1,
                                        fill=_deck_back,
                                        outline="black", tags=tag)
''',
    "gui:carddeck-back-fill")

# Grid 底色/邊框
text = sub(text,
    '''            canvas.create_rectangle(x0, y0, x1, y1, fill="white",
                                    outline="black", tags=tag)
            for k in range(1, cols):
''',
    '''            # 第二十五輪 C：Grid BackColor 有效值填底（缺存預設
            # 白）、BorderStyle=0 無框（common -29 預設 1）
            _gbs = app.get("border_style")
            if _gbs is None:
                _gbs = app.get("border_style_default")
            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "white",
                outline="" if _gbs == 0 else "black", tags=tag)
            for k in range(1, cols):
''',
    "gui:grid-color-border")

# GRAPH 邊框
text = sub(text,
    '''        elif cls == "VBX:GRAPH":
            canvas.create_rectangle(x0, y0, x1, y1, fill="white",
                                    outline="black", tags=tag)
''',
    '''        elif cls == "VBX:GRAPH":
            _gbs = app.get("border_style")
            if _gbs is None:
                _gbs = app.get("border_style_default")
            canvas.create_rectangle(
                x0, y0, x1, y1, fill="white",
                outline="" if _gbs == 0 else "black", tags=tag)
''',
    "gui:graph-border")

# MMControl 邊框
text = sub(text,
    '''        elif cls == "VBX:MMControl":
            # 多媒體按鈕列近似：9 顆分段斜邊按鈕 + 符號
            canvas.create_rectangle(x0, y0, x1, y1, fill="#c0c0c0",
                                    outline="black", tags=tag)
''',
    '''        elif cls == "VBX:MMControl":
            # 多媒體按鈕列近似：9 顆分段斜邊按鈕 + 符號
            _mbs = app.get("border_style")
            if _mbs is None:
                _mbs = app.get("border_style_default")
            canvas.create_rectangle(
                x0, y0, x1, y1, fill="#c0c0c0",
                outline="" if _mbs == 0 else "black", tags=tag)
''',
    "gui:mmcontrol-border")

# Label3D 邊框狀態 + 對齊
text = sub(text,
    '''        elif cls == "VBX:Label3D":
            if back:
                canvas.create_rectangle(x0, y0, x1, y1, fill=back,
                                        outline="", tags=tag)
            canvas.create_text(
                x0 + 2, y0 + 1, anchor="nw",
                text=self._wrap_clip(label, font,
                                     max(x1 - x0 - 4, 10),
                                     max(y1 - y0 - 2, 8)),
                font=font, fill=fore, tags=tag)
''',
    '''        elif cls == "VBX:Label3D":
            if back:
                canvas.create_rectangle(x0, y0, x1, y1, fill=back,
                                        outline="", tags=tag)
            # 第二十五輪 C：BorderState=1 畫邊框（stored 42 例，
            # 舊版不畫）、Alignment 0左/1右/2中（stored 全數）
            _bst = app.get("border_state")
            if _bst is None:
                _bst = app.get("border_state_default") or 0
            if _bst:
                _bth = app.get("border_thickness")
                if _bth is None:
                    _bth = app.get("border_thickness_default") or 1
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill="", outline="#808080",
                    width=max(1, min(4, _bth)), tags=tag)
            _al = app.get("alignment")
            if _al is None:
                _al = app.get("alignment_default") or 0
            _tx, _anc, _just = ((x0 + 2, "nw", "left") if _al == 0
                                else (x1 - 2, "ne", "right")
                                if _al == 1 else
                                ((x0 + x1) / 2, "n", "center"))
            canvas.create_text(
                _tx, y0 + 1, anchor=_anc,
                text=self._wrap_clip(label, font,
                                     max(x1 - x0 - 4, 10),
                                     max(y1 - y0 - 2, 8)),
                font=font, fill=fore, justify=_just, tags=tag)
''',
    "gui:label3d-border-align")

# VideoSoftElastic 斜邊
text = sub(text,
    '''            canvas.create_rectangle(x0, y0, x1, y1,
                                    fill=back or "#c0c0c0",
                                    outline="#808080", tags=tag)
            if not clean:
                canvas.create_rectangle(x0 + 2, y0 + 2, x1 - 2,
                                        y1 - 2, fill="",
                                        outline="#a0a0a0",
                                        dash=(3, 3), tags=tag)
''',
    '''            canvas.create_rectangle(x0, y0, x1, y1,
                                    fill=back or "#c0c0c0",
                                    outline="#808080", tags=tag)
            # 第二十五輪 C：BevelOuter/Inner 有效值斜邊
            # （PROPINFO 預設 Outer2/Inner3；stored 0=無斜邊）
            def _ebev(_fld):
                _v = app.get(_fld)
                return app.get(_fld + "_default") if _v is None else _v
            for _style, _inset in ((_ebev("bevel_outer"), 0),
                                   (_ebev("bevel_inner"), 3)):
                if not _style:
                    continue
                _hi, _lo = (("white", "#404040") if _style == 2
                            else ("#404040", "white"))
                canvas.create_line(x0 + _inset, y0 + _inset,
                                   x1 - _inset, y0 + _inset,
                                   fill=_hi, tags=tag)
                canvas.create_line(x0 + _inset, y0 + _inset,
                                   x0 + _inset, y1 - _inset,
                                   fill=_hi, tags=tag)
                canvas.create_line(x0 + _inset, y1 - _inset,
                                   x1 - _inset, y1 - _inset,
                                   fill=_lo, tags=tag)
                canvas.create_line(x1 - _inset, y0 + _inset,
                                   x1 - _inset, y1 - _inset,
                                   fill=_lo, tags=tag)
            if not clean:
                canvas.create_rectangle(x0 + 2, y0 + 2, x1 - 2,
                                        y1 - 2, fill="",
                                        outline="#a0a0a0",
                                        dash=(3, 3), tags=tag)
''',
    "gui:elastic-bevel")

# vsPrinter 底色/邊框
text = sub(text,
    '''            elif cls == "VBX:vsPrinter":
                canvas.create_rectangle(x0, y0, x1, y1, fill="white",
                                        outline="black", tags=tag)
''',
    '''            elif cls == "VBX:vsPrinter":
                _vbs = app.get("border_style")
                if _vbs is None:
                    _vbs = app.get("border_style_default")
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill=back or "white",
                    outline="" if _vbs == 0 else "black", tags=tag)
''',
    "gui:vsprinter-border")

# Grid 文字色用 ForeColor 有效值（缺存預設黑）
text = sub(text,
    '''            canvas.create_text(
                x0 + 3, y0 + 3, anchor="nw",
                text=self._clip_single(f"{ctl['name']} {cls}", font,
                                       x1 - x0 - 6),
                font=font, fill="#404040", tags=tag)
        elif cls == "VBX:GRAPH":
''',
    '''            canvas.create_text(
                x0 + 3, y0 + 3, anchor="nw",
                text=self._clip_single(f"{ctl['name']} {cls}", font,
                                       x1 - x0 - 6),
                font=font, fill=fore, tags=tag)
        elif cls == "VBX:GRAPH":
''',
    "gui:grid-fore")

# MhInput BorderStyle=0 無框（custom PROPINFO 預設 0）
text = sub(text,
    '''            if cls in ("VBX:MhFileList", "VBX:SSFile", "VBX:SSDir",
                       "VBX:Editor", "VBX:MhInput"):
                canvas.create_rectangle(x0, y0, x1, y1, fill="white",
                                        outline="black", tags=tag)
''',
    '''            if cls in ("VBX:MhFileList", "VBX:SSFile", "VBX:SSDir",
                       "VBX:Editor", "VBX:MhInput"):
                _ibs = app.get("border_style")
                if _ibs is None:
                    _ibs = app.get("border_style_default")
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill="white",
                    outline="" if _ibs == 0 else "black", tags=tag)
''',
    "gui:mhinput-border")

# ImageMan BorderStyle=0 無框（common -29 預設 1）
text = sub(text,
    '''            elif cls in ("VBX:csPicture", "VBX:ImageMan"):
                canvas.create_rectangle(x0, y0, x1, y1,
                                        fill=back or "#e8e8e8",
                                        outline="black", tags=tag)
''',
    '''            elif cls in ("VBX:csPicture", "VBX:ImageMan"):
                _ibs = app.get("border_style")
                if _ibs is None:
                    _ibs = app.get("border_style_default")
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill=back or "#e8e8e8",
                    outline="" if _ibs == 0 else "black", tags=tag)
''',
    "gui:imageman-border")

# HMeter 底色用 BackColor stored（缺存不套預設白，維持白近似）
text = sub(text,
    '''            elif cls in ("VBX:HMeter", "VBX:Gauge"):
                canvas.create_rectangle(x0, y0, x1, y1, fill="white",
                                        outline="black", tags=tag)
''',
    '''            elif cls in ("VBX:HMeter", "VBX:Gauge"):
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill=back or "white",
                    outline="black", tags=tag)
''',
    "gui:hmeter-back")

# 通用分支 Mh3dLabel/MDIChild BorderStyle=0 無框
text = sub(text,
    '''        else:
            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "#c0c0c0",
                outline="#808080",
                dash=() if clean else (4, 2), tags=tag)
''',
    '''        else:
            _gbs = app.get("border_style")
            if _gbs is None:
                _gbs = app.get("border_style_default")
            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "#c0c0c0",
                outline="" if _gbs == 0 else "#808080",
                dash=() if clean else (4, 2), tags=tag)
''',
    "gui:generic-border")

open(path, "w", encoding="utf-8").write(text)
print("vb1_gui.py draw ok")
