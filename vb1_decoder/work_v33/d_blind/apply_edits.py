#!/usr/bin/env python3
"""錨點編輯重現 v33D 副本：backup_v32_decoder.py -> vb1_decoder.py。"""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(HERE,'backup_v32_decoder.py'),encoding='utf-8').read()
BLOCK='''
# 第三十三輪 D 新盲測（work_v33/d_blind，handler 證據見 report.md）：
# VB3 0x1D60 NEXT_SINGLE kind 4E 入口（mov ax,004E 落入 1D63
# 本體 lods frame/flds/fadds/fcompp，尾 mov si,es:[si] 消費
# 分支目標字，operand 2->4；原 LOCAL_CLEANUP_B 標籤更正，
# SSAIRBUS FOR_SINGLE_SETUP frame 對應、目標字原誤讀 unknown）；
# 0x1D05 NEXT_LONG_B kind 4E 入口（落入 1D08 本體，operand
# 4，SSAIRBUS FOR_VARIANT 後 frame 對應）；0x4744
# VARIANT_FIX_B（pop tag 型別表 470C，NEG4720/ABS472C/
# INT4738 同族，Single/Double 路徑 call 15A4 後符號測試
# 截尾，異於 INT 地板路徑；SSAIRBUS Variant 除法後存 int）；
# 0x4290 VARIANT_XOR（call 41EF 後落入 4293 XOR 本體，
# SCHNEEM Asc Xor typed local 後 Chr$ 語境）；0x74EE HEX_FN
# （dispatch id184，同 VB2 67B2 定案，PWBROWSE Asc 後存
# 字串、Len=1 補 "0" 語境）；0x52A9 ENVIRON_FN（dispatch
# id8 字串引數，EMAIL EMAD/EMAH/EMAF/EMAT/EMAP/EMAS/EMAW/
# USR 環境變數名、回字串比 YES/INT，原 DISPATCH_8_GUESS
# 升級）。
VB3_OVERRIDE.update({0x1D60: 4, 0x1D05: 4})
VB3_SEMANTICS.update({
    0x1D60: ('LOOP', 'NEXT_SINGLE（kind 4E 入口，Next Single 步進/比較/分支目標）'),
    0x1D05: ('LOOP', 'NEXT_LONG_B（kind 4E 入口，Next Long 步進/比較/分支目標）'),
    0x4744: ('EXPR', 'VARIANT_FIX_B（pop tag 型別表 Fix，符號測試截尾）'),
    0x4290: ('EXPR', 'VARIANT_XOR（call 41EF 後落入 4293 本體）'),
    0x74EE: ('EXPR', 'HEX_FN（dispatch id184 Hex$，同 VB2 定案）'),
    0x52A9: ('EXPR', 'ENVIRON_FN（dispatch id8 Environ$ 字串引數）'),
})
# VB2：0x0E88 INT_TO_SINGLE（mov ax,006A filds ss:[bx] pop
# ax，同 VB3 同址定案，DIGITIZE int*int FMUL 語境）；
# 0x1D49 NEXT_SINGLE code 入口（lods di flds/fadds/fcompp
# 分支目標，operand 4 模擬已計，DIGITIZE LOAD_LOCAL_ADDR
# 後）；0x3929 NEG_LONG（pop ax/dx jmp 3908 neg/not/adc
# 無條件取負，異於 3902 ABS_LONG 條件取負，CP_TAPE
# PUSH_LONG_CONST 1 後）；0x2A1A POINT_FN／0x4000
# MARK_POINT_B（GFX frame+TYPE_DESC_78 後 x/y，結果 Long
# 存入或與 QBColor 比較，DIGITIZE Point(x,y) 語境 4 處）。
VB2_LABELS.update({
    0x0E88: 'INT_TO_SINGLE',
    0x1D49: 'NEXT_SINGLE',
    0x3929: 'NEG_LONG',
    0x2A1A: 'POINT_FN',
    0x4000: 'MARK_POINT_B',
})
'''
anchor="\ndef vb23_token_semantics(version, tok):"
assert anchor in s and '第三十三輪 D' not in s
s=s.replace(anchor,BLOCK+anchor,1)
edits=[
 # NEXT_SINGLE 渲染（同 NEXT_INT 族）
 ('''        elif m in ("NEXT_INT", "NEXT_INT_B", "NEXT_VARIANT",
                   "NEXT_VARIANT_B", "FOR_NEXT_INT", "FOR_NEXT_INT_B"):''',
  '''        elif m in ("NEXT_INT", "NEXT_INT_B", "NEXT_VARIANT",
                   "NEXT_VARIANT_B", "FOR_NEXT_INT", "FOR_NEXT_INT_B",
                   "NEXT_SINGLE"):'''),
 # ENVIRON_FN / POINT_FN 渲染（DIR_FN 後）
 ('''        elif m == "DIR_FN":
            push(f"Dir$({pop('dir')})", 2)
            stats["dir_fn"] += 1
        elif m == "COMMAND_FN":''',
  '''        elif m == "DIR_FN":
            push(f"Dir$({pop('dir')})", 2)
            stats["dir_fn"] += 1
        elif m == "ENVIRON_FN":
            push(f"Environ$({pop('environ')})", 2)
            stats["environ_fn"] += 1
        elif m == "POINT_FN":
            _y, _x = pop("point"), pop("point")
            push(f"Point({_x}, {_y})", 2)
            stats["point_fn"] += 1
        elif m == "COMMAND_FN":'''),
 # NEG_LONG 渲染（ABS_LONG 後）
 ('''        elif m == "ABS_LONG":
            push(f"Abs({pop('abs_long')})", 2)
            stats["abs_long"] += 1''',
  '''        elif m == "ABS_LONG":
            push(f"Abs({pop('abs_long')})", 2)
            stats["abs_long"] += 1
        elif m == "NEG_LONG":
            push(f"(-{pop('neg_long')})", 2)
            stats["neg_long"] += 1'''),
]
for old,new in edits:
    assert old in s, old[:60]
    s=s.replace(old,new,1)
open(os.path.join(HERE,'vb1_decoder.py'),'w',encoding='utf-8').write(s)
print('APPLY_EDITS_OK',len(s))
