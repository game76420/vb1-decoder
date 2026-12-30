#!/usr/bin/env python3
"""v29-E 修復套用到 vb1_decoder.py 副本（錨點編輯，可重現）。
證據：VBRUN200/300 handler segment 靜態反組譯（probe_windows*.log、
handler_vb3_dis.txt）+ 盲測敘述上下文（probe_ctx*.log）。"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, "vb1_decoder.py")
s = open(p, encoding="utf-8").read()

def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:60], s.count(old))
    s = s.replace(old, new)

# --- 語意表（插入 v28-E 區塊後、vb23_token_semantics 前）---
rep("\ndef vb23_token_semantics(version, tok):", '''
# --- 第二十九輪 E 新盲測（work_v29/e_blind）：handler 靜態
# 反組譯（VBRUN300 handler segment，probe_windows*.log）---
# CDPROW desync 2 根因：0x363A kind6C00 lods desc+word 共
# operand 4（模擬誤計 2，次字 0x0379 被誤讀 token、段截斷）；
# 0x689F kind6C00 pop ss:[272]、cx=8、dx=68DD jmp 684B
# ARG_FRAME 族 operand 4（同 6877/6881/6895 override 4，
# 模擬誤計 0、段截斷）。兩修後 CDPROW desync 2->0。
# 0x363A DESC_REF_REGISTER：lods->[E3A]、模組 seg->[E3C]、
# lods->[E38] 登記 desc far 參照結構，堆疊無效果 identity；
# 語境 While Not EOF 內 ASSIGN_REF_MODE4 前。
# 0x6C52/0x6C6C LOAD_FIELD_DOUBLE/VARIANT：kind 11 10/11 00
# 入口（WORD 11 04、SINGLE 11 0C、CURRENCY 11 14 同族），
# lods desc、pop base、fldl [bx]／mov tag jmp cs:[2AFF+2tag]
# Variant tag 分派載入（CDPROW unknown 13+21）。
# 0x6D7F/0x6D9B STORE_FIELD_DOUBLE/VARIANT：kind 12 10/12 00，
# fstpl [bx]／jmp 2E2F Variant 存入（unknown 15+13）。
# 0x2DE6 STORE_DESC_RECORD：kind 0C 00，lods desc、
# di=[desc]、bx=[desc-2]、push seg jmp 6DBC 記錄複製
# （同 2FB1 STORE_LOCAL_RECORD 尾；陣列元素位址後 unknown 5）。
# 0x4832 ISNULL_FN／0x483A VARTYPE_FN：kind 2F 01/31 01，
# call 4862（ax=tag、依型別清堆疊）後 dec/cmp1/sbb 得
# tag==1 布林（IsNull）／push ax=tag（VarType）；4841
# VARIANT_BOOL kind 30 01 同族（CDPROW unknown 6）。
# 0x41E0 PUSH_VARIANT_NULL：push 0,push 0,push 1（tag1 Null），
# 語境欄位 Variant 存入 Null（unknown 2）。
# 0x115F STR_CURRENCY_FN：kind AB1C mov ax,6A 後本體，
# call 793F id byte 48（id73，同 1162 本體入口；unknown 1）。
# 0x53D1 DIR_FN：53CC mov ax,14B 後本體 call 793F id byte
# 55（id86，同 53CC 入口；desync 復原區 unknown 1）。
# 0x694F ARG_FRAME_CLEANUP_C：kind 6B00 call 6B35 引數框
# 清理（6942 CLEANUP_B 同族；復原區 unknown 1）。
# 0x6F79 LOCAL_RECORD_CLEANUP：kind 6C00 lods 兩字
# [bp 偏移,desc]，call 6F0B 走 desc 表釋放字串/物件欄位，
# 語境恆程序尾 PROC_CLEANUP 前（unknown 2）。
# 0x3B36 LONG_GE_CMP／0x3B2A LONG_LE_CMP：kind 2C00/2B00
# mov ax,DE/E2 call 3B00 Long 比較 jae／ja 反形（LT 3B1E、
# GT 3B42、EQ 3B51、NE 3B61 同族；DIVSLOTS unknown 4）。
# 0x19FB RND_FN_ARG：sub sp,4、fstps 單精度引數暫存、
# call 792B Rnd helper（19F5 RND_FN 無引數形同 helper；
# Z-SHARE Rnd(1)*x unknown 1）。
# 0x72C3 LOAD_ARRAY_ELEM_ADDR_C：kind 13 00 mov ax,13
# call 7135（lods [dim,desc]、邊界檢查、元素位址）後
# push ds:bx far 位址；0x72D0/0x72EE kind 14 00/14 08
# STORE 形（jmp 2E2F Variant 存入／pop dword 存入，
# 72DB STORE_DESC_WORD_C kind 14 04 同族）。
# 0x76A8 PUSH_IMM16_C：kind 6B00 lods 後 jmp 79F4 push ax
# （DIVSLOTS 記錄複製大小字 unknown 1）。
# Tier B guess（身分未定案明標、不計 restored）：
# 0x7428 DISPATCH_33_GUESS：call 7958 id byte 20（id33）
# stub 本體，語境恆 LOAD_ERR 後（unknown 19，復原區含）。
# 0x0EBC DISPATCH_69_GUESS：call 793F id byte 44（id69）
# stub 本體（0EB9 入口已 guess；CDPROW unknown 11）。
# 0x76AF RECORD_COPY_GUESS：kind 89 00 pop cx/di/es、
# pop si/ds、rep movsw 記錄複製尾（身分未定案）。
# 0x74E1 VARIANT_TABLE_OP_GUESS：mov di,74F6、pop tag、
# jmp cs:[74CD+2tag] Variant 運算表分派（運算身分未定案；
# DIVSLOTS/PDH2JD unknown 2+2）。
# VB2 0x22EE GRAPHICS_COORD_10_G：kind 61 00 mov di,10
# call 2244 座標對槽（22CD/22DA E/F 同族；invoice unknown 1）。
VB2_LABELS.update({0x22EE: 'GRAPHICS_COORD_10_G'})
VB3_OVERRIDE.update({0x363A: 4, 0x689F: 4})
VB3_SEMANTICS.update({
    0x363A: ('RUNTIME', 'DESC_REF_REGISTER（lods desc+word 登記 E38 參照結構）'),
    0x689F: ('CALL', 'ARG_FRAME_CALL_D（pop[272] cx=8 jmp 684B 引數框）'),
    0x6C52: ('LOAD', 'LOAD_FIELD_DOUBLE（kind 11 10，fldl [base+欄位]）'),
    0x6C6C: ('LOAD', 'LOAD_FIELD_VARIANT（kind 11 00，tag 分派載入）'),
    0x6D7F: ('STORE', 'STORE_FIELD_DOUBLE（kind 12 10，fstpl [base+欄位]）'),
    0x6D9B: ('STORE', 'STORE_FIELD_VARIANT（kind 12 00，jmp 2E2F 存入）'),
    0x2DE6: ('STORE', 'STORE_DESC_RECORD（kind 0C 00，記錄複製 jmp 6DBC）'),
    0x4832: ('EXPR', 'ISNULL_FN（call 4862 tag==1 布林）'),
    0x483A: ('EXPR', 'VARTYPE_FN（call 4862 push tag）'),
    0x41E0: ('PUSH', 'PUSH_VARIANT_NULL（push 0,0,1 tag1）'),
    0x115F: ('EXPR', 'STR_CURRENCY_FN（mov ax,6A 本體，id73）'),
    0x53D1: ('EXPR', 'DIR_FN（call 793F id86 本體）'),
    0x694F: ('CALL', 'ARG_FRAME_CLEANUP_C（kind 6B00 call 6B35）'),
    0x6F79: ('RUNTIME', 'LOCAL_RECORD_CLEANUP（desc 表走訪釋放欄位）'),
    0x3B36: ('ARITH', 'LONG_GE_CMP（Long cmp helper jae 形）'),
    0x3B2A: ('ARITH', 'LONG_LE_CMP（Long cmp helper ja 反形）'),
    0x19FB: ('EXPR', 'RND_FN_ARG（fstps 引數 call 792B Rnd）'),
    0x72C3: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_C（kind 13 00 call 7135）'),
    0x72D0: ('STORE', 'STORE_ARRAY_ELEM_VARIANT_C（kind 14 00 call 7135）'),
    0x72EE: ('STORE', 'STORE_ARRAY_ELEM_DWORD_C（kind 14 08 call 7135）'),
    0x76A8: ('PUSH', 'PUSH_IMM16_C（kind 6B00 lods push ax）'),
    0x7428: ('RUNTIME', 'DISPATCH_33_GUESS（id33 stub 本體，Tier B）'),
    0x0EBC: ('RUNTIME', 'DISPATCH_69_GUESS（id69 stub 本體，Tier B）'),
    0x76AF: ('STORE', 'RECORD_COPY_GUESS（rep movsw 記錄複製，Tier B）'),
    0x74E1: ('EXPR', 'VARIANT_TABLE_OP_GUESS（tag 表分派，Tier B）'),
})

def vb23_token_semantics(version, tok):''')

# --- 渲染：identity 前綴 ---
rep('''                         "END_STMT", "BOS", "PRECISION_",''',
    '''                         "END_STMT", "BOS", "PRECISION_",
                         "LOCAL_RECORD_CLEANUP", "DESC_REF_REGISTER",''')

# --- 渲染：graphics coord 集合 ---
rep('''_VB23_GRAPHICS_COORD.update({"GRAPHICS_COORD_32_F", "GRAPHICS_COORD_32_G",
                             "GRAPHICS_COORD_32_H"})  # di=0x32 座標對槽''',
    '''_VB23_GRAPHICS_COORD.update({"GRAPHICS_COORD_32_F", "GRAPHICS_COORD_32_G",
                             "GRAPHICS_COORD_32_H"})  # di=0x32 座標對槽
_VB23_GRAPHICS_COORD.update({"GRAPHICS_COORD_10_G"})  # v29E di=0x10 座標對槽''')

# --- 渲染：PUSH_IMM16_C ---
rep('        if m == "PUSH_IMM16":',
    '        if m in ("PUSH_IMM16", "PUSH_IMM16_C"):')

# --- 渲染：Rnd 引數形 / Null / IsNull ---
rep('''        elif m == "RND_FN":
            push("Rnd()", 2)
            stats["rnd_fn"] += 1''',
    '''        elif m == "RND_FN":
            push("Rnd()", 2)
            stats["rnd_fn"] += 1
        elif m == "RND_FN_ARG":
            push(f"Rnd({pop('rnd_arg')})", 2)
            stats["rnd_fn"] += 1
        elif m == "PUSH_VARIANT_NULL":
            push("Null", 3)
        elif m == "ISNULL_FN":
            push(f"IsNull({pop('isnull')})")''')

# --- 渲染：7135 陣列元素位址 load/store（堆疊 [.., val?, idx.., base]）---
rep('        # --- 陣列存取（非呼叫；operand=[維度, 描述子]）---',
    '''        elif m in ("LOAD_ARRAY_ELEM_ADDR_C",
                   "STORE_ARRAY_ELEM_VARIANT_C",
                   "STORE_ARRAY_ELEM_DWORD_C"):
            # v29E kind13/14 call 7135：operand=[dim,desc]，
            # 堆疊頂 base farref、其下索引、store 值在索引下
            _dim = ops[0] if ops and ops[0] <= 8 else 1
            _base = pop("array_elem_base")
            _idx = [pop("array_idx") for _ in range(_dim)]
            _elem = (f"{desc_expr('ARRAY', ops[1] if len(ops) > 1 else None)}"
                     f"({', '.join(reversed(_idx))})")
            if m.startswith("LOAD"):
                push(_elem, 2)
            else:
                return f"{_elem} = {pop('array_val')}"
            stats["array_elem_addr_c"] += 1
        # --- 陣列存取（非呼叫；operand=[維度, 描述子]）---''')

# --- 渲染：Tier B guess 堆疊模型 ---
rep('''            elif m.startswith("DISPATCH_"):''',
    '''            elif m == "RECORD_COPY_GUESS":
                _sz = pop("record_copy_size")
                _dst = pop("record_copy_dst")
                _src = pop("record_copy_src")
                return f"{_dst} = {_src}"
            elif m == "VARIANT_TABLE_OP_GUESS":
                push(f"variant_op({pop('variant_table_op')})", 3)
            elif m.startswith("DISPATCH_"):''')

open(p, "w", encoding="utf-8").write(s)
print("edits applied")
