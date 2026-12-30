#!/usr/bin/env python3
"""錨點編輯重現 v32E 副本：backup_v31_decoder.py -> vb1_decoder.py（逐位相同驗證）。"""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(HERE,'backup_v31_decoder.py'),encoding='utf-8').read()
BLOCK="\n# 第三十二輪 E 新盲測（work_v32/e_blind，handler 證據見 report.md）：\n# VB3 0x0E2A MARK_ARRAY_CLEANUP_B（or ss:[1F8E],4 後 jmp，\n# 同 VB2 同址定案位元組同形）；0x3C73 FCMP_LT kind 入口\n# （mov ax,00E3 後收斂 3C76 FCMP_LT 本體，DAEDALUS\n# PUSH_SINGLE_10 後 IF 語境）。\nVB3_SEMANTICS.update({\n    0x0E2A: ('MARK', 'MARK_ARRAY_CLEANUP_B（or flag bit 後 jmp，同 VB2 同址）'),\n    0x3C73: ('ARITH', 'FCMP_LT（kind 入口 ax=00E3 收斂 3C76 本體）'),\n})\n# VB2：0x2A9B LOAD_DESC_CURRENCY_B（kind 0B14，lods desc、\n# push [bx+6]/[bx+4]/[bx+2]/[bx]，同 VB3 2AB7 定案同形，\n# OHEAD-22 Currency*Double 語境）；0x2D70\n# STORE_DESC_CURRENCY_B（kind 0C14，pop 四 word 存 desc，\n# CURRENCY_FROM_DOUBLE 後語境）；0x3B00 CURRENCY_ADD_ID155\n# （dispatch thunk 位元組形同 VB3 3C86 定案，Currency+\n# Currency 語境）；0x0E9D CURRENCY_FROM_INT（pop ax farcall\n# x10000 定標，同 VB3 同址定案，PUSH_0 後存 Currency）；\n# 0x50F3 SETATTR_STMT／0x50E9 GETATTR_FN（dispatch id90\n# push 1/0 mode，同 VB3 53F3/53EB 定案；50E9 原\n# DISPATCH_90_GUESS 升級，WMCSAVE 字串+屬性 int 語境）；\n# 0x37E1 CMP_EQ_INT_B（pop ax/cx cmp je dec push bool，\n# Integer = 本體）；0x1009 DOUBLE_TO_SINGLE_TMP_B\n# （sub sp,4 fstps/flds ss:[bx] Single 捨入，FMUL 後\n# FADD_SINGLE 語境）。\nVB2_LABELS.update({\n    0x2A9B: 'LOAD_DESC_CURRENCY_B',\n    0x2D70: 'STORE_DESC_CURRENCY_B',\n    0x3B00: 'CURRENCY_ADD_ID155',\n    0x0E9D: 'CURRENCY_FROM_INT',\n    0x50F3: 'SETATTR_STMT',\n    0x50E9: 'GETATTR_FN',\n    0x37E1: 'CMP_EQ_INT_B',\n    0x1009: 'DOUBLE_TO_SINGLE_TMP_B',\n})\n"
anchor="\ndef vb23_token_semantics(version, tok):"
assert anchor in s and '第三十二輪 E' not in s
s=s.replace(anchor,BLOCK+anchor,1)
old='        elif m in ("CURRENCY_FROM_DOUBLE", "CURRENCY_FROM_LONG_B",\n                   "CURRENCY_FROM_INT"):'; new='        elif m == "DOUBLE_TO_SINGLE_TMP_B":\n            # v32E VB2 0x1009：fstps/flds ss:[bx] Single 捨入，\n            # FPU 值 identity、寬度收為 Single\n            if widths:\n                widths[-1] = 2\n            stats["double_to_single_tmp"] += 1\n        elif m in ("CURRENCY_FROM_DOUBLE", "CURRENCY_FROM_LONG_B",\n                   "CURRENCY_FROM_INT"):'
assert old in s; s=s.replace(old,new,1)
out=os.path.join(HERE,'vb1_decoder.py')
print('APPLY_EDITS_REPRO_OK' if s==open(out,encoding='utf-8').read() else 'APPLY_EDITS_MISMATCH')
