#!/usr/bin/env python3
"""v30 A 路 patch:套用到 pkg_before 副本產出 pkg_after(edit pairs 斷言 count)。
證據見 report.md。樣本/runtime 只靜態分析。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "pkg_before_decoder.py"), encoding="utf-8").read()

EDITS = []

# 1. 定案標籤區塊:插在 vb23_token_semantics 前(後插入者覆寫同 token,
#    整合時注意與其他路同位置順序)
EDITS.append((
""")

def vb23_token_semantics(version, tok):""",
""")

# --- 第三十輪 A 路:敘述長尾定案(work_v30/a_tail/report.md)---
# VB3 0x3180/0x317D:kind 0x0B LOAD 入口鏈,handler lods desc 後
# push [bx+2]/push [bx] far ptr,無 pop;舊標 STORE_GLOBAL_VARIANT
# 誤名致 step pop+渲染指派,是 underflow:call_arg/store 最大宗根因
# (Declare byref buffer 註冊)。更名 LOAD_GLOBAL_VARIANT_REF。
# 0x7210 kind13 call 7130/7135、0x72DB kind14 04 call 7135:同
# 72C3/72D0/72EE 陣列元素 C 家族(operand=[dim,desc],堆疊頂
# base farref、其下索引、store 值在索引下),舊標 LOAD_DESC_
# DWORD_B/STORE_DESC_WORD_C 模型只 pop farref 致 expr_operand_lost。
# 0x3D1D:fildll [bx]/fildll [bx+8]/fmulp/fdivs 10000/fistpll,
# Currency 乘法(兩 8B 運算元)。
VB3_SEMANTICS.update({
    0x3180: ('LOAD', 'LOAD_GLOBAL_VARIANT_REF（kind 0B lods desc push far ptr,舊標 STORE 誤名更正）'),
    0x317D: ('LOAD', 'LOAD_GLOBAL_VARIANT_REF（kind 0B 入口鏈 ax=000B 收斂 3180）'),
    0x7210: ('LOAD', 'LOAD_ARRAY_ELEM_DWORD_C（kind 13 call 7135 陣列元素 dword）'),
    0x72DB: ('STORE', 'STORE_ARRAY_ELEM_WORD_C（kind 14 04 call 7135 陣列元素 word）'),
    0x3D1D: ('ARITH', 'CURRENCY_MUL（fildll x2 fmulp fdivs 10000 fistpll）'),
    0x11BB: ('TYPE', 'TAG_STRING_B（push 8 Variant 字串 tag,鄰 8008/8009 型別 tag 家族;舊標 PUSH_8）'),
})
# oplen:0x6AE2 handler 連呼叫 6B35+6B53 兩 lods helper=2 operand
# (第二字 0/1/2 被誤讀 unknown 72);0x34E5 IF_FALSE_LONG_B 假跳
# 目標字(mov si,es:[si]/add si,2);0x3708 FILE_INPUT_VAR_E
# inc si x2 跳 operand;0x2A36 FAR_STUB inc si x2 跳 operand
# (0x4000)。
VB3_OVERRIDE.update({0x6AE2: 4, 0x34E5: 2, 0x3708: 2, 0x2A36: 2})
# VB2 0x3248:lods desc,push ds/push bx/push [bx-2] Declare 引數
# 參照(字串 buffer byref),堆疊運算式身分維持,identity。
VB2_LABELS.update({0x3248: 'ARG_FRAME_REF_B'})
# dispatch 身分(語境+handler,推定明標於渲染註記):
# id75 push1 dispatch variant double,語境恆 Format$(x,日期格式)/
# 與 CVDate 比較相減,與 id61 Now/Time 對照 -> Date。
# id33 語境恆 LOAD_ERR 後 -> Error$(Err)。
# VB2 0x6B1E:兩字串+模式 0/1 -> int,handler pop 比較 mov ax,1
# -> StrComp。VB3 0x362B:pop 檔案號 push Long,Seek #1,(x+4)/
# While x<LOF 語境 -> Seek 函數。VB2 0x3021:lods desc,pop tag,
# xchg 值入 desc 指向 frame 槽 -> Variant desc 指派。
VB3_SEMANTICS.update({
    0x5289: ('CALL', 'DATE_FN（dispatch id75 日期 variant,推定）'),
    0x7428: ('CALL', 'ERROR_STR_FN（dispatch id33,LOAD_ERR 語境,推定）'),
    0x362B: ('CALL', 'SEEK_FN（pop 檔案號 push Long 位置,推定）'),
})
VB2_LABELS.update({0x4FBF: 'DATE_FN', 0x66EC: 'ERROR_STR_FN',
                   0x6B1E: 'STRCOMP_FN', 0x3021: 'STORE_DESC_VARIANT_SWAP'})

