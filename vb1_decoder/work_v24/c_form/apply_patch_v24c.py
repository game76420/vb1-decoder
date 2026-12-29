#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v24 C 路 patch 套用（錨點式、斷言次數）。
用法 apply_patch_v24c.py <pkg_dir>：就地修改 pkg_dir/vb1_decoder.py
與 vb1_gui.py（共用 _fp_* 段兩檔同改，GUI 繪製段只改 GUI）。
證據見 report.md：runtime propmap/MODEL FontName 槽、runtime 描述子
BorderStyle 預設、Label WordWrap30/TextBox MultiLine23。"""
import os, sys
PKG = os.path.abspath(sys.argv[1])

SHARED = [
# 1) SSPanel prop12=DragIcon（MODEL 序號）非 font；font 在 16。
#    舊 font 型別會把 DragIcon pic 誤讀成字型（語料 731 例未儲存）。
("""_fp_pt(["Label", "TextBox", "Frame", "CheckBox", "OptionButton",
        "PictureBox", "Form", "VBX:SSCommand", "VBX:SSCheck",
        "VBX:SSOption", "VBX:SSPanel", "VBX:SSFrame"], [12], "font")""",
 """_fp_pt(["Label", "TextBox", "Frame", "CheckBox", "OptionButton",
        "PictureBox", "Form", "VBX:SSCommand", "VBX:SSCheck",
        "VBX:SSOption", "VBX:SSFrame"], [12], "font")
# 第二十四輪 C：SSPanel MODEL 序號 11 DragMode/12 DragIcon/
# 13 TabIndex/15 Caption/16 FontName，舊版把 SSPanel 列入
# prop12 font 群組為誤指派（語料 731 例 prop12 未儲存、
# prop16 font 143 例被 appearance 漏讀）。DragIcon 比照
# Image13/Mh3dButn23 計 pic 型別。
_fp_pt(["VBX:SSPanel"], [12], "pic")
# 第二十四輪 C：MODEL FontName 槽補型別（_EXP_VBX_PROP_NAMES
# 序號證實；語料未儲存者亦補，未來樣本儲存時可循序走完）
_fp_pt(["VBX:Mh3dButn", "VBX:MhCommand"], [12], "font")
_fp_pt(["VBX:CGroupBox"], [9], "font")
_fp_pt(["VBX:SSCombo", "VBX:SSDir", "VBX:SSFile"], [14], "font")
_fp_pt(["VBX:SSDrive", "VBX:VideoSoftIndexTab"], [13], "font")
_fp_pt(["VBX:SSList"], [15], "font")
# 第二十四輪 C：Label AutoSize=25（runtime propmap 序號；
# WordWrap=30 型別既有 bool）。語料 Label prop25 未儲存
# （預設 False 稀疏序列化），補型別防未來樣本解析中斷。
_fp_pt(["Label"], [25], "bool")"""),
# 2) 字型槽對映表擴充
("""_FP_FONT_PROP = {"CommandButton": 11, "ListBox": 11,
                 "VBX:VideoSoftElastic": 17,
                 "VBX:MhThreed": 11}  # 第十九輪 MODEL""",
 """# 第二十四輪 C：字型槽逐類定案（runtime propmap VB1/2/3 一致
# ＋VBX MODEL 序號；未列者預設 12）。舊表只列 4 類，其餘
# 類別 font 值已循序解析進 props 卻被 appearance 漏讀：
# SSPanel16（92 支 119 例）、ctCHECK17/ctTIPS6（126 支
# 45/46 例）、Grid10、Drive/Dir16、File23、vsInForm7。
# vsPrinter FontName=14 但串流 prop4 為內嵌 blob、prop14
# 型別未定案，不入表（維持未解，不猜）。
_FP_FONT_PROP = {"CommandButton": 11, "ListBox": 11,
                 "DriveListBox": 16, "DirListBox": 16,
                 "FileListBox": 23, "Data": 9,
                 "VBX:VideoSoftElastic": 17,
                 "VBX:MhThreed": 11, "VBX:SSPanel": 16,
                 "VBX:Grid": 10, "VBX:ctCHECK": 17,
                 "VBX:ctTIPS": 6, "VBX:vsInForm": 7,
                 "VBX:FXLabel": 10, "VBX:Mh3dLabel": 9,
                 "VBX:Mh3dButn": 12, "VBX:MhCommand": 12,
                 "VBX:CGroupBox": 9, "VBX:SSCombo": 14,
                 "VBX:SSDir": 14, "VBX:SSFile": 14,
                 "VBX:SSDrive": 13,
                 "VBX:VideoSoftIndexTab": 13,
                 "VBX:SSList": 15}"""),
