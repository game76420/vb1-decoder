#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v22 B patch 套用：共用 _fp_* 段對 gui_v22/decoder_v22 逐字相同套用，
GUI 專屬段只套 gui_v22。樣本只靜態分析不執行。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))

def sub(s, old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:80])
    return s.replace(old, new)

SHARED = []
# 1) EV map 新增（MODEL pprops 證據，research_vbx_ev_v22.log）
SHARED.append((
    '    "VBX:csPicture": (22, 25), "VBX:VBMailslots": (3, None),\n}',
    '    "VBX:csPicture": (22, 25), "VBX:VBMailslots": (3, None),\n'
    '    # 第二十二輪 B：v20 盲測新類別 MODEL pprops 定案\n'
    '    # （CTCHECK/CTTIPS/SPIN/MLIST/BLFX10/EMEDIT/VBPICBTN.VBX\n'
    '    # 靜態解析，work_v22/b_form/research_vbx_ev_v22.log；\n'
    '    # CTTIPS MODEL 奇數偏移 359，舊 finder 步長 2 漏檢）。\n'
    '    # ctTIPS 無 Visible（Enabled 19）；AniPushButton\n'
    '    # （ANIBUTON.VBX 無 MODEL 字串表）/TxtWnd（語料無 VBX）/\n'
    '    # vsViewPort（Visible pid 12 共通與 26 具名重複，歧義）\n'
    '    # 維持未解不入表。\n'
    '    "VBX:ctCHECK": (16, 8), "VBX:ctTIPS": (19, None),\n'
    '    "VBX:SpinButton": (6, 7), "VBX:MListBox": (4, 23),\n'
    '    "VBX:BL3DPush": (9, 8), "VBX:Editor": (9, 10),\n'
    '    "VBX:PicBtn": (8, 9),\n}'))
# 2) EV NO_PROP 新增
SHARED.append((
    '                  "VBX:CSPict", "VBX:VideoSoftAwk"}',
    '                  "VBX:CSPict", "VBX:VideoSoftAwk",\n'
    '                  # 第二十二輪 B：MODEL pprops 無 -10/-11 定案\n'
    '                  # （BLFX10/VBDLG31/VBCTL3D/DBTTIP/MSGHOOK/\n'
    '                  # VBIO.VBX，research_vbx_ev_v22.log）\n'
    '                  "VBX:BLCtl3D", "VBX:BLFormEx", "VBX:CommDlg",\n'
    '                  "VBX:Ctl3D", "VBX:DBTTip", "VBX:MsgHook",\n'
    '                  "VBX:VBIO"}'))
# 3) ALIGN map 新增（MODEL Alignment 槽 + VBX 列舉字串）
SHARED.append((
    '_FP_ALIGN_MAP = {"Label": (20, "證實"), "TextBox": (36, "推定")}',
    '# 第二十二輪 B：Alignment 槽 MODEL 定案，列舉字串證實\n'
    '# （THREED.VBX：SSCheck/SSOption 0左/1右、SSFrame 0左/1右/2中、\n'
    '# SSPanel 0-8 九宮格 左上/左中/左下/右上/右中/右下/中上/中中/中下；\n'
    '# CTCHECK.VBX 0左/1右；BLFX10.VBX BL3DPush 0左/1右/2中）\n'
    '_FP_ALIGN_MAP = {"Label": (20, "證實"), "TextBox": (36, "推定"),\n'
    '                 "VBX:SSCheck": (23, "證實"),\n'
    '                 "VBX:SSOption": (23, "證實"),\n'
    '                 "VBX:SSFrame": (22, "證實"),\n'
    '                 "VBX:SSPanel": (36, "證實"),\n'
    '                 "VBX:ctCHECK": (29, "證實"),\n'
    '                 "VBX:BL3DPush": (27, "證實")}'))
