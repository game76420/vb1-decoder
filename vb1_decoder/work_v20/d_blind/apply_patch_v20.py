#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把第二十輪盲測通用修法套到 patched/ 副本（不改主程式）。
_fp_* 共用段在 decoder/gui 兩檔同步插入相同文字；token override
只在 decoder。證據見 report.md / proposed_props.json。"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PATCHED = os.path.join(HERE, "patched")

PROP_BLOCK = '''
# 第二十輪盲測（work_v20/d_blind，34 支全新樣本）：對齊求解+
# 位元組判讀定案的通用屬性文法。寬度證據：被阻擋串流試走唯一
# 最佳（Combo30/Label22/TextBox21/SSFrame21 str 全走完）或整鏈
# 走到 ff 尾段（ctCHECK/ctTIPS/SpinButton/MListBox/BL3DPush 等
# 新 VBX 類別，幾何 pid 4/4/2/16/2、ctCHECK caption=24、
# BL3DPush caption=12）。語意未定名者只定寬度。衝突未採：
# MMControl prop1（VB1 MissileMaster u8 鏈 vs 表內 u16）、
# CommonDialog prop5/8（SoundStage str 鏈 vs 表內 u8 鏈），
# 疑廠商/版本變體，待版本感知型別表，見 report.md。
_fp_pt(["ComboBox"], [30], "str")
_fp_pt(["Label"], [22], "str")
_fp_pt(["TextBox"], [21], "str")
_fp_pt(["VBX:SSFrame"], [21], "str")
_fp_pt(["VBX:Grid"], [3], "color")
_fp_pt(["VScrollBar"], [18], "u8")
_fp_pt(["OptionButton"], [25], "u8")
_fp_pt(["TextBox"], [34], "u8")
_fp_pt(["VBX:ctCHECK"], [1, 14], "u16")
_fp_pt(["VBX:ctCHECK"], [2, 3, 30], "color")
_fp_pt(["VBX:ctCHECK"], [4], "geom8")
_fp_pt(["VBX:ctCHECK"], [12, 24], "str")
_fp_pt(["VBX:ctCHECK"], [16, 28, 29, 31, 32], "u8")
_fp_pt(["VBX:ctCHECK"], [17], "font")
_fp_pt(["VBX:ctCHECK"], [26, 27], "i32")
_fp_pt(["VBX:ctTIPS"], [4], "geom8")
_fp_pt(["VBX:ctTIPS"], [6], "font")
_fp_pt(["VBX:ctTIPS"], [12], "color")
_fp_pt(["VBX:ctTIPS"], [13], "i32")
_fp_pt(["VBX:ctTIPS"], [15, 18], "u16")
_fp_pt(["VBX:ctTIPS"], [16, 17, 22, 23], "u8")
_fp_pt(["VBX:ctTIPS"], [20, 21], "bool")
_fp_pt(["VBX:SpinButton"], [1, 15, 20, 21], "u16")
_fp_pt(["VBX:SpinButton"], [2], "geom8")
_fp_pt(["VBX:SpinButton"], [12], "str")
_fp_pt(["VBX:MMControl"], [16, 18, 20, 21, 22, 23, 24, 25, 27, 29,
                           35], "u8")
_fp_pt(["VBX:MMControl"], [17], "u16")
_fp_pt(["VBX:MMControl"], [39, 40], "str")
_fp_pt(["VBX:MListBox"], [25, 43, 60, 61, 74, 79], "i32")
_fp_pt(["VBX:MListBox"], [26, 65, 66, 67, 73, 112], "bool")
_fp_pt(["VBX:MListBox"], [27, 44, 51, 68, 69, 75, 76, 87, 97], "u8")
_fp_pt(["VBX:MListBox"], [11, 64, 70 + 0], "color")
_fp_pt(["VBX:MListBox"], [16], "geom8")
_fp_pt(["VBX:MListBox"], [19, 28, 45, 50, 52, 77, 78, 80, 81, 85,
                          95, 96, 102, 104, 107, 108], "u16")
_fp_pt(["VBX:MListBox"], [72], "str")
_fp_pt(["VBX:BL3DPush"], [2], "geom8")
_fp_pt(["VBX:BL3DPush"], [12], "str")
_fp_pt(["VBX:BL3DPush"], [20, 22, 25], "u8")
_fp_pt(["VBX:BL3DPush"], [23], "i32")
_fp_pt(["VBX:BLFormEx"], [2], "geom8")
_fp_pt(["VBX:BLCtl3D"], [2], "geom8")
_fp_pt(["VBX:BLCtl3D"], [8, 13, 15, 17], "u8")
'''

