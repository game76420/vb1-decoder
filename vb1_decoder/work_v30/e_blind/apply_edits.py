#!/usr/bin/env python3
"""v30 E 路定案編輯（錨點替換，可重現副本）。證據見 report.md。"""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
p=os.path.join(HERE,'vb1_decoder.py'); s=open(p,encoding='utf-8').read()
def rep(old,new):
    global s
    assert s.count(old)==1,(old[:60],s.count(old)); s=s.replace(old,new)

# 1) token 表：接在 v29 E 區塊後（vb23_token_semantics 前）
anchor="def vb23_token_semantics(version, tok):"
block='''# --- 第三十輪 E 新盲測（work_v30/e_blind）：handler 靜態
# 反組譯（VBRUN200/300，probe_windows*.log）+ 盲測語境 ---
# VB3 0x064A kind0F00 jmp 2E2F Variant 陣列元素 store
# （原誤標 LOAD_ARRAY_ELEM_ADDR_B，TCC100S bare fragment
# 384）；VB2 0x064A/0x065B 同址同 kind 同誤標。
# VB3 0x013D/0x01FD kind0E08/0F08 陣列 Dword load/store
# （TAROPRO unknown 28+12）；0x2CD4/0x2C2A/0x2B7A/0x2AB4
# kind0B14 Currency desc load、0x2F5B/0x2EF3/0x2D89
# kind0C14 store（chqbook unknown 19+1+12+4/11+5+3）；
# 0x3D1D fild/fild/fmul/fistp Currency 乘（unknown 12）；
# 0x31F1 ax 型別鏈收斂 3200 LOAD_LOCAL_ADDR_C（unknown 3）；
# 0x6A95 kind6B00 call 6B35 pop Currency 入框+push far
# （SINGLE/DOUBLE_ARG_FRAME_B 同族，unknown 2）；
# 0x39FE pop ax xor ss:[sp] Integer Xor（unknown 1）；
# 0x384C kind0701 lods 四字 push Currency 常數（unknown 1）；
# 0x34E5 IF_FALSE_LONG_B operand 標籤字（模擬誤計 0，
# DPMCSORD unknown 3）。
# VB2 0x6984 dispatch id137（ax=89 push 0 call 6C07）/
# 0x6A0F id155（ax=9B push 0，tag 分派存入）：堆疊恆
# [value,target_ref] 指派形（PGTW unknown 79+50）；
# 0x6545 kind1300 call 63F4/0x65DB kind1400 call 63F9
# fstps：base 在堆疊頂之陣列 Variant load/Single store，
# operand [dim,desc] 模擬誤計 0/2（unknown 18+4+誤讀族）；
# 0x2320/0x2342 fstps [bp+3A/3E] Circle 參數槽（VB3
# GRAPHICS_COORD_SINGLE_B/C 同形，WIN$EASY unknown 4+4）；
# family 定案：0x0546/0x04F8 kind0E1C 字串元素 load、
# 0x015B kind0E0C/0x0187 kind0E0C 元素 load、
# 0x05BE kind0F1C 字串元素 store、0x01A2/0x02A4 base+
# fixed-string-desc 在堆疊之元素 load（operand 0）、
# 0x3248 kind0B1C desc 參照 load。
# Tier B guess（明標不計 restored）：VB2 0x2814/0x2875
# 圖形 frame 計算（kind A000/A100，Circle arc 槽運算）、
# 0x6B00 Variant 字串比較 dispatch（語境 <>0 測試）。
VB2_LABELS.update({
    0x064A: 'STORE_ARRAY_ELEM_VARIANT_B',
    0x065B: 'STORE_ARRAY_ELEM_VARIANT_B',
    0x6984: 'ASSIGN_STRING_REF', 0x6A0F: 'ASSIGN_VARIANT_REF',
    0x6545: 'LOAD_ARRAY_ELEM_VARIANT_BASE',
    0x65DB: 'STORE_ARRAY_ELEM_SINGLE_BASE',
    0x2320: 'GRAPHICS_COORD_SINGLE_B',
    0x2342: 'GRAPHICS_COORD_SINGLE_C',
    0x2814: 'GRAPHICS_ARC_FRAME_GUESS',
    0x2875: 'GRAPHICS_ARC_FRAME_GUESS',
    0x6B00: 'VARIANT_COMPARE_GUESS',
    0x0546: 'LOAD_ARRAY_ELEM_STRING_B',
    0x04F8: 'LOAD_ARRAY_ELEM_STRING_C',
    0x015B: 'LOAD_ARRAY_ELEM_DEREF_B',
    0x0187: 'LOAD_ARRAY_ELEM_SINGLE_C',
    0x05BE: 'STORE_ARRAY_ELEM_STRING_DEREF_B',
    0x01A2: 'LOAD_ARRAY_ELEM_STRING_BASE',
    0x02A4: 'LOAD_ARRAY_ELEM_CURRENCY_BASE',
    0x3248: 'LOAD_DESC_REF_B',
})
VB2_OVERRIDE.update({0x6545: 4, 0x65DB: 4})
VB3_OVERRIDE.update({0x34E5: 2})
VB3_SEMANTICS.update({
    0x064A: ('STORE', 'STORE_ARRAY_ELEM_VARIANT_B（kind 0F00 jmp 2E2F，原誤標 LOAD）'),
    0x013D: ('LOAD', 'LOAD_ARRAY_ELEM_DWORD_B（kind 0E08 push [bx+2]/[bx]）'),
    0x01FD: ('STORE', 'STORE_ARRAY_ELEM_DWORD_B（kind 0F08 pop [bx]/[bx+2]）'),
    0x2CD4: ('LOAD', 'LOAD_DESC_CURRENCY_B（kind 0B14 push Currency desc）'),
    0x2C2A: ('LOAD', 'LOAD_DESC_CURRENCY_B（kind 0B14 far desc Currency）'),
    0x2B7A: ('LOAD', 'LOAD_DESC_CURRENCY_B（kind 0B14 push Currency desc）'),
    0x2AB4: ('LOAD', 'LOAD_DESC_CURRENCY_B（kind 0B14 far desc Currency）'),
    0x2F5B: ('STORE', 'STORE_DESC_CURRENCY_B（kind 0C14 pop Currency desc）'),
    0x2EF3: ('STORE', 'STORE_DESC_CURRENCY_B（kind 0C14 pop Currency desc）'),
    0x2D89: ('STORE', 'STORE_DESC_CURRENCY_B（kind 0C14 far desc Currency）'),
    0x3D1D: ('ARITH', 'CURRENCY_MUL_B（fild/fild/fmul/fistp Currency 乘）'),
    0x31F1: ('LOAD', 'LOAD_LOCAL_ADDR_C（ax=100B 鏈收斂 3200 本體）'),
    0x6A95: ('CALL', 'CURRENCY_ARG_FRAME_B（kind 6B00 pop Currency 入框）'),
    0x39FE: ('ARITH', 'INT_XOR_B（pop ax xor ss:[sp]）'),
    0x384C: ('PUSH', 'PUSH_CURRENCY_CONST（kind 0701 lods 四字）'),
})

'''
rep(anchor,block+anchor)

