#!/usr/bin/env python3
"""v41C apply4: FIELD_ADDR 統一模型 + ARRAY_DESC_MATERIALIZE identity。
handler 證據: FIELD_ADDR (VB3 6CE6/VB2 5FC3 本體) lods desc/
pop base/add [desc+6]/push = base 換成欄位位址, 非 identity;
舊 identity 使 base 殘留, v35A 以 MATERIALIZE 彈 base 補償,
但呼叫引數語境 (FIGURPIC base+base.field 作兩引數) 誤彈致
underflow:call_arg/array_desc_base。MATERIALIZE handler
(VB2 66CE) pop far ptr/push temp far ptr = 1->1 identity。
FIELD_ADDR 改 pop base 推 base.field_desc 後兩語境皆閉合。"""
src = open('vb1_decoder.py', encoding='utf-8').read()
old = '''        elif m == "ARRAY_DESC_MATERIALIZE":
            # v35A: 堆疊 [.., base_farref, array]，handler
            # pop 陣列 far ptr 複製描述子至 frame temp 後
            # 留 temp far ptr；運算式身分保留陣列、彈 base。
            _arr = pop("array_desc_materialize")
            pop("array_desc_base")
            push(_arr, 2)
            stats["array_desc_materialize"] += 1'''
new = '''        elif m == "ARRAY_DESC_MATERIALIZE":
            # v41C: handler pop 陣列 far ptr、複製描述子至
            # frame temp 後 push temp far ptr = 1->1 identity；
            # base 殘留問題已由 FIELD_ADDR pop base 模型解決，
            # 不再誤彈呼叫引數語境的 base 引數。
            _arr = pop("array_desc_materialize")
            push(_arr, 2)
            stats["array_desc_materialize"] += 1'''
assert src.count(old) == 1; src = src.replace(old, new)

old = '''        elif m == "FIELD_ADDR" and len(ops) >= 2:
            # v41C VB2 5FAF: operand=[skip,field_desc], pop base
            # 加欄位偏移 push (欄位真名不在 exe, 以 desc 身分呈現)
            _w = widths[-1] if widths else 1
            _base = pop("field_addr_base")
            push(f"{_base}.field_{ops[1]:04x}", _w)
            stats["field_addr"] += 1
            return None
        elif m in ("FIELD_ADDR", "CURRENCY_FROM_DOUBLE",
                   "CURRENCY_TO_DOUBLE"):'''
new = '''        elif m == "FIELD_ADDR" and stack:
            # v41C: handler lods desc/pop base/add [desc+6]/push，
            # operand 末字為 field_desc (VB2 5FAF 為 [skip,desc])；
            # 欄位真名不在 exe，以 desc 身分呈現。
            _w = widths[-1] if widths else 1
            _base = pop("field_addr_base")
            push(f"{_base}.field_{ops[-1]:04x}" if ops
                 else f"{_base}.field", _w)
            stats["field_addr"] += 1
            return None
        elif m in ("FIELD_ADDR", "CURRENCY_FROM_DOUBLE",
                   "CURRENCY_TO_DOUBLE"):'''
assert src.count(old) == 1; src = src.replace(old, new)
open('vb1_decoder.py', 'w', encoding='utf-8').write(src)
print('ok')