# 3) 邊框槽 Shape/Line + 預設表
("""_FP_BORDER_MAP = {  # prop id -> (有值時語意, 分級)
    "Form": (34, "證實"), "Label": (19, "證實"),
    "TextBox": (19, "證實"),
    "PictureBox": (36, "證實"), "Image": (15, "證實"),
}""",
 """_FP_BORDER_MAP = {  # prop id -> (有值時語意, 分級)
    "Form": (34, "證實"), "Label": (19, "證實"),
    "TextBox": (19, "證實"),
    "PictureBox": (36, "證實"), "Image": (15, "證實"),
    # 第二十四輪 C：Shape13/Line11（runtime propmap 序號，
    # 型別 u8 既有；語料儲存 Shape=0 透明、Line=3 點線，
    # 舊版未指派欄位、GUI 一律實線繪製）
    "Shape": (13, "證實"), "Line": (11, "證實"),
}
# 第二十四輪 C：BorderStyle 描述子預設（VBRUN100/200/300
# 資料段描述子 default 欄＋類別屬性陣列引用反查，
# work_v24/c_form/probe_border_classes.py；PictureBox 為
# 共通代碼 -29、預設 1，第十五輪 C 定案）。語料儲存值
# 全為非預設（Label 只存 1、TextBox/PictureBox 只存 0、
# Image 只存 1、Shape 只存 0/6、Line 只存 3），稀疏
# 序列化吻合：文法走完且槽位缺席＝預設未儲存（預設證實，
# 同顏色分級）；文法未走完且缺席維持未解。
_FP_BORDER_DEFAULT = {"Form": 2, "Label": 0, "TextBox": 1,
                      "PictureBox": 1, "Image": 0,
                      "Shape": 1, "Line": 1}"""),
# 4) appearance 字型驗證 + 邊框預設 + word_wrap/multi_line/auto_size
("""    fpid = _FP_FONT_PROP.get(cls, 12)
    font = props.get(fpid)
    if isinstance(font, tuple) and len(font) == 3:""",
 """    fpid = _FP_FONT_PROP.get(cls, 12)
    font = props.get(fpid)
    # 第二十四輪 C：字型值合理性守衛（名稱可印、大小 0-200pt）；
    # vsPrinter prop4 內嵌 blob 被 font 型別誤讀的垃圾 tuple
    # （名稱含控制字元、size=0）不冒充字型，維持未解。
    if isinstance(font, tuple) and len(font) == 3 and not (
            font[0] and all(32 <= ord(c) < 127 for c in font[0])
            and 0 < font[1] < 200):
        font = None
    if isinstance(font, tuple) and len(font) == 3:"""),