# 2) identity prefix 加 CURRENCY_ARG_FRAME
rep('"DOUBLE_ARG_FRAME", "FCOMPP_CLEANUP", "FXCH")',
    '"DOUBLE_ARG_FRAME", "FCOMPP_CLEANUP", "FXCH",\n                         "CURRENCY_ARG_FRAME")')
# 3) INT_XOR_B binop
rep('_VB23_BINOPS.update({"CURRENCY_EQ_CMP": "=",',
    '_VB23_BINOPS.update({"INT_XOR_B": "Xor", "CURRENCY_EQ_CMP": "=",')
# 4) LOAD_DESC_CURRENCY_B 寬度 4 分支
rep('''        elif m == "LOAD_DESC_WORD":
            push(desc_expr(m, ops[0] if ops else None))''',
'''        elif m == "LOAD_DESC_WORD":
            push(desc_expr(m, ops[0] if ops else None))
        elif m == "LOAD_DESC_CURRENCY_B":
            push(desc_expr(m, ops[0] if ops else None), 4)
            stats["load_desc_currency"] += 1''')
# 5) base 形陣列 load/store 併入 LONG_B 分支
rep('elif m in ("LOAD_ARRAY_ELEM_LONG_B", "STORE_ARRAY_ELEM_LONG_B"):',
    'elif m in ("LOAD_ARRAY_ELEM_LONG_B", "STORE_ARRAY_ELEM_LONG_B",\n                   "LOAD_ARRAY_ELEM_VARIANT_BASE",\n                   "STORE_ARRAY_ELEM_SINGLE_BASE"):')
# 6) ASSIGN_*_REF / base 字串元素 / Currency 常數分支（接 MID_ASSIGN 前）
rep('''        elif m == "MID_ASSIGN_STMT_2ARG":''',
'''        elif m in ("ASSIGN_STRING_REF", "ASSIGN_VARIANT_REF"):
            # v30E VB2 dispatch id137/155：堆疊 [value,target_ref]
            _target = pop("assign_ref")
            _val = pop("assign_ref")
            stats["assign_ref"] += 1
            return f"{_target} = {_val}"
        elif m in ("LOAD_ARRAY_ELEM_STRING_BASE",
                   "LOAD_ARRAY_ELEM_CURRENCY_BASE"):
            # v30E VB2：堆疊 [idx,base,fixed_desc]，operand 0
            _desc = pop("array_elem_base_desc")
            _base = pop("array_elem_base")
            _idx = pop("array_idx")
            push(f"{_base}({_idx})",
                 4 if "CURRENCY" in m else 2)
            stats["array_elem_base"] += 1
        elif m == "PUSH_CURRENCY_CONST":
            _v = 0
            for _i, _w in enumerate(ops[:4]):
                _v |= _w << (16 * _i)
            if _v >= 1 << 63:
                _v -= 1 << 64
            push(f"{_v / 10000:g}@", 4)
            stats["push_currency_const"] += 1
        elif m == "MID_ASSIGN_STMT_2ARG":''')

# 7) 殘餘 family 定案（第二批，probe_family2.log）
rep("    0x3248: 'LOAD_DESC_REF_B',\n})",
    "    0x3248: 'LOAD_DESC_REF_B',\n"
    "    0x47F4: 'BOS_LABEL_B', 0x47F9: 'BOS_LABEL_C',\n"
    "    0x021B: 'STORE_ARRAY_ELEM_DEREF_B',\n"
    "    0x0247: 'STORE_ARRAY_ELEM_DEREF_C',\n"
    "    0x2C9F: 'LOAD_LOCAL_ADDR_B',\n"
    "    0x30A3: 'STORE_DESC_DWORD_B',\n"
    "    0x3310: 'IF_ZERO_FPU',\n"
    "    0x535E: 'PRINT_ITEM_GUESS', 0x5364: 'PRINT_ITEM_GUESS',\n})")

open(p,'w',encoding='utf-8').write(s)
print('edits ok')
