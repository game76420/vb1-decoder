#!/usr/bin/env python3
"""v41C apply11: (1) LOAD_PICTURE_FN dispatch 形 nargs=1
亦為 dispatch (operand 0x8000+id), 舊條件 >1 致單引數
OpenDatabase 形誤呈 LoadPicture(frame_space)。
(2) LOAD_PROP_REF_B 納入 prop_idx 模型 (operand=[dim,desc],
彈索引), 舊版落 LOAD_ 通用 push desc 致索引殘留。"""
src = open('vb1_decoder.py', encoding='utf-8').read()
old = '''            if len(ops) >= 2 and ops[0] >= 0x8000 and ops[1] > 1:'''
new = '''            if len(ops) >= 2 and ops[0] >= 0x8000 and ops[1] >= 1:'''
assert src.count(old) == 1; src = src.replace(old, new)
old = '''        elif m in ("GET_PROP_IDX", "SET_PROP_IDX", "LOAD_PROP_REF",
                   "SET_PROP_IDX_B"):'''
new = '''        elif m in ("GET_PROP_IDX", "SET_PROP_IDX", "LOAD_PROP_REF",
                   "LOAD_PROP_REF_B", "SET_PROP_IDX_B"):'''
assert src.count(old) == 1; src = src.replace(old, new)
open('vb1_decoder.py', 'w', encoding='utf-8').write(src)
print('ok')
