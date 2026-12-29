#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二十二輪 C 修法套用到 patched/ 副本（不改主檔）。
_fp_* 共用段 decoder/gui 插入相同文字；token override 只 decoder。"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))

SHARED_PROPS = '''
# 第二十二輪盲測（work_v22/c_blind，21 支全新樣本）：新 VBX
# 屬性文法。證據：樣本附帶 VBX 之 MODEL pprops 序號
# （MHGLBL/MHTM200/TOOLBUTN.VBX 靜態解析，vbx_models.json）
# + 整鏈走到 ff 尾段的位元組判讀（trial_props.py 全走完）；
# FXLabel/FXImage 無 MODEL（finder 未檢出），僅整鏈判讀，
# 語意未定名者只定寬度。Mh3dLabel geom=15（common-6）、
# caption=3、font=9、TabIndex=18；MhTimer Interval=3(i32)、
# Enabled=2、geom=6；ToolButton geom=3（common-6）、
# Picture=17、HintMessage=24；FXLabel geom=3、font=10、
# caption=20；FXImage geom=3、Picture=15。
_fp_pt(["VBX:Mh3dLabel"], [1, 18, 25, 38], "u16")
_fp_pt(["VBX:Mh3dLabel"], [2, 27, 29, 32, 33, 34], "color")
_fp_pt(["VBX:Mh3dLabel"], [3], "str")
_fp_pt(["VBX:Mh3dLabel"], [9], "font")
_fp_pt(["VBX:Mh3dLabel"], [15], "geom8")
_fp_pt(["VBX:Mh3dLabel"], [6, 21, 23, 26, 28, 30, 42], "u8")
_fp_pt(["VBX:Mh3dLabel"], [24], "bool")
_fp_pt(["VBX:MhTimer"], [2], "u8")
_fp_pt(["VBX:MhTimer"], [3], "i32")
_fp_pt(["VBX:MhTimer"], [6], "geom8")
_fp_pt(["VBX:ToolButton"], [3], "geom8")
_fp_pt(["VBX:ToolButton"], [7, 8, 15, 16, 20, 21, 22, 25], "u8")
_fp_pt(["VBX:ToolButton"], [17], "pic")
_fp_pt(["VBX:ToolButton"], [18, 19], "u16")
_fp_pt(["VBX:ToolButton"], [24], "str")
_fp_pt(["VBX:FXLabel"], [2, 28, 30, 59, 62, 63], "color")
_fp_pt(["VBX:FXLabel"], [3], "geom8")
_fp_pt(["VBX:FXLabel"], [10], "font")
_fp_pt(["VBX:FXLabel"], [20], "str")
_fp_pt(["VBX:FXLabel"], [21, 23, 24, 25, 26, 29, 31, 34, 35, 36, 37,
                          38, 39, 44, 45, 46, 53, 54, 55, 56, 57,
                          60, 64], "u8")
_fp_pt(["VBX:FXLabel"], [22, 40, 43, 48], "i32")
_fp_pt(["VBX:FXLabel"], [27, 32, 33, 41, 42, 49, 50, 51, 58, 61], "u16")
_fp_pt(["VBX:FXImage"], [3], "geom8")
_fp_pt(["VBX:FXImage"], [13, 16, 17, 20, 25, 26, 30, 31, 32, 33, 34,
                          35, 37, 41, 45], "u8")
_fp_pt(["VBX:FXImage"], [15], "pic")
_fp_pt(["VBX:FXImage"], [18, 19, 22, 23, 28, 39, 42], "u16")
_fp_pt(["VBX:FXImage"], [21, 24, 38], "i32")
_fp_pt(["VBX:FXImage"], [27, 36, 40, 43, 44], "color")
# 第二十二輪盲測標準類別：Drive/Dir/File prop8 u8（WinBond
# 三類同型 08 00 後接 TabIndex+ff 尾段）；Dir/Drive prop26
# str、File prop33 str（Spades 三類 Tag="OLD" 同型）、
# File prop23 font（Spades，Dir/Drive font=16 已在表）；
# CheckBox prop25 u8（ViaPrint，鏡像 OptionButton25）。
_fp_pt(["DriveListBox", "DirListBox", "FileListBox"], [8], "u8")
_fp_pt(["DriveListBox", "DirListBox"], [26], "str")
_fp_pt(["FileListBox"], [23], "font")
_fp_pt(["FileListBox"], [33], "str")
_fp_pt(["CheckBox"], [25], "u8")
'''

COMBO_OLD = '''                if cls == "ComboBox" and pid == 11 \\
                        and stream[pos] == 0x12 \\
                        and pos + 3 == len(stream):
                    # VB1 空 Text：0b 後直接接 TabIndex(0x12)+u16，
                    # 無長度字節（Jigsawed/FONTER/WINWIS，v15）
                    val = ""
                    ln = 0'''