("""    if cls in _FP_BORDER_MAP:
        pid, tier = _FP_BORDER_MAP[cls]
        out["border_style"] = props.get(pid)
        conf["border_style"] = tier if pid in props else "未解"
    else:
        out["border_style"] = None
        conf["border_style"] = "未解\"""",
 """    if cls in _FP_BORDER_MAP:
        pid, tier = _FP_BORDER_MAP[cls]
        out["border_style"] = props.get(pid)
        out["border_style_default"] = None
        if pid in props:
            conf["border_style"] = tier if ok else "推定"
            out["border_style_source"] = "stored"
        elif ok:
            # 文法走完＋槽位缺席＝預設未儲存（描述子預設證實）
            out["border_style_default"] = _FP_BORDER_DEFAULT[cls]
            conf["border_style"] = "預設證實"
            out["border_style_source"] = "default"
        else:
            conf["border_style"] = "未解"
            out["border_style_source"] = "none"
    else:
        out["border_style"] = None
        out["border_style_default"] = None
        out["border_style_source"] = "none"
        conf["border_style"] = "未解"
    # 第二十四輪 C：Label WordWrap=30/AutoSize=25、TextBox
    # MultiLine=23（runtime propmap 序號）。stored 值證實
    # （文法走完）/推定（未走完）；缺存且文法走完判預設
    # False 推定（稀疏序列化，同 Enabled/Visible 分級）；
    # 其餘 None 未解。GUI 僅以 TextBox MultiLine 決定單行
    # 裁切；Label WordWrap 只影響 AutoSize 方向，固定尺寸
    # 標籤恆換行（ZANTI Form7 長段落標籤證據），不作開關。
    for _fld, _pid in (("word_wrap", 30 if cls == "Label" else None),
                       ("auto_size", 25 if cls == "Label" else None),
                       ("multi_line",
                        23 if cls == "TextBox" else None)):
        if _pid is None:
            out[_fld] = None
            conf[_fld] = "不適用"
        elif _pid in props:
            out[_fld] = bool(props[_pid])
            conf[_fld] = base
        elif ok:
            out[_fld] = False
            conf[_fld] = "推定"
        else:
            out[_fld] = None
            conf[_fld] = "未解\""""),
]

