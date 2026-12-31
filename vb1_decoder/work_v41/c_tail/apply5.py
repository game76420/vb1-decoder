#!/usr/bin/env python3
"""v41C apply5: (1) ARRAY_DESC_MATERIALIZE 依 consumer 區分:
handler 1->1, 但 LBound/UBound 語境 compiler 推 base farref+
array farref, base 無後續消費者 (ESUNITS For LBound 形),
須彈 base; 呼叫引數語境 base 為真引數 (FIGURPIC) 不彈。
以敘述內下一 token 為 LBOUND/UBOUND 判定。
(2) VB2 far-base 陣列家族 64A3-66C2 (handler call 63F4/63F9
元素位址計算, 堆疊 [.., idx.., base_far]): 通用陣列 load/
store 分支原只認 addr:/elemaddr: 前綴 base, LOAD_LOCAL_LONG
等 plain base 誤作索引致 expr_operand_lost (FIGURPIC
LOAD_ARRAY_ELEM_DWORD 64D4/STORE_ARRAY_ELEM_INT 659F)。
token 區間判定 far-base, 渲染 base.var_desc(idx)。"""
src = open('vb1_decoder.py', encoding='utf-8').read()

old = '''        elif m == "ARRAY_DESC_MATERIALIZE":
            # v41C: handler pop 陣列 far ptr、複製描述子至
            # frame temp 後 push temp far ptr = 1->1 identity；
            # base 殘留問題已由 FIELD_ADDR pop base 模型解決，
            # 不再誤彈呼叫引數語境的 base 引數。
            _arr = pop("array_desc_materialize")
            push(_arr, 2)
            stats["array_desc_materialize"] += 1'''
new = '''        elif m == "ARRAY_DESC_MATERIALIZE":
            # v41C: handler pop 陣列 far ptr、複製描述子至
            # frame temp 後 push temp far ptr = 1->1；但
            # LBound/UBound 語境堆疊為 [base_farref, array]，
            # base 無後續消費者須彈 (ESUNITS)，呼叫引數語境
            # base 為真引數不彈 (FIGURPIC)。以下一 token 判定。
            _arr = pop("array_desc_materialize")
            _next_m = None
            for _j, _i2 in enumerate(stmt):
                if _i2 is insn and _j + 1 < len(stmt):
                    _next_m = stmt[_j + 1]["mnemonic"] or ""
                    break
            if _next_m and _next_m.startswith(("LBOUND", "UBOUND")):
                pop("array_desc_base")
            push(_arr, 2)
            stats["array_desc_materialize"] += 1'''
assert src.count(old) == 1; src = src.replace(old, new)

# array load far-base
old = '''            _base_raw = stack[-1] if stack else ""
            if _base_raw.startswith(("addr:", "elemaddr:")):
                _base = pop("array_base")
                idx = [pop("array_idx") for _ in range(dim)]
                _elem = (f"{_base}.var_{desc:04x}"
                         f"({', '.join(reversed(idx))})"
                         if _base_raw.startswith("elemaddr:")
                         and desc is not None else
                         f"{_base}({', '.join(reversed(idx))})")
                stats["array_base_far"] += 1'''
new = '''            _base_raw = stack[-1] if stack else ""
            # v41C: VB2 far-base 家族 token 區間 (call 63F4)
            _far_tok = version == 2 and 0x64A3 <= tok <= 0x66C2
            if _base_raw.startswith(("addr:", "elemaddr:")) \\
                    or _far_tok:
                _base = pop("array_base")
                idx = [pop("array_idx") for _ in range(dim)]
                _elem = (f"{_base}.var_{desc:04x}"
                         f"({', '.join(reversed(idx))})"
                         if (_base_raw.startswith("elemaddr:")
                             or _far_tok) and desc is not None else
                         f"{_base}({', '.join(reversed(idx))})")
                stats["array_base_far"] += 1'''
assert src.count(old) == 1; src = src.replace(old, new)

old = '''            _base_raw = stack[-1] if stack else ""
            if _base_raw.startswith(("addr:", "elemaddr:")):
                _base = pop("array_base")
                idx = [pop("array_idx") for _ in range(dim)]
                val = pop("array_val")
                stats["array_base_far"] += 1
                _elem = (f"{_base}.var_{desc:04x}"
                         f"({', '.join(reversed(idx))})"
                         if _base_raw.startswith("elemaddr:")
                         and desc is not None else
                         f"{_base}({', '.join(reversed(idx))})")
                return f"{_elem} = {val}"'''
new = '''            _base_raw = stack[-1] if stack else ""
            # v41C: VB2 far-base 家族 token 區間 (call 63F9)
            _far_tok = version == 2 and 0x64A3 <= tok <= 0x66C2
            if _base_raw.startswith(("addr:", "elemaddr:")) \\
                    or _far_tok:
                _base = pop("array_base")
                idx = [pop("array_idx") for _ in range(dim)]
                val = pop("array_val")
                stats["array_base_far"] += 1
                _elem = (f"{_base}.var_{desc:04x}"
                         f"({', '.join(reversed(idx))})"
                         if (_base_raw.startswith("elemaddr:")
                             or _far_tok) and desc is not None else
                         f"{_base}({', '.join(reversed(idx))})")
                return f"{_elem} = {val}"'''
assert src.count(old) == 1; src = src.replace(old, new)
open('vb1_decoder.py', 'w', encoding='utf-8').write(src)
print('ok')
