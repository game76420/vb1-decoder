#!/usr/bin/env python3
"""第八輪整合：Tier A 證實 token 標籤 + 偽 Basic 渲染修正。
證據 work_v8/handlers/report.md（handler 反組譯+dispatch id）、
work_v8/structure/report.md（SET_PROP operand 丟棄真錯誤）。"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, "vb1_decoder.py")
s = open(p, encoding="utf-8").read()

def rep(old, new, n=1):
    global s
    assert s.count(old) >= n, old[:80]
    s = s.replace(old, new, n)

# 1) Tier A 標籤表（VB2 family/unknown/explicit -> 精確；VB3 unknown/explicit）
rep("VB3_SEMANTICS.update(VB3_SEMANTICS_EXTRA)",
"""VB3_SEMANTICS.update(VB3_SEMANTICS_EXTRA)
# 第八輪 Tier A（handler 證實，work_v8/handlers/report.md）：
# runtime dispatch id 系統定案 &/Chr$/Mid$；Variant 運算子表定案；
# 參照載入族/For Integer/Single 常數與運算/比較方向修正。
VB2_LABELS.update({
    0x3BC1: 'STR_CONCAT', 0x678D: 'CHR_FN', 0x2A87: 'LOAD_GLOBAL_VARIANT_C',
    0x2A81: 'LOAD_GLOBAL_VARIANT_D', 0x360B: 'PUSH_SINGLE_1',
    0x39E8: 'FADD_SINGLE', 0x0729: 'LOAD_ARRAY_ELEM_E',
    0x007B: 'LOAD_ARRAY_ELEM_F', 0x0055: 'LOAD_ARRAY_ELEM_G',
    0x0D09: 'IF_BRANCH_DUP', 0x0DA1: 'STACK_CLEANUP2',
    0x3659: 'PUSH_0', 0x3856: 'NOT_INT', 0x321B: 'LOAD_GLOBAL_ADDR_C',
    0x3164: 'LOAD_GLOBAL_VALUE', 0x3820: 'CMP_GE2_INT',
    0x0F1C: 'PUSH_TYPE_8003', 0x3F56: 'VARIANT_ADD',
    0x3FD0: 'VARIANT_SUB',
})
VB3_SEMANTICS.update({
    0x3D47: ('STRING', 'STR_CONCAT（字串串接 &，dispatch id32 證實）'),
    0x74C9: ('STRING', 'CHR_FN（Chr$，dispatch id6 證實）'),
    0x75BC: ('STRING', 'MID_FN（Mid$，dispatch id10 證實）'),
    0x4CA8: ('LOAD', 'LOAD_PROP_REF（物件/屬性參照載入 operand[1,desc]）'),
    0x4EB0: ('LOAD', 'GET_PROP_IDX（索引屬性參照 kind 0x13）'),
    0x4FC3: ('DIM', 'DIM_LOCAL_C（DIM_LOCAL 等效 identity）'),
    0x2F3B: ('STORE', 'STORE_LOCAL_INT_C（pop [bp+di]）'),
    0x2F74: ('STORE', 'STORE_LOCAL_SINGLE（fstps [bp+di]）'),
    0x1A7E: ('LOOP', 'FOR_SETUP_INT（For Integer 設定 pop3）'),
    0x1C8A: ('LOOP', 'NEXT_INT（For Next Integer）'),
    0x31C2: ('LOAD', 'LOAD_GLOBAL_ADDR_C（全域位址載入）'),
    0x4A7F: ('LOAD', 'LOAD_LOCAL_DESC_FAR（本機描述子 far 參照）'),
    0x3200: ('LOAD', 'LOAD_LOCAL_ADDR_C（本機位址載入）'),
    0x2CC4: ('LOAD', 'LOAD_DESC_C（描述子參照載入）'),
    0x2CF0: ('LOAD', 'LOAD_DESC_SINGLE（flds [bp+di]）'),
    0x37D8: ('PUSH', 'PUSH_SINGLE_10（Single 常數 10）'),
    0x379A: ('PUSH', 'PUSH_SINGLE_2（Single 常數 2）'),
    0x3C3D: ('ARITH', 'FCMP_GT（Single 比較 >，ja 證實）'),
    0x3C76: ('ARITH', 'FCMP_LT（Single 比較 <，jb 證實）'),
    0x3B89: ('ARITH', 'FDIV_SINGLE（fdivrp）'),
    0x3B80: ('ARITH', 'FMUL_SINGLE（fmulp）'),
    0x6823: ('COERCE', 'SINGLE_TO_STACK（Single 存堆疊槽 identity）'),
    0x4160: ('COERCE', 'VARIANT_MUL（Variant *，dx 表證實）'),
    0x40DF: ('COERCE', 'VARIANT_ADD（Variant +，dx 表證實）'),
    0x416A: ('COERCE', 'VARIANT_SUB（Variant -，dx 表證實）'),
})""")

# 2) BINOPS 新增 + BOOL_CMP 方向修正 + Variant 真運算子
rep('''    "CMP_LE_INT": ">", "CMP_GE_INT": "<", "CMP_GT_INT": ">",
    "CMP_LT_INT_B": "<",
}''',
'''    "CMP_LE_INT": ">", "CMP_GE_INT": "<", "CMP_GT_INT": ">",
    "CMP_LT_INT_B": "<", "CMP_GE2_INT": ">=", "STR_CONCAT": "&",
    "FMUL_SINGLE": "*", "FDIV_SINGLE": "/", "FCMP_GT": ">",
    "FCMP_LT": "<", "VARIANT_ADD": "+", "VARIANT_SUB": "-",
    "VARIANT_MUL": "*",
}''')
rep('op = ">=" if tok == 0x44B0 else ">"',
    'op = ">=" if tok == 0x44B0 else "<="  # 第八輪修正：448C ja 為假即真 = <=')
# Variant placeholder：新標籤走 BINOPS；舊名保留相容但給真運算子
rep('''            if m == "VARIANT_AND":
                op = "And"
            elif m == "VARIANT_CMP" and version == 2:
                op = "="
            else:
                # 運算子對應未定案（dx 表），明標 placeholder
                op = "variant_op"''',
'''            if m == "VARIANT_AND":
                op = "And"
            elif m == "VARIANT_CMP" and version == 2:
                op = "="
            elif m in ("VARIANT_OP_TABLE", "VARIANT_TYPE_CHECK"):
                op = "+"   # dx 核心表定案（第八輪）
            elif m in ("VARIANT_OP_TABLE_B", "VARIANT_TYPE_CHECK_B"):
                op = "-"
            else:
                op = "variant_op"  # 未定案者明標 placeholder''')

# 3) 渲染分支：Chr/Mid/Not/Single常數/參照/For/Next/dup分支/清理
rep('''        elif m == "PUSH_SINGLE_1":
            stack.append("1#")''',
'''        elif m == "PUSH_SINGLE_1":
            stack.append("1#")
        elif m in ("PUSH_SINGLE_2", "PUSH_SINGLE_10"):
            stack.append(m.rsplit("_", 1)[1] + "#")
        elif m == "CHR_FN":
            stack.append(f"Chr$({pop('chr')})")
        elif m == "MID_FN":
            ln, st, src = pop("mid"), pop("mid"), pop("mid")
            stack.append(f"Mid$({src}, {st}, {ln})")
        elif m == "NOT_INT":
            stack.append(f"(Not {pop('not')})")
        elif m == "STACK_CLEANUP2":
            pop("cleanup"); pop("cleanup")
        elif m == "IF_BRANCH_DUP":
            cond = stack[-1] if stack else "?"
            if not stack:
                reasons["underflow:if_dup"] += 1
            tgt = ops[-1] if ops else None
            return (f"If ({cond}) = False Then GoTo @{tgt:#x}"
                    if tgt is not None else "If ... Then")
        elif m == "FOR_SETUP_INT":
            limit, start, var = pop("for"), pop("for"), pop("for")
            return f"For {var} = {start} To {limit}"
        elif m == "NEXT_INT":
            return f"Next {pop('next')}"''')
# LOAD_PROP_REF operand[1] 參照（同 GET_PROP_IDX 模型）
rep('''        elif m in ("GET_PROP_IDX", "SET_PROP_IDX"):''',
'''        elif m in ("GET_PROP_IDX", "SET_PROP_IDX", "LOAD_PROP_REF"):''')
rep('''    if m.startswith(("LOAD_ARRAY", "STORE_ARRAY", "GET_PROP_IDX",
                     "SET_PROP_IDX")) and len(ops) >= 2:''',
'''    if m.startswith(("LOAD_ARRAY", "STORE_ARRAY", "GET_PROP_IDX",
                     "SET_PROP_IDX", "LOAD_PROP_REF")) and len(ops) >= 2:''')
# 陣列載入變體 mnemonic
rep('''                "LOAD_ARRAY_ELEM_RT_B"):''',
'''                "LOAD_ARRAY_ELEM_RT_B", "LOAD_ARRAY_ELEM_E",
                "LOAD_ARRAY_ELEM_F", "LOAD_ARRAY_ELEM_G"):''')
# SET_PROP operand 屬性 id 不丟棄（真錯誤修正）
rep('''        elif m in _VB23_PROP_SET:
            target = pop("prop_set_target")
            val = pop("prop_set_val")
            return f"{target} = {val}"''',
'''        elif m in _VB23_PROP_SET:
            target = pop("prop_set_target")
            val = pop("prop_set_val")
            # operand=0xC000+屬性 id；target 已含 .prop_ 時不重複
            if ops and 0xC000 <= ops[0] < 0xD000 and ".prop_" not in target:
                target = f"{target}.prop_{ops[0] - 0xC000:02x}"
            return f"{target} = {val}"''')

open(p, "w", encoding="utf-8").write(s)
print("integrated", len(s))