GUI_ONLY = [
# Label 換行語意 + 邊框有效值
("""        elif cls == "Label":
            _transparent = app.get("back_style") == 0
            _bordered = app.get("border_style") == 1""",
 """        elif cls == "Label":
            _transparent = app.get("back_style") == 0
            _bs = app.get("border_style")
            if _bs is None:
                _bs = app.get("border_style_default")
            _bordered = _bs == 1"""),
("""            canvas.create_text(
                _tx, y0 + 1, anchor=_anchor,
                text=self._wrap_clip(label, font,
                                     max(x1 - x0 - 4, 10),
                                     max(y1 - y0 - 2, 8)),
                font=font, justify=_just,
                fill=fore if caption else "#606060", tags=tag)""",
 """            # 第二十四輪 C 查證：Label WordWrap（prop30）只決定
            # AutoSize 擴展方向，固定尺寸標籤文字恆換行
            # （ZANTI Form7 高標籤長段落、WordWrap 未儲存）；
            # 維持換行裁切，不可單行裁切。word_wrap 欄位僅
            # 解析揭露，不作繪製開關。
            _ltxt = self._wrap_clip(label, font,
                                    max(x1 - x0 - 4, 10),
                                    max(y1 - y0 - 2, 8))
            canvas.create_text(
                _tx, y0 + 1, anchor=_anchor, text=_ltxt,
                font=font, justify=_just,
                fill=fore if caption else "#606060", tags=tag)"""),
# TextBox 群邊框有效值 + MultiLine
("""            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "white",
                outline="" if app.get("border_style") == 0 else "black",
                tags=tag)
            _align = app.get("alignment") or 0
            _tx, _anchor, _just = ((x0 + 3, "nw", "left") if _align == 0
                                   else (x1 - 3, "ne", "right")
                                   if _align == 1 else
                                   ((x0 + x1) / 2, "n", "center"))
            _txt = caption if clean else label
            canvas.create_text(
                _tx, y0 + 2, anchor=_anchor,
                text=self._wrap_clip(_txt, font,
                                     max(x1 - x0 - 6, 10),
                                     max(y1 - y0 - 4, 8)),""",
 """            _bs = app.get("border_style")
            if _bs is None:
                _bs = app.get("border_style_default")
            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "white",
                outline="" if _bs == 0 else "black",
                tags=tag)
            _align = app.get("alignment") or 0
            _tx, _anchor, _just = ((x0 + 3, "nw", "left") if _align == 0
                                   else (x1 - 3, "ne", "right")
                                   if _align == 1 else
                                   ((x0 + x1) / 2, "n", "center"))
            _txt = caption if clean else label
            # 第二十四輪 C：TextBox MultiLine=False 單行裁切
            _ttxt = self._wrap_clip(_txt, font,
                                    max(x1 - x0 - 6, 10),
                                    max(y1 - y0 - 4, 8)) \\
                if cls != "TextBox" or app.get("multi_line") else \\
                self._clip_single(_txt, font, x1 - x0 - 6)
            canvas.create_text(
                _tx, y0 + 2, anchor=_anchor, text=_ttxt,"""),
# PictureBox/Image 邊框有效值（Image 預設 0 無框，舊版誤畫）
("""            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "#e8e8e8",
                outline="" if app.get("border_style") == 0 else "black",
                tags=tag)""",
 """            _bs = app.get("border_style")
            if _bs is None:
                _bs = app.get("border_style_default")
            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "#e8e8e8",
                # 第二十四輪 C：Image BorderStyle 預設 0（無框），
                # 舊版缺存時誤畫黑框；PictureBox 預設 1 有框。
                outline="" if _bs == 0 else "black",
                tags=tag)"""),
# Line BorderStyle 虛線/透明
("""            canvas.create_line(
                ox + lx1 * scale, oy + ly1 * scale,
                ox + lx2 * scale, oy + ly2 * scale,
                fill=app.get("border_color")
                or app.get("border_color_default") or "black",
                width=max(1, min(5, app.get("border_width") or 1)),
                tags=tag)""",
 """            # 第二十四輪 C：Line BorderStyle（prop11）0 透明
            # 不繪、1 實線、2 虛線、3 點線、4 點虛、5 雙點虛、
            # 6 內實線（語料儲存 3 點線 7 例，舊版一律實線）
            _bs = app.get("border_style")
            if _bs is None:
                _bs = app.get("border_style_default")
            if _bs != 0:
                _dash = {2: (6, 3), 3: (2, 2), 4: (6, 2, 2, 2),
                         5: (6, 2, 2, 2, 2, 2)}.get(_bs, ())
                canvas.create_line(
                    ox + lx1 * scale, oy + ly1 * scale,
                    ox + lx2 * scale, oy + ly2 * scale,
                    fill=app.get("border_color")
                    or app.get("border_color_default") or "black",
                    width=max(1, min(5, app.get("border_width") or 1)),
                    dash=_dash, tags=tag)"""),
# Shape BorderStyle
("""            _outline = app.get("border_color") \\
                or app.get("border_color_default") or "black"
            _bw = max(1, min(5, app.get("border_width") or 1))
            if app.get("shape") in (2, 3):
                canvas.create_oval(x0, y0, x1, y1, fill=_fill,
                                   outline=_outline, width=_bw,
                                   tags=tag)
            else:
                canvas.create_rectangle(x0, y0, x1, y1,
                                        fill=_fill,
                                        outline=_outline, width=_bw,
                                        tags=tag)""",
 """            _outline = app.get("border_color") \\
                or app.get("border_color_default") or "black"
            _bw = max(1, min(5, app.get("border_width") or 1))
            # 第二十四輪 C：Shape BorderStyle（prop13）0 透明
            # 無框、2-5 虛線族（語料儲存 0 兩例、6 一例，
            # 舊版一律實線框）
            _bs = app.get("border_style")
            if _bs is None:
                _bs = app.get("border_style_default")
            if _bs == 0:
                _outline = ""
            _dash = {2: (6, 3), 3: (2, 2), 4: (6, 2, 2, 2),
                     5: (6, 2, 2, 2, 2, 2)}.get(_bs, ())
            if app.get("shape") in (2, 3):
                canvas.create_oval(x0, y0, x1, y1, fill=_fill,
                                   outline=_outline, width=_bw,
                                   dash=_dash, tags=tag)
            else:
                canvas.create_rectangle(x0, y0, x1, y1,
                                        fill=_fill,
                                        outline=_outline, width=_bw,
                                        dash=_dash, tags=tag)"""),
]

def apply(path, pairs):
    src = open(path, encoding="utf-8").read()
    for old, new in pairs:
        n = src.count(old)
        assert n == 1, f"{path}: anchor count {n} for {old[:60]!r}"
        src = src.replace(old, new)
    open(path, "w", encoding="utf-8").write(src)
    print(path, "patched", len(pairs), "hunks")

apply(os.path.join(PKG, "vb1_decoder.py"), SHARED)
apply(os.path.join(PKG, "vb1_gui.py"), SHARED + GUI_ONLY)
