#!/usr/bin/env python3
"""v27-E patch 套用（錨點編輯，可重現副本 vb1_decoder.py）。"""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
p=os.path.join(HERE,'vb1_decoder.py'); s=open(p,encoding='utf-8').read()
anchor="\ndef vb23_token_semantics(version, tok):"
assert s.count(anchor)==1
block='''
# --- 第二十七輪 E 新盲測（work_v27/e_blind）：handler 靜態
# 反組譯（VBRUN300 handler segment，probe_handler*.log）---
# 0x6C10/0x6D3B LOAD/STORE_FIELD_CURRENCY：field 族 kind
# 11 14/12 14 入口（WORD 11 04/12 04、DWORD 12 08、
# SINGLE 11 0c/12 0c 同族），lods operand 後 pop base、
# push/pop [bx+6..0] 共 8B；BMASTER1 語境證實 Currency
# （CURRENCY_FROM_INT 後 store、CURRENCY_LT/NE_CMP 與
# PUSH_TYPE_8006 前 load；unknown 26+12）。
# 0x2F1B/0x2F1E STORE_DESC_DOUBLE：2F0A/2F0D
# STORE_DESC_SINGLE（fstps）同形 kind 入口+本體，fstpl
# [desc]（WINSTIME BOS PUSH_SINGLE_0 後 unknown 21）。
# 0x763F STR_CURRENCY_FN：dispatch stub call 793F id byte
# 0x30（id49，STR_FN id45/STR_LONG id46/STR_DOUBLE id47
# 同族），BMASTER1 皆在 Currency load 後、STR_CONCAT 前。
# 0x773A MID_ASSIGN_STMT 本體入口：7737 mov ax,8b 後
# pop ax，773A 直接 pop ax（7731 xor ax 省略長度變體
# 同尾 773b）；BMASTER1 LOAD_DESC_VARIANT_REF 後 unknown 8。
# 0x36BC FILE_INPUT_VAR_B 本體入口：36B6 prefix
# 33c0 50 b88200 後 call 7958 id byte 7e（id127）；
# BMASTER1 FILE_INPUT_SETUP..FILE_INPUT_END 間 unknown 3。
# 0x369E FILE_INPUT_VAR_C：dispatch stub call 7958 id
# byte 7b（id124，3698 FILE_INPUT_VAR id123 同族 stride6）；
# RUMMY500 Input # 變數列中 unknown 5。
# 0x6039 RUNTIME_STMT_AL6D_GUESS：al 分派 stub（6032
# al6c/603f al87/6045 al75 同族 stride），Tier B 明標
# 不計 restored；RUMMY500 Print # 語境 unknown 4。
VB3_SEMANTICS.update({
    0x6C10: ('LOAD', 'LOAD_FIELD_CURRENCY（pop base push [bx+6..0] 8B Currency 欄位）'),
    0x6D3B: ('STORE', 'STORE_FIELD_CURRENCY（pop base pop 8B 存入 Currency 欄位）'),
    0x2F1B: ('STORE', 'STORE_DESC_DOUBLE（kind 入口 fstpl [desc]）'),
    0x2F1E: ('STORE', 'STORE_DESC_DOUBLE（fstpl [desc] 本體入口）'),
    0x763F: ('STRING', 'STR_CURRENCY_FN（dispatch id49 Str$ Currency）'),
    0x773A: ('RUNTIME', 'MID_ASSIGN_STMT（Mid$ 指派本體入口 pop ax）'),
    0x36BC: ('CALL', 'FILE_INPUT_VAR_B（dispatch id127 Input # 變數本體入口）'),
    0x369E: ('CALL', 'FILE_INPUT_VAR_C（dispatch id124 Input # 變數）'),
    0x6039: ('EXPR', 'RUNTIME_STMT_AL6D_GUESS（al 分派 runtime 敘述（Print/Cls 族）Tier B）'),
})
'''
s=s.replace(anchor,block+anchor)
old='elif m in ("FILE_INPUT_VAR", "FILE_INPUT_VAR_B"):'
assert s.count(old)==1
s=s.replace(old,'elif m in ("FILE_INPUT_VAR", "FILE_INPUT_VAR_B", "FILE_INPUT_VAR_C"):  # v27-E id124 同堆疊效果')
open(p,'w',encoding='utf-8').write(s)
print('patched',p)