# MListBox 上面 70 同時 bool/color 筆誤修正：70=bool、71=color
PROP_BLOCK = PROP_BLOCK.replace(
    '_fp_pt(["VBX:MListBox"], [11, 64, 70 + 0], "color")',
    '_fp_pt(["VBX:MListBox"], [11, 64, 70, 71], "color")')

ANCHOR = '_fp_pt(["VBX:Mh3dButn"], [28], "bool")  # MODEL MultiLine（恆255候選定名）\n'
CAP_OLD = '"VBX:vsInForm": 13}.get(out["class_name"])'
CAP_NEW = ('"VBX:vsInForm": 13, "VBX:ctCHECK": 24,\n'
           '                "VBX:BL3DPush": 12}.get(out["class_name"])')

TOKEN_BLOCK = '''
# 第二十輪盲測（work_v20/d_blind）：desync 根因 token operand
# 長度 override。VB3 686D/6877/6895 為 ARG_FRAME_B 家族變體
# （handler mov dx,imm/mov cx,n/jmp 共通段，同 6845 型態，
# operand 4）；6926/692D 同族 mov cx,n 型態 operand 2
# （HebrewCalendar desync 8->0）；1CBE/1AA6 handler 尾
# mov si,es:[si] 消費分支目標字，模擬器未計（WordsearchMania/
# Notebook23 desync 1->0，1AA6 長度 2/4 皆重同步，採分支
# 目標判讀 4，明標未證）。語意身分未定案者標 GUESS Tier B，
# 不計 restored。VB2 28E3 operand 恆 4000、長度 2
# （WealthPartner/PrintVB desync 3->0），語意未解不命名。
VB3_OVERRIDE.update({0x686D: 4, 0x6877: 4, 0x6895: 4,
                     0x6926: 2, 0x692D: 2, 0x1CBE: 4, 0x1AA6: 4})
VB3_SEMANTICS.update({
    0x686D: ('CALL', 'ARG_FRAME_B_GUESS（引數框家族變體推定 Tier B）'),
    0x6877: ('CALL', 'ARG_FRAME_B_GUESS（引數框家族變體推定 Tier B）'),
    0x6895: ('CALL', 'ARG_FRAME_B_GUESS（引數框家族變體推定 Tier B）'),
    0x6926: ('CALL', 'ARG_FRAME_B_GUESS（引數框家族變體推定 Tier B）'),
    0x692D: ('CALL', 'ARG_FRAME_B_GUESS（引數框家族變體推定 Tier B）'),
    0x1CBE: ('LOOP', 'LOOP_NEXT_BRANCH_GUESS（迴圈比較+分支目標推定 Tier B）'),
    0x1AA6: ('STORE', 'STORE_LOCAL_VARIANT_BRANCH_GUESS（Variant 存本機+分支目標推定 Tier B）')})
VB2_OVERRIDE.update({0x28E3: 2})
'''
TOKEN_ANCHOR = """VB2_OVERRIDE.update({0x1A64: 4, 0x0D39: 4, 0x0D43: 4, 0x0D57: 4,
                     0x0CC8: 2, 0x0CFF: 2, 0x1B24: 4, 0x1DEE: 4,
                     0x1DF1: 4, 0x1C6D: 4, 0x1D85: 2, 0x1D88: 2,
                     0x0425: 4, 0x0481: 4, 0x0129: 4, 0x01E9: 4,
                     0x4C13: 4, 0x00B7: 4, 0x0439: 4, 0x013D: 4,
                     0x0572: 4, 0x003F: 4, 0x00A1: 4, 0x04AC: 4,
                     0x050F: 4, 0x4CF0: 4, 0x4CD2: 4, 0x4D06: 4})
"""

for fname in ("vb1_decoder.py", "vb1_gui.py"):
    path = os.path.join(PATCHED, fname)
    text = open(path, encoding="utf-8").read()
    assert text.count(ANCHOR) == 1, (fname, "prop anchor")
    assert text.count(CAP_OLD) == 1, (fname, "cap anchor")
    text = text.replace(ANCHOR, ANCHOR + PROP_BLOCK)
    text = text.replace(CAP_OLD, CAP_NEW)
    if fname == "vb1_decoder.py":
        assert text.count(TOKEN_ANCHOR) == 1, "token anchor"
        text = text.replace(TOKEN_ANCHOR, TOKEN_ANCHOR + TOKEN_BLOCK)
    open(path, "w", encoding="utf-8").write(text)
    print("patched", fname)