def vb23_token_semantics(version, tok):"""))

# 2. GET_PROP_IDX_D 單 operand:堆疊僅物件 farref,operand=控制項,
#    無索引(控制項非陣列/預設屬性);舊模型 dim=1 多彈索引 underflow
EDITS.append((
"""        elif m == "GET_PROP_IDX_D":
            dim = ops[0] if len(ops) > 1 and 1 <= ops[0] <= 4 else 1
            operand = ops[1] if len(ops) > 1 else (ops[0] if ops else None)
            if operand is not None and 0x8000 <= operand < 0x9000:
                pop("prop_idx_obj")
            idx = [pop("prop_idx") for _ in range(dim)]
            push(f"{desc_expr(m, operand)}({', '.join(reversed(idx))})", 2)
            stats["prop_idx_modelled"] += 1""",
"""        elif m == "GET_PROP_IDX_D":
            if len(ops) == 1 and 0x8000 <= ops[0] < 0x9000:
                # v30A:單 operand=控制項索引,堆疊僅物件 farref
                # (LOAD_GLOBAL_STRING 前綴恆定),無索引可彈;
                # 渲染控制項身分名(預設屬性),不呈 ctl_N(?)
                pop("prop_idx_obj")
                push(desc_expr(m, ops[0]), 2)
                stats["prop_idx_modelled"] += 1
                return None
            dim = ops[0] if len(ops) > 1 and 1 <= ops[0] <= 4 else 1
            operand = ops[1] if len(ops) > 1 else (ops[0] if ops else None)
            if operand is not None and 0x8000 <= operand < 0x9000:
                pop("prop_idx_obj")
            idx = [pop("prop_idx") for _ in range(dim)]
            push(f"{desc_expr(m, operand)}({', '.join(reversed(idx))})", 2)
            stats["prop_idx_modelled"] += 1"""))

# 3. Circle 顏色省略:無 GFX_COLOR_SET 即源碼未給 color,
#    渲染省略(有 start/end 時留空槽),不呈 ?
EDITS.append((
"""            extra = (gfx or {}).get("extra", [])
            gfx = gfx_stack.pop() if gfx_stack else None
            stats["circle_stmt"] += 1
            _tail = (", " + ", ".join(extra)) if extra else ""
            return f"{obj}.Circle ({coords}), {radius}, {color}{_tail}\"""",
"""            extra = (gfx or {}).get("extra", [])
            gfx = gfx_stack.pop() if gfx_stack else None
            stats["circle_stmt"] += 1
            if color == "?":
                # v30A:未給顏色(無 GFX_COLOR_SET)為 VB 語法省略,
                # 非占位遺失;有 start/end 時留空槽
                _tail = (", , " + ", ".join(extra)) if extra else ""
                return f"{obj}.Circle ({coords}), {radius}{_tail}"
            _tail = (", " + ", ".join(extra)) if extra else ""
            return f"{obj}.Circle ({coords}), {radius}, {color}{_tail}\""""))

# 4. CALL_METHOD:供給引數數 ops[4] 為界,引數區含 frame_space
#    填充時不得多彈物件(digit_method_receiver_lost 根因:
#    引數寬度低估+填充致彈到物件、obj 誤呈 PUSH_0)
EDITS.append((
"""            arg_words = ops[1] // 2
            entries, got = [], 0
            while got < arg_words:
                if not stack:
                    reasons["underflow:method_arg"] += 1
                    break
                w = widths[-1] if widths else 1
                entries.append(pop_expr())
                got += max(1, w)""",
"""            arg_words = ops[1] // 2
            entries, got = [], 0
            while got < arg_words:
                if not stack:
                    reasons["underflow:method_arg"] += 1
                    break
                # v30A:已彈滿供給引數數(非 frame_space)即停,
                # 引數區剩餘為填充,不得彈物件
                if ops[4] and sum(1 for e in entries
                                  if e != "frame_space") >= ops[4] \
                        and stack[-1] != "frame_space" \
                        and len(stack) >= 2 and stack[-2] == "0":
                    # 堆疊頂為物件(其下 PUSH_0 return 槽)才停;
                    # 其下非 0 者為真引數(AddItem item+index 形,
                    # ops[4]=1 但供給 2 引數),續彈(Cloner 退步修正)
                    break
                w = widths[-1] if widths else 1
                entries.append(pop_expr())
                got += max(1, w)"""))

