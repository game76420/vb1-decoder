#!/usr/bin/env python3
p = 'pkg_after_decoder.py'
s = open(p, encoding='utf-8').read()

def rep(old, new, cnt=1):
    global s
    assert s.count(old) >= cnt, (old[:80], s.count(old))
    s = s.replace(old, new, cnt)

# 家族集合定義（插在 FN2_TOKENS 後）
rep('''FN2_TOKENS = {0x46F1: "Left$", 0x475E: "Right$", 0x4742: "Left$?",
              0x474A: "Right$?", 0x46DF: "InStr"}''',
    '''FN2_TOKENS = {0x46F1: "Left$", 0x475E: "Right$", 0x4742: "Left$?",
              0x474A: "Right$?", 0x46DF: "InStr"}
# v31A: VB1 陣列元素 load/store 全家族（VBRUN100 handler 靜態證實：
# 入口 mov ax,0x0E（load）/0x0F（store）後收斂 lods2 或 inc2+lods
# 本體，operand=[維度,描述子]；掃描 <0x1000 區 kind14 共 39 入口、
# kind15 共 30 入口。舊清單僅子集，缺漏入口（如 0x015C/0x059B）
# 被當 DESC_ACCESS 無堆疊效果，敘述誤呈裸字面（如 InContact
# InitFields 67 句呈 "0"，實為 arr(0)=Len(...) 類陣列存入）。
# 集合含入口與本體（入口+3）兩種 token 形。
_VB1_ARRAY_LOAD_ENTRIES = (
    0x00A0, 0x00BA, 0x00CF, 0x00E3, 0x0101, 0x0115, 0x01EA, 0x0204,
    0x0219, 0x022D, 0x024E, 0x0268, 0x027D, 0x0291, 0x0378, 0x0392,
    0x03A7, 0x03BB, 0x03D7, 0x03F1, 0x0406, 0x041A, 0x04FE, 0x0518,
    0x052D, 0x0541, 0x05B2, 0x05C6, 0x05E4, 0x05F9, 0x0613, 0x0627,
    0x0645, 0x065A, 0x0736, 0x0757, 0x0777, 0x079A, 0x07C3)
_VB1_ARRAY_STORE_ENTRIES = (
    0x0148, 0x015C, 0x018A, 0x01A3, 0x01B8, 0x01CC, 0x02B0, 0x02CA,
    0x02DF, 0x02F3, 0x0314, 0x032E, 0x0343, 0x0357, 0x0439, 0x0453,
    0x0468, 0x047C, 0x049A, 0x04B4, 0x04C9, 0x04DD, 0x0558, 0x0572,
    0x0587, 0x059B, 0x0674, 0x0688, 0x06A6, 0x06BB)
VB1_ARRAY_LOAD_TOKENS = frozenset(
    _VB1_ARRAY_LOAD_ENTRIES) | frozenset(
    t + 3 for t in _VB1_ARRAY_LOAD_ENTRIES)
VB1_ARRAY_STORE_TOKENS = frozenset(
    _VB1_ARRAY_STORE_ENTRIES) | frozenset(
    t + 3 for t in _VB1_ARRAY_STORE_ENTRIES)''')

# simulate_stack_v5 load 清單 -> 全家族（堆疊不足保留舊無效果，避免 ? 污染）
rep('''        elif tok in (0x0118, 0x077A, 0x00E6, 0x0294, 0x075A,
                     0x0544, 0x00D2, 0x0518, 0x0530, 0x0613, 0x0616,
                     0x062A, 0x0739) and len(ops) >= 2:''',
    '''        elif tok in VB1_ARRAY_LOAD_TOKENS and len(ops) >= 2:''')
rep('''            arr = slot_expr(ops[1])
            ndim = ops[0] if 1 <= ops[0] <= 4 else 1
            idxs = [stack.pop() if stack else "?" for _ in range(ndim)]
            idxs.reverse()
            stack.append(f"{arr}({', '.join(idxs)})")''',
    '''            arr = slot_expr(ops[1])
            ndim = ops[0] if 1 <= ops[0] <= 4 else 1
            if len(stack) >= ndim:
                idxs = [stack.pop() for _ in range(ndim)][::-1]
                stack.append(f"{arr}({', '.join(idxs)})")
            elif tok in (0x0118, 0x077A, 0x00E6, 0x0294, 0x075A,
                         0x0544, 0x00D2, 0x0518, 0x0530, 0x0613,
                         0x0616, 0x062A, 0x0739):
                # 舊清單 token 維持舊行為（? 索引），不退步
                idxs = [stack.pop() if stack else "?"
                        for _ in range(ndim)][::-1]
                stack.append(f"{arr}({', '.join(idxs)})")''')

