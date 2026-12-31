#!/usr/bin/env python3
"""v41C apply3: 新盲測 unknown/family token 定案 (handler 靜態反組譯
dis_figurpic/dis_wingen_unknown/dis2-7.log)。
VB2 01BD kind0f deref 入口落入 0206 本體 pop dword 存陣列元素
(同 01D1 local/01E6 global/01FA lea); 06E5 kind0e local desc
元素 far 位址 (同 0706 global/0720 lea, jmp 0732 push dx/bx);
5FAF inc si x2+kind11 鏈落入 5FC3 本體 (lods desc/pop base/
add [desc+6]/push, 同 VB3 6CE6 FIELD_ADDR 本體逐字同形,
operand=[skip,field_desc]); 27A8 PSet closer 跳過 color call
(27A2 call 2389 後 fallthrough, 同 LINE 26AB 形/VB3 27C4)。
VB3 05A9 local desc 字串元素 store 入口落入 058F 本體
(元素位址+dispatch, 同 VB2 05A9 STORE_ARRAY_STRING);
0706 kind0e 元素 far 位址 (同 VB2 0706 已定案, 位元組同形)。"""
src = open('vb1_decoder.py', encoding='utf-8').read()
anchor = "def vb23_token_semantics(version, tok):"
assert src.count(anchor) == 1
block = '''# --- 第四十一輪 C：新盲測 unknown/family 定案 ---
# 證據見 apply3.py docstring 與 dis_figurpic.log 等。
VB2_LABELS.update({
    0x01BD: 'STORE_ARRAY_ELEM',
    0x06E5: 'LOAD_ARRAY_ELEM_ADDR_B',
    0x5FAF: 'FIELD_ADDR',
    0x27A8: 'PSET_CLOSER_NOCOLOR',
})
VB3_SEMANTICS.update({
    0x05A9: ('STORE', 'STORE_ARRAY_STRING（local desc 入口落入 058F 本體）'),
    0x0706: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（kind0e 元素 far 位址，同 VB2 0706）'),
})

'''
src = src.replace(anchor, block + anchor)

old = '''        elif m in ("FIELD_ADDR", "CURRENCY_FROM_DOUBLE",
                   "CURRENCY_TO_DOUBLE"):
            stats["identity_modelled"] += 1
            return None'''
new = '''        elif m == "FIELD_ADDR" and len(ops) >= 2:
            # v41C VB2 5FAF: operand=[skip,field_desc], pop base
            # 加欄位偏移 push (欄位真名不在 exe, 以 desc 身分呈現)
            _w = widths[-1] if widths else 1
            _base = pop("field_addr_base")
            push(f"{_base}.field_{ops[1]:04x}", _w)
            stats["field_addr"] += 1
            return None
        elif m in ("FIELD_ADDR", "CURRENCY_FROM_DOUBLE",
                   "CURRENCY_TO_DOUBLE"):
            stats["identity_modelled"] += 1
            return None'''
assert src.count(old) == 1; src = src.replace(old, new)
open('vb1_decoder.py', 'w', encoding='utf-8').write(src)
print('ok')
