#!/usr/bin/env python3
"""v34-D 錨點編輯：backup_v33_decoder.py -> vb1_decoder.py（可重現）。"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "backup_v33_decoder.py"), encoding="utf-8").read()

BLOCK = '''
# 第三十四輪 D 新盲測（work_v34/d_blind，handler 證據見 report.md）：
# VB3 kind0E 索引屬性入口 0x4DC4/0x4DA0/0x4D69（entry kind
# word 000E，lods dim/desc 解析物件元素 push far，operand
# [dim,desc]，堆疊只彈索引同 4D51 descriptor-obj 形；
# WEBMANIA ctl(i).Prop=字串 x576、netnote x43、WEBMANIA
# desc("key") x7）；kind0E/0F 區域陣列 0x05D2/0x055B load、
# 0x0624 store（lods dim->cx/desc->bx、mov di,[bx]、lds
# [bp+di]、cmp cl,[bx+4] 型別檢查 je 尾，同 05E6/0638
# LOAD_ARRAY_ELEM_VARIANT 入口形；ESUNITS 二維陣列）；
# 0x0AE4/0x0AE9 LBound（push 1/ax=BE call 6E58，與 UBound
# 0AEF/0AF4 push1/ax=DB call 6E4D 成對，ESUNITS LBound/
# UBound 並列語境，原 DISPATCH_16_GUESS 升級）；Str$ 型別
# stub 0x0EB9 id69 Integer/0x0F25 id70 Long/0x0F94 id71
# Single（mov ax,006A call 793F id byte+1，id71 本體 0F97
# STR_SINGLE_FN、id72 0FCA Double、id73 Currency 同族；
# WEBMANIA "cmdCustom("&Str$(i)&")" 語境，原
# DISPATCH_69_GUESS 升級）；0x6CAF kind13 陣列位址入口
# （mov ax,0013/0413，operand [0x8000,desc] 同 077A
# LOAD_ARRAY_ELEM_ADDR_B 形，ESUNITS LBound/UBound 前）；
# 0x505F 區域物件釋放（lods desc add bp,bx call 507C 型別
# 表走訪釋放，WEBMANIA LOCAL_RELEASE 串列尾）。
VB3_SEMANTICS.update({
    0x4DC4: ('EXPR', 'GET_PROP_IDX_D（kind0E 本地索引屬性參照，operand=[dim,desc]）'),
    0x4DA0: ('EXPR', 'GET_PROP_IDX_D（kind0E 全域索引屬性參照，operand=[dim,desc]）'),
    0x4D69: ('EXPR', 'GET_PROP_IDX_D（kind0E 本地索引屬性參照，operand=[dim,desc]）'),
    0x05D2: ('LOAD', 'LOAD_ARRAY_ELEM_VARIANT（kind0E 區域陣列 Variant 元素 load）'),
    0x055B: ('LOAD', 'LOAD_ARRAY_ELEM_VARIANT（kind0E 區域陣列 Variant 元素 load）'),
    0x0624: ('STORE', 'STORE_ARRAY_ELEM_VARIANT（kind0F 區域陣列 Variant 元素 store）'),
    0x0AE4: ('EXPR', 'LBOUND_FN（push 1 維度 dispatch LBound）'),
    0x0AE9: ('EXPR', 'LBOUND_FN_DIM（LBound 帶維度本體）'),
    0x0EB9: ('STRING', 'STR_FN（dispatch id69 Str$ Integer）'),
    0x0EBC: ('STRING', 'STR_FN（dispatch id69 Str$ Integer 本體）'),
    0x0F25: ('STRING', 'STR_LONG_FN（dispatch id70 Str$ Long）'),
    0x0F94: ('STRING', 'STR_SINGLE_FN（dispatch id71 Str$ Single 入口）'),
    0x6CAF: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（kind13 陣列元素位址，operand=[0x8000,desc]）'),
    0x505F: ('RUNTIME', 'LOCAL_CLEANUP_OBJ_C（lods desc 區域物件釋放）'),
})
# VB2：kind0E/0F 區域陣列 0x03F9 load（同 VB3 03F9
# LOAD_ARRAY_ELEM_VARIANT_B 位元組形）、0x0682/0x021E/
# 0x0455 store；0x3C37 字串相等（mov ax,0026 call 3BCD
# je 3C7E dec ax/push，Select Case 字串相等語境）；
# 0x3392 真跳分支（kind46 入口 pop cx jcxz skip operand，
# 非零 mov si,es:[si] 跳標籤，POVCAD FCMP_LT 後）；
# Print stub 表 0x5372/0x533D Single（ax85/83 fstps 落入
# 同尾，POVCAD Print # 單精度項目）、0x5344 Double
# （ax6E 落入 5382 fstpl 尾）、0x5352 Long（al6D 同 VB3
# 6039）；0x1AC8 FOR_SINGLE_SETUP（fld1/ax3F lods frame
# fstps，operand 6->4，第三字原誤讀 BOS token）；
# 0x1D8C/0x1D8F NEXT_SINGLE（kind4E 入口/code，lods frame
# fstp/fadds 尾，WMORTPRO For Single 迴圈）。
VB2_OVERRIDE.update({0x1AC8: 4})
VB2_LABELS.update({
    0x03F9: 'LOAD_ARRAY_ELEM_VARIANT_B',
    0x0682: 'STORE_ARRAY_ELEM_VARIANT',
    0x021E: 'STORE_ARRAY_ELEM_VARIANT',
    0x0455: 'STORE_ARRAY_ELEM_VARIANT',
    0x3C37: 'STR_EQ',
    0x3392: 'IF_TRUE_BRANCH',
    0x5372: 'PRINT_ITEM_SINGLE',
    0x533D: 'PRINT_ITEM_SINGLE',
    0x5344: 'PRINT_ITEM_DOUBLE',
    0x5352: 'PRINT_ITEM_LONG_B',
    0x1AC8: 'FOR_SINGLE_SETUP',
    0x1D8C: 'NEXT_SINGLE',
    0x1D8F: 'NEXT_SINGLE',
})

'''
anchor = "\ndef vb23_token_semantics(version, tok):"
assert src.count(anchor) == 1
src = src.replace(anchor, BLOCK + "def vb23_token_semantics(version, tok):")

# GET_PROP_IDX_D descriptor-obj 形擴充新入口
old = """            if (version == 2 and tok == 0x4B7A) or \\
                    (version == 3 and tok == 0x4D51):"""
new = """            if (version == 2 and tok == 0x4B7A) or \\
                    (version == 3 and tok in (0x4D51, 0x4DC4,
                                              0x4DA0, 0x4D69)):"""
assert src.count(old) == 1
src = src.replace(old, new)

# LBound 渲染（UBound 旁）
old = """        elif m == "UBOUND_FN_DIM":
            _dim = pop("ubound_dim")
            _arr = pop("ubound")
            push(f"UBound({_arr}, {_dim})")
            stats["ubound_fn"] += 1"""
new = old + """
        elif m == "LBOUND_FN":
            _arr = pop("lbound")
            push(f"LBound({_arr})")
            stats["lbound_fn"] += 1
        elif m == "LBOUND_FN_DIM":
            _dim = pop("lbound_dim")
            _arr = pop("lbound")
            push(f"LBound({_arr}, {_dim})")
            stats["lbound_fn"] += 1"""
assert src.count(old) == 1
src = src.replace(old, new)

# IF_TRUE_BRANCH 渲染（IF_FALSE 旁）
old = """        elif m.startswith(("IF_FALSE", "IF_BRANCH", "CASE_BRANCH",
                           "BRANCH_TYPED")):
            cond = pop("if_cond")
            tgt = ops[-1] if ops else None
            return (f"If ({cond}) = False Then GoTo @{tgt:#x}"
                    if tgt is not None else "If ... Then")"""
new = """        elif m == "IF_TRUE_BRANCH":
            cond = pop("if_cond")
            tgt = ops[-1] if ops else None
            return (f"If ({cond}) Then GoTo @{tgt:#x}"
                    if tgt is not None else "If ... Then")
""" + old
assert src.count(old) == 1
src = src.replace(old, new)

open(os.path.join(HERE, "vb1_decoder.py"), "w", encoding="utf-8").write(src)
print("edits ok", len(src))