# render 陣列存入清單 -> 全家族；堆疊不足時舊清單外 token 不提前回傳
rep('''    for insn in stmt:
        if insn["token"] in (0x015F, 0x01BB, 0x035A, 0x059E, 0x0572,
                             0x058A, 0x0674, 0x0677, 0x068B, 0x014B,
                             0x01CF) \\
                and len(insn["operands"]) >= 2:
            arr = slot_expr(insn["operands"][1])
            ndim = insn["operands"][0] \\
                if 1 <= insn["operands"][0] <= 4 else 1
            if len(stack) >= ndim + 1:
                idxs = stack[-ndim:]
                return (f"{arr}({', '.join(idxs)}) = "
                        f"{stack[-ndim - 1]}"), True
            return f"{arr}(?) = ?", False''',
    '''    for insn in stmt:
        if insn["token"] in VB1_ARRAY_STORE_TOKENS \\
                and len(insn["operands"]) >= 2:
            arr = slot_expr(insn["operands"][1])
            ndim = insn["operands"][0] \\
                if 1 <= insn["operands"][0] <= 4 else 1
            if len(stack) >= ndim + 1:
                idxs = stack[-ndim:]
                return (f"{arr}({', '.join(idxs)}) = "
                        f"{stack[-ndim - 1]}"), True
            if insn["token"] in (0x015F, 0x01BB, 0x035A, 0x059E,
                                 0x0572, 0x058A, 0x0674, 0x0677,
                                 0x068B, 0x014B, 0x01CF):
                return f"{arr}(?) = ?", False
            # v31A 新家族 token 堆疊不足：不提前回傳，交舊 fallback
            break''')

# token_semantics 家族命名（<0x1000 generic 前）
rep('''    if tok < 0x1000:
        return ("DESC_ACCESS", "描述子入口家族（陣列/UDT 存取變體，"
                               "operand 由模擬器決定）")''',
    '''    if tok in globals().get("VB1_ARRAY_LOAD_TOKENS", ()):
        return ("LOAD_ARRAY_ELEM", "陣列元素載入（kind0x0E 入口家族，"
                                   "operand=[維度,描述子]；v31A）")
    if tok in globals().get("VB1_ARRAY_STORE_TOKENS", ()):
        return ("STORE_ARRAY_ELEM", "陣列元素存入（kind0x0F 入口家族，"
                                    "operand=[維度,描述子]；v31A）")
    if tok < 0x1000:
        return ("DESC_ACCESS", "描述子入口家族（陣列/UDT 存取變體，"
                               "operand 由模擬器決定）")''')

# VB1 reason 統計 parity（quant reasons 不再空；不改 restored 口徑）
rep('''        _flags = classify_vb1_strict(text)
        if restored:
            stats["restored_legacy_incl_comment"] += 1
        if "comment_only" in _flags:
            stats["comment_only"] += 1
        elif restored:
            stats["restored"] += 1
        else:
            stats["partial"] += 1''',
    '''        _flags = classify_vb1_strict(text)
        if restored:
            stats["restored_legacy_incl_comment"] += 1
        if "comment_only" in _flags:
            stats["comment_only"] += 1
            # v31A: 與 VB2/VB3 reason_ 口徑對齊（舊版 VB1 reasons
            # 全空，差距組成不可見）；不改 restored/分母口徑
            stats["reason_comment_only"] = \\
                stats.get("reason_comment_only", 0) + 1
        elif restored:
            stats["restored"] += 1
        else:
            stats["partial"] += 1
            stats["reason_partial_unrestored"] = \\
                stats.get("reason_partial_unrestored", 0) + 1''')

open(p, 'w', encoding='utf-8').write(s)
print('ok')