# 5. kind13/14 C 家族分支擴充 7210/72DB
EDITS.append((
"""        elif m in ("LOAD_ARRAY_ELEM_ADDR_C",
                   "STORE_ARRAY_ELEM_VARIANT_C",
                   "STORE_ARRAY_ELEM_DWORD_C"):""",
"""        elif m in ("LOAD_ARRAY_ELEM_ADDR_C", "LOAD_ARRAY_ELEM_DWORD_C",
                   "STORE_ARRAY_ELEM_VARIANT_C", "STORE_ARRAY_ELEM_WORD_C",
                   "STORE_ARRAY_ELEM_DWORD_C"):"""))

# 6. SET_PROP_IDX_D prop-id 形:operand=[1,0xC000+prop],堆疊
#    [value, 0/tag, obj];舊模型彈 obj 當索引、0 當值
EDITS.append((
"""        elif m == "SET_PROP_IDX_D":
            # operand=[dim,desc]；堆疊 [.., value, index]（PIM/Calendar
            # 語境：值先入、索引 tagged 後入，敘述尾 vtable+0xC 設定）
            idx = pop("set_prop_idx")
            val = pop("set_prop_idx_val")
            stats["set_prop_idx"] += 1
            return f"{desc_expr(m, ops[1] if len(ops) > 1 else None)}({idx}) = {val}\"""",
"""        elif m == "SET_PROP_IDX_D":
            if len(ops) > 1 and 0xC000 <= ops[1] < 0xD000:
                # v30A:prop-id 形堆疊 [value, 0/tag, obj]
                _obj = pop("set_prop_idx_obj")
                pop("set_prop_idx_tag")
                _val = pop("set_prop_idx_val")
                stats["set_prop_idx"] += 1
                return f"{_obj}.prop_{ops[1] - 0xC000:02x} = {_val}"
            # operand=[dim,desc]；堆疊 [.., value, index]（PIM/Calendar
            # 語境：值先入、索引 tagged 後入，敘述尾 vtable+0xC 設定）
            idx = pop("set_prop_idx")
            val = pop("set_prop_idx_val")
            stats["set_prop_idx"] += 1
            return f"{desc_expr(m, ops[1] if len(ops) > 1 else None)}({idx}) = {val}\""""))

# 7. CURRENCY_MUL binop 寬度 4
EDITS.append((
"""_VB23_BINOPS.update({"CURRENCY_EQ_CMP": "=", "CURRENCY_NE_CMP": "<>",""",
"""_VB23_BINOPS.update({"CURRENCY_MUL": "*",
                     "CURRENCY_EQ_CMP": "=", "CURRENCY_NE_CMP": "<>","""))

EDITS.append(('        elif m == "ERROR_STR_CURRENT_FN":', '        elif m == "DATE_FN":\n            push("Date()", 3)\n            stats["date_fn"] += 1\n            _note = "dispatch id75 Date 推定"\n            if _note not in stmt_notes:\n                stmt_notes.append(_note)\n        elif m == "SEEK_FN":\n            push(f"Seek({pop(\'seek_fn\')})", 2)\n            stats["seek_fn"] += 1\n        elif m == "STRCOMP_FN":\n            _mode = pop("strcomp")\n            _s2 = pop("strcomp")\n            push(f"StrComp({pop(\'strcomp\')}, {_s2}, {_mode})")\n            stats["strcomp_fn"] += 1\n        elif m == "STORE_DESC_VARIANT_SWAP":\n            _val = pop("desc_variant_swap")\n            stats["desc_variant_swap"] += 1\n            return f"{desc_expr(m, ops[0] if ops else None)} = {_val}"\n        elif m == "ERROR_STR_CURRENT_FN":'))

for old, new in EDITS:
    n = src.count(old)
    assert n == 1, f"anchor count {n}: {old[:80]!r}"
    src = src.replace(old, new)
open(os.path.join(HERE, "pkg_after_decoder.py"), "w", encoding="utf-8").write(src)
print("patched", len(EDITS), "edits")
