#!/usr/bin/env python3
"""v31-E 盲測修法：錨點編輯 vb1_decoder.py 副本（基線 backup_v30_decoder.py）。
證據：VBRUN200/300 handler 靜態反組譯 + 盲測語境（probe_*.log）。"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, "vb1_decoder.py")
src = open(p, encoding="utf-8").read()

def rep(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

# --- token 語意表（接在 v30-E VB3 update 之後） ---
rep("""    0x384C: ('PUSH', 'PUSH_CURRENCY_CONST（kind 0701 lods 四字）'),
})
""",
"""    0x384C: ('PUSH', 'PUSH_CURRENCY_CONST（kind 0701 lods 四字）'),
})

# 第三十一輪 E 新盲測（work_v31/e_blind，handler 證據見 report.md）：
# VB3 0x4D29 具名屬性設定（lods dim/desc、call 4EF4 建引數框、
# 4C1F ax=0C SET_PROP dispatch；堆疊 [value, name_string]，
# PLANNER "vcpText" 等）；0x499E EXPR_MARK_OP 三 operand word
# identity（inc si 跳 6B）；0x04E3 陣列元素位址 local 形
# （jmp 04C9 push dx/bx，同 VB2 同址定案）；0x0546 陣列 String
# 元素 load（jmp 052C dispatch 字串，同 VB2 同址定案）；
# 0x5291 Time()（push 0 與 DATE_FN 0x5289 push 1 同 dispatch
# 本體 528B，Format$ "h:mm" 語境）；0x2CB2/2CB5/2CBB
# LOAD_DESC_C kind 鏈入口（0B10/0B1C/0B04 收斂 2CC4 本體）；
# 0x52C7 InputBox xpos/ypos 形（xor ax push 0 入 52DD 本體，
# 短形 52D8 push -1x3）；0x0D9B Select 值清理（add sp,4x2，
# 同 VB2 同址定案）；0x3770 純 NEXT identity（kind 鏈尾）；
# 0x3AA0 Long Not（not 堆疊頂兩 word）；0x30FC desc Single
# store（fstps [desc far ptr]）；0x0638 原誤標 LOAD 更正
# STORE（kind 0F00，ZBWIN VB2 同址同形語境證實）。
VB3_SEMANTICS.update({
    0x4D29: ('STORE', 'SET_PROP_NAME_B（具名屬性設定，ax=0C dispatch）'),
    0x499E: ('MARK', 'EXPR_MARK_OP_B（inc si 跳 3 operand word，identity）'),
    0x04E3: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（operand=[dim,desc] local 形）'),
    0x0546: ('LOAD', 'LOAD_ARRAY_STRING（operand=[dim,desc] String 元素）'),
    0x5291: ('CALL', 'TIME_FN（push 0 同 DATE_FN dispatch 本體）'),
    0x2CB2: ('LOAD', 'LOAD_DESC_C（kind 0B10 鏈入口收斂 2CC4）'),
    0x2CB5: ('LOAD', 'LOAD_DESC_C（kind 0B1C 鏈入口收斂 2CC4）'),
    0x2CBB: ('LOAD', 'LOAD_DESC_C（kind 0B04 鏈入口收斂 2CC4）'),
    0x52C7: ('RUNTIME', 'INPUTBOX_FN_XY（InputBox xpos/ypos 形）'),
    0x0D9B: ('MARK', 'MARK_ARRAY_CLEANUP_C（Select 值清理 add sp,8）'),
    0x3770: ('MARK', 'MARK_NEXT_B（純 NEXT identity，kind 鏈尾）'),
    0x3AA0: ('ARITH', 'NOT_LONG（not 堆疊頂 Long 兩 word）'),
    0x30FC: ('STORE', 'STORE_DESC_SINGLE（fstps [desc far ptr]）'),
    0x0638: ('STORE', 'STORE_ARRAY_ELEM_VARIANT_B（kind 0F00，原誤標 LOAD）'),
})
# VB2：0x67B2/67BA Hex$（dispatch id184，HEXVIEW "000000"&
# Right$(Hex$(x),6) 語境）；0x38A1/0E6F 純 NEXT identity；
# 0x3902 Abs(Long)（pop dx/ax neg 形）；0x3878 Integer And
# （pop ax and [sp]）；0x106F Variant 型別分派表（jmp cs 表，
# 同 1062 VARIANT_DISPATCH）；0x05E6 Variant 元素 load local
# 形（kind 0E00）；0x0638 Variant 元素 store local 形
# （kind 0F00）；0x19CF Erl（push 0+push [DF2] Long，同 VB3
# 19E9 LOAD_ERL 形）；0x693A String$ Variant 引數形
# （pop tag 檢查後 dispatch，STRING_FN_CODE/STR 入口前）。
VB2_LABELS.update({
    0x67B2: 'HEX_FN', 0x67BA: 'HEX_FN',
    0x38A1: 'MARK_NEXT_B', 0x0E6F: 'MARK_NEXT_C',
    0x3902: 'ABS_LONG', 0x3878: 'AND_INT',
    0x106F: 'VARIANT_DISPATCH',
    0x05E6: 'LOAD_ARRAY_ELEM_VARIANT',
    0x0638: 'STORE_ARRAY_ELEM_VARIANT_B',
    0x19CF: 'LOAD_ERL',
    0x693A: 'STRING_FN_VARIANT',
})
""")

# --- 渲染分支 ---
rep("""        elif m in ("STRING_FN_CODE", "STRING_FN_STR"):""",
    """        elif m in ("STRING_FN_CODE", "STRING_FN_STR",
                   "STRING_FN_VARIANT"):""")

rep("""        elif m == "INPUTBOX_FN":
            # 堆疊槽（HANGEM 語境）：回傳槽 0、prompt、title、
            # default（或 -1 sentinel 省略）依序入堆疊
            default, title, prompt, _ret = (
                pop("inputbox"), pop("inputbox"), pop("inputbox"),
                pop("inputbox"))
            push(f"InputBox({prompt}, {title}, {default})", 2)""",
    """        elif m == "INPUTBOX_FN":
            # 堆疊槽（HANGEM 語境）：回傳槽 0、prompt、title、
            # default（或 -1 sentinel 省略）依序入堆疊
            default, title, prompt, _ret = (
                pop("inputbox"), pop("inputbox"), pop("inputbox"),
                pop("inputbox"))
            push(f"InputBox({prompt}, {title}, {default})", 2)
        elif m == "INPUTBOX_FN_XY":
            # v31E VB3 0x52C7：堆疊 回傳槽、default、prompt、
            # title、xpos、ypos（handler 補 push 0 sentinel）
            _y, _x, title, prompt, default, _ret = (
                pop("inputbox_xy"), pop("inputbox_xy"),
                pop("inputbox_xy"), pop("inputbox_xy"),
                pop("inputbox_xy"), pop("inputbox_xy"))
            push(f"InputBox({prompt}, {title}, {default}, "
                 f"{_x}, {_y})", 2)
            stats["inputbox_xy"] += 1
        elif m == "SET_PROP_NAME_B":
            # v31E VB3 0x4D29：堆疊 [value, name]，operand
            # [dim, desc]；具名屬性設定 desc.name = value
            _name = pop("set_prop_name")
            _val = pop("set_prop_name_val")
            if len(_name) >= 2 and _name[0] == '"' \\
                    and _name[-1] == '"':
                _name = _name[1:-1]
            stats["set_prop_name"] += 1
            return (f"{desc_expr(m, ops[1] if len(ops) > 1 else None)}"
                    f".{_name} = {_val}")
        elif m == "HEX_FN":
            push(f"Hex$({pop('hex_fn')})", 2)
            stats["hex_fn"] += 1""")

rep("""        elif m == "DATE_FN":
            push("Date()", 3)
            stats["date_fn"] += 1
            _note = "dispatch id75 Date 推定"
            if _note not in stmt_notes:
                stmt_notes.append(_note)""",
    """        elif m == "DATE_FN":
            push("Date()", 3)
            stats["date_fn"] += 1
            _note = "dispatch id75 Date 推定"
            if _note not in stmt_notes:
                stmt_notes.append(_note)
        elif m == "TIME_FN":
            # v31E：push 0 與 DATE_FN push 1 同 dispatch 本體，
            # Format$ "h:mm" 語境證實 Time()
            push("Time()", 3)
            stats["time_fn"] += 1""")

rep("""        elif m == "NOT_INT":
            push(f"(Not {pop('not')})")""",
    """        elif m == "NOT_INT":
            push(f"(Not {pop('not')})")
        elif m == "NOT_LONG":
            push(f"(Not {pop('not_long')})", 2)
            stats["not_long"] += 1""")

open(p, "w", encoding="utf-8").write(src)
print("edits applied")