# 4) runtime 不可見類別（比照 MhInvisible 既有處理）
SHARED.append((
    '    if cls == "VBX:MhInvisible":\n'
    '        out["visible"] = False\n'
    '        conf["visible"] = "推定"\n'
    '        out["visible_source"] = (\n'
    '            "MODEL 無 Visible 屬性（設計時不可見，推定）")',
    '    if cls == "VBX:MhInvisible":\n'
    '        out["visible"] = False\n'
    '        conf["visible"] = "推定"\n'
    '        out["visible_source"] = (\n'
    '            "MODEL 無 Visible 屬性（設計時不可見，推定）")\n'
    '    # 第二十二輪 B：runtime 不可見類別（MODEL 無 Visible 屬性\n'
    '    # + 類別語意為工具/對話/提示/表單增強，設計時圖示；\n'
    '    # PictureClip 另有 picture_mode runtime_visible=False\n'
    '    # 證據、ctTIPS 幾何 30x30 twips 圖示形）。乾淨模式隱藏、\n'
    '    # 除錯模式照繪；分級推定不灌證實。vsPrinter 有 Visible\n'
    '    # 槽且可作預覽面，不列入。\n'
    '    if cls in _FP_RUNTIME_INVISIBLE:\n'
    '        out["visible"] = False\n'
    '        conf["visible"] = "推定"\n'
    '        out["visible_source"] = (\n'
    '            "runtime 不可見類別（MODEL 無 Visible，推定；"\n'
    '            "第二十二輪 B）")'))
SHARED.append((
    '_FP_ALIGN_MAP = {',
    '_FP_RUNTIME_INVISIBLE = {\n'
    '    "VBX:PictureClip", "VBX:ctTIPS", "VBX:DBTTip",\n'
    '    "VBX:CommonDialog", "VBX:CommDlg", "VBX:MsgBlaster",\n'
    '    "VBX:VBMsg", "VBX:MsgHook", "VBX:Init", "VBX:VBIO",\n'
    '    "VBX:SSMenu", "VBX:VBMailslots", "VBX:VideoSoftAwk",\n'
    '    "VBX:Ctl3D", "VBX:BLCtl3D", "VBX:BLFormEx",\n'
    '    "VBX:vsInForm", "VBX:CSFORM"}\n'
    '_FP_ALIGN_MAP = {'))

GUI_ONLY = []
# 5) _clip_single 窄寬溢出 bug：width<=4 舊版回全字串（BioBase
#    255twips CheckBox caption 全溢出），改回空字串
GUI_ONLY.append((
    '        """單行置中裁切（按鈕語意）：超寬截字不換行、不加省略號。"""\n'
    '        if not text or width <= 4:\n'
    '            return text or ""',
    '        """單行置中裁切（按鈕語意）：超寬截字不換行、不加省略號。\n'
    '        第二十二輪 B：width<=4 舊版回全字串，窄 CheckBox\n'
    '        （255 twips 僅容方框，BioBase 82 例）caption 全溢出\n'
    '        框外；runtime 為裁切，改回空字串。"""\n'
    '        if not text:\n'
    '            return ""\n'
    '        if width <= 4:\n'
    '            return ""'))
# 6) 字族對映續擴：裝飾/展示字族
GUI_ONLY.append((
    '            elif "corsiva" in _low or "script" in _low or \\\n'
    '                    "chancery" in _low:',
    '            elif "minstrel" in _low or "americo" in _low or \\\n'
    '                    "wet paint" in _low or "wedgie" in _low or \\\n'
    '                    "kaplan" in _low or "outline" in _low:\n'
    '                # 第二十二輪 B：裝飾展示字族（126 支普查各 2-3 例，\n'
    '                # 舊對映落 sans 窄估），以襯線粗體度量近似（推定）\n'
    '                _fam = self._pick_family(\n'
    '                    ("DejaVu Serif", "Liberation Serif",\n'
    '                     "Times New Roman"))\n'
    '            elif "corsiva" in _low or "script" in _low or \\\n'
    '                    "chancery" in _low:'))

for name in ("gui_v22.py", "decoder_v22.py"):
    p = os.path.join(HERE, name); s = open(p, encoding="utf-8").read()
    for old, new in SHARED:
        s = sub(s, old, new)
    if name.startswith("gui"):
        for old, new in GUI_ONLY:
            s = sub(s, old, new)
    open(p, "w", encoding="utf-8").write(s)
    print(name, "patched", len(s))
print("OK")