COMBO_NEW = '''                if cls == "ComboBox" and pid == 11 \\
                        and stream[pos] in (0x0C, 0x12) \\
                        and _fp_parse_props(
                            b"\\x00" + stream[pos:], cls)[1]:
                    # 空 Text：0b 後無長度字節，直接接下一屬性
                    # （VB1 TabIndex 0x12，Jigsawed/FONTER/WINWIS
                    # v15；第二十二輪盲測 VB2/VB3 另有 font 0x0C
                    # 與 TabIndex 後接 Tag/ff 尾段共 36 串流）。
                    # 以「後段整鏈可循序走完」為守衛，避免誤判
                    # 長度 12/18 的真 Text（主31+盲21 盤點：真
                    # Text 長度 12/18 零例，空 Text 後接 0x0C/
                    # 0x12 共 47 例）。
                    val = ""
                    ln = 0'''

CAP_OLD = '"VBX:BL3DPush": 12}.get(out["class_name"])'
CAP_NEW = ('"VBX:BL3DPush": 12, "VBX:Mh3dLabel": 3,\n'
           '                "VBX:FXLabel": 20}.get(out["class_name"])')

EV_OLD = '"VBX:csPicture": (22, 25), "VBX:VBMailslots": (3, None),'
EV_NEW = ('"VBX:csPicture": (22, 25), "VBX:VBMailslots": (3, None),\n'
          '    # 第二十二輪盲測 MODEL pprops：Mh3dLabel Enabled6/\n'
          '    # Visible21、MhTimer Enabled2 無 Visible、\n'
          '    # ToolButton Enabled7/Visible8\n'
          '    "VBX:Mh3dLabel": (6, 21), "VBX:MhTimer": (2, None),\n'
          '    "VBX:ToolButton": (7, 8),')

TOKEN_BLOCK = '''
# 第二十二輪盲測（work_v22/c_blind）：desync 根因 token
# operand 長度 override。VB3 0x1A8F FOR_LONG_SETUP handler
# lodsw 後尾 mov si,es:[si] 消費分支目標字，模擬器未計
# （同 v20 0x1CBE 型態，Spades27/GradeBook302 desync 3->0）；
# 0x6881 為 v20 未觀察之 ARG_FRAME_B 家族成員（mov dx,68ac/
# mov cx,5/jmp 684b 通通段，同 6845，operand 4）；0x6934
# mov cx,5/jmp 家族（同 6926，operand 2，長度 4 亦重同步，
# 採家族判讀 2，明標未證）。VB2 0x0CBD handler lodsw 後
# xchg si,ax+dispatch，operand 4 重同步（GroceryManager202
# desync 1->0），第二字語意未解。語意身分未定案者標
# GUESS Tier B，不計 restored。
VB3_OVERRIDE.update({0x1A8F: 4, 0x6881: 4, 0x6934: 2})
VB3_SEMANTICS.update({
    0x6881: ('CALL', 'ARG_FRAME_B_GUESS（引數框家族變體推定 Tier B）'),
    0x6934: ('CALL', 'ARG_FRAME_B_GUESS（引數框家族變體推定 Tier B）')})
VB2_OVERRIDE.update({0x0CBD: 4})
'''
TOKEN_ANCHOR = "VB2_OVERRIDE.update({0x28E3: 2})"

def patch(path, is_decoder):
    s = open(path, encoding="utf-8").read()
    anchor = '_fp_pt(["VBX:BLCtl3D"], [8, 13, 15, 17], "u8")'
    assert s.count(anchor) == 1 and "第二十二輪盲測" not in s, path
    s = s.replace(anchor, anchor + "\n" + SHARED_PROPS)
    assert s.count(COMBO_OLD) == 1, (path, "combo")
    s = s.replace(COMBO_OLD, COMBO_NEW)
    assert s.count(CAP_OLD) == 1, (path, "cap")
    s = s.replace(CAP_OLD, CAP_NEW)
    assert s.count(EV_OLD) == 1, (path, "ev")
    s = s.replace(EV_OLD, EV_NEW)
    if is_decoder:
        assert s.count(TOKEN_ANCHOR) == 1, (path, "tok")
        s = s.replace(TOKEN_ANCHOR, TOKEN_ANCHOR + "\n" + TOKEN_BLOCK)
    open(path, "w", encoding="utf-8").write(s)
    print("patched", path)

if __name__ == "__main__":
    patch(os.path.join(HERE, "patched", "vb1_decoder.py"), True)
    patch(os.path.join(HERE, "patched", "vb1_gui.py"), False)
