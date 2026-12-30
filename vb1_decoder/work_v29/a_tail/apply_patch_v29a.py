#!/usr/bin/env python3
"""v29A Tier B 長尾定案 patch：套用到 pkg_before_decoder.py 副本，
產出 pkg_after_decoder.py。不改主程式。證據見 report.md。
用法：python3 apply_patch_v29a.py [in] [out]"""
import sys

SRC = sys.argv[1] if len(sys.argv) > 1 else "pkg_before_decoder.py"
DST = sys.argv[2] if len(sys.argv) > 2 else "pkg_after_decoder.py"
s = open(SRC, encoding="utf-8").read()

def edit(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f"anchor count {n} != {count}: {old[:80]!r}"
    s = s.replace(old, new)

# --- 1. 定案標籤區塊（插入 vb23_token_semantics 之前，覆寫舊 GUESS 名）---
LABELS = '''
# === 第二十九輪 A（work_v29/a_tail）：Tier B 長尾定案 ===
# 證據：runtime handler 靜態反組譯（dis_handler.py）+ 全語料語境聚類
# （harvest_before.json）。逐項證據與推定標記見 work_v29/a_tail/report.md。
# VB2 0x424E/0x425F 原名 MARK_VARIANT_TEST_B/D：handler ax=0x2B/0x2C、
# cx 表、dx=-1、peek tag 表分派，與 VB3 0x43E8/0x43F9 同構，
# 語境恆為 Case lo To hi 範圍測試（lo 後 DUP_SELECT_C、hi 後
# IF_BRANCH2），正名 CASE_RANGE_VARIANT_HI/LO。
# VB2 0x1A94 / VB3 0x1AAE：lods frame、pop Variant 四字入 frame、
# pop cx/dx/bx/ds、mov si,es:[si] 取目標字、jmp Next 比較尾，
# 即 For Variant 顯式 Step 設定（同 FOR_VARIANT_CODE 堆疊形）；
# VB3 0x1AA6 入口先 push 0/1/0x3F（Step=1）落入同一本體，
# 即 For Variant 隱含 Step（同 FOR_VARIANT 堆疊形）。
VB2_LABELS.update({
    0x0CBD: 'DUP_SELECT_C',       # lods 空目標+continuation，依 tag dup 堆疊 Variant
    0x488C: 'GET_PROP_INT',       # lods prop、pop far obj、vtable 分派、1 字結果槽
    0x0DDC: 'ARG_FRAME_PUSH_B',   # 同 ARG_FRAME_PUSH 0x0DEA，清零變體
    0x35DB: 'TYPE_DESC_64',       # mov ax,0x64 鏈 identity（TYPE_DESC 家族）
    0x1A94: 'FOR_VARIANT_CODE',   # For Variant 顯式 Step（見上）
    0x117A: 'COERCE_VARIANT_INT_C',  # push 型別碼 2 + dispatch helper
    0x424E: 'CASE_RANGE_VARIANT_HI',
    0x425F: 'CASE_RANGE_VARIANT_LO',
})
VB2_OVERRIDE.update({0x1A94: 4})  # [frame,目標]；模擬多讀 BOS 字
VB3_SEMANTICS.update({
    0x7535: ('EXPR', 'INSTR_FN_3ARG（SS prefix 入口，落入 0x7536 InStr 三引數本體）'),
    0x0CBD: ('BRANCH', 'DUP_SELECT_C（lods 空目標+continuation，依 tag dup 堆疊 Variant）'),
    0x4A3A: ('EXPR', 'GET_PROP_INT（lods prop、pop far obj、vtable 分派、1 字結果槽）'),
    0x4D7D: ('LOAD', 'LOAD_ARRAY_ELEM_VARIANT_B（operand=[dim,desc]，索引屬性 Variant 值）'),
    0x4CC1: ('LOAD', 'LOAD_ARRAY_ELEM_OBJECT（operand=[dim,desc]，索引物件 far 參照）'),
    0x0DDC: ('CALL', 'ARG_FRAME_PUSH_B（同 ARG_FRAME_PUSH 0x0DEA，清零變體）'),
    0x0E66: ('EXPR', 'EXPR_MARK_B（mov ax,0x18AB 鏈 identity）'),
    0x1D08: ('LOOP', 'NEXT_LONG_B（lods frame、步進 Long 變數、界限比較分支）'),
    0x1AAE: ('LOOP', 'FOR_VARIANT_CODE（For Variant 顯式 Step）'),
    0x1AA6: ('LOOP', 'FOR_VARIANT（For Variant 隱含 Step=1，push 0/1/0x3F 入口）'),
    0x4BC0: ('EXPR', 'VARIANT_TYPED_COERCE（pop tag 表分派，Variant 轉 typed 值）'),
    0x1168: ('EXPR', 'COERCE_VARIANT_INT_C（push 型別碼 2 + dispatch helper）'),
    0x1170: ('EXPR', 'COERCE_VARIANT_LONG_C（push 型別碼 3 + dispatch helper）'),
    0x1189: ('EXPR', 'COERCE_VARIANT_DOUBLE_C（push 型別碼 5 + dispatch helper）'),
    0x73EF: ('LOAD', 'LOAD_ARRAY_STRING_B（operand=[dim,desc] 字串元素 load，dispatch id19）'),
    0x3BE8: ('EXPR', 'SGN_FN_B（fldz/fcompp 後 push -1/0/1）'),
    0x3496: ('BRANCH', 'IF_ZERO_FPU（fldz/fcompp，=0 跳 operand 目標）'),
    0x43F9: ('BRANCH', 'CASE_RANGE_VARIANT_LO（Case 範圍下限測試，ax=0x2C）'),
    0x43E8: ('BRANCH', 'CASE_RANGE_VARIANT_HI（Case 範圍上限測試，ax=0x2B）'),
})
# operand 長度：0CBD/1AAE/1D08 皆 [operand,continuation/目標] 共 4 bytes
# （模擬只讀 1 字，continuation 字被誤解為下一 token 致 unknown）；
# 3496 [目標] 共 2 bytes。
VB3_OVERRIDE.update({0x0CBD: 4, 0x1AAE: 4, 0x1D08: 4, 0x3496: 2})

'''
edit("\ndef vb23_token_semantics(version, tok):",
     LABELS + "def vb23_token_semantics(version, tok):")

# --- 2. CASE_RANGE 跨 token 狀態 ---
edit('    file_input_no = [None]  # v24A: Input # 檔案號（跨 token 狀態）',
     '    file_input_no = [None]  # v24A: Input # 檔案號（跨 token 狀態）\n'
     '    case_range_lo = [None]  # v29A: Case lo To hi 下限（跨 token 狀態）')

# --- 3. DUP_SELECT_C 加入 dup 分支與三處守衛豁免 ---
edit('"DUP_SELECT", "DUP_SELECT_B"', '"DUP_SELECT", "DUP_SELECT_B", "DUP_SELECT_C"',
     count=4)

# --- 4. 新 step 分支（插在 DUP_SELECT 分支之後）---
NEW_STEP = '''            stats["dup_select"] += 1
        elif m == "GET_PROP_INT":
            # v29A: operand=prop id（&0x1FF），彈 far obj，push 1 字結果
            _obj = pop("prop_get_int")
            push(f"{_obj}.prop_{(ops[0] & 0x1FF) if ops else 0:02x}")
            stats["get_prop_int"] += 1
        elif m == "CASE_RANGE_VARIANT_LO":
            # v29A: Case lo To hi 下限；lo 暫存，堆疊頂換 select_expr
            # 供後續 DUP_SELECT_C dup（真 Select 值在 frame，未還原）
            case_range_lo[0] = pop("case_range_lo")
            push("select_expr", 3)
            stmt_notes.append("Case 範圍測試下限（v29A）")
            stats["case_range_lo"] += 1
        elif m == "CASE_RANGE_VARIANT_HI":
            # v29A: 彈 hi 與 dup 的 select_expr，push 範圍條件
            _hi = pop("case_range_hi")
            pop("case_range_dup")
            _lo = case_range_lo[0] if case_range_lo[0] is not None else "?"
            case_range_lo[0] = None
            push(f"(({_lo} <= select_expr) And (select_expr <= {_hi}))", 1)
            stmt_notes.append("Case 範圍測試（select_expr 身分名，v29A）")
            stats["case_range_hi"] += 1
        elif m == "VARIANT_TYPED_COERCE":
            # v29A: pop tag 表分派把 Variant 轉 typed 值，運算式身分
            # 維持堆疊頂（同 COERCE identity 慣例）
            stats["variant_typed_coerce"] += 1
        elif m == "IF_ZERO_FPU":
            # v29A: FPU 值 =0 跳 operand 目標，否則 fallthrough
            _cond = pop("if_zero_fpu")
            _tgt = ops[0] if ops else None
            stats["if_zero_fpu"] += 1
            return (f"If ({_cond} = 0) Then GoTo @{_tgt:#x}"
                    if _tgt is not None else f"If ({_cond} = 0) Then")
'''
edit('            stats["dup_select"] += 1\n', NEW_STEP)

# --- 5. 既有分支擴充同族新名 ---
edit('        elif m == "SGN_FN":', '        elif m in ("SGN_FN", "SGN_FN_B"):')
edit('        elif m == "NEXT_LONG":', '        elif m in ("NEXT_LONG", "NEXT_LONG_B"):')
edit('        elif m == "LOAD_ARRAY_STRING":',
     '        elif m in ("LOAD_ARRAY_STRING", "LOAD_ARRAY_STRING_B"):')

# --- 6. VB23 totals 補 exec 口徑欄位（與 VB1 對齊：扣除 comment_only）---
edit('''            "pseudo_statements": pseudo_stats["statements"],
            "pseudo_restored": pseudo_stats["restored"],
            "pseudo_partial": pseudo_stats["partial"],''',
     '''            "pseudo_statements": pseudo_stats["statements"],
            "pseudo_restored": pseudo_stats["restored"],
            "pseudo_partial": pseudo_stats["partial"],
            # v29A: exec 口徑（同 VB1：分母扣除 comment_only 敘述；
            # comment_only 恆 partial，故 restored_exec = restored）
            "pseudo_comment_only": pseudo_stats["reason_comment_only"],
            "pseudo_statements_exec":
                pseudo_stats["statements"]
                - pseudo_stats["reason_comment_only"],
            "pseudo_restored_exec": pseudo_stats["restored"],''')

open(DST, "w", encoding="utf-8").write(s)
print(f"patched {SRC} -> {DST} ({len(s)} chars)")
