#!/usr/bin/env python3
"""v41C apply10: dispatch call 引數彈取跳過 frame_space。
ARG_FRAME_PUSH/ADJ_SP 的 frame_space 為引數框槽位, 真引數
在其下 (WINGEN OpenDatabase 形 dispatch_46(path,-1));
舊版彈 frame_space 作引數, 真引數殘留 expr_operand_lost。
改彈 nargs 個非 frame_space, frame_space 丟棄。"""
src = open('vb1_decoder.py', encoding='utf-8').read()
old = '''                _args = [pop("dispatch_arg")
                         for _ in range(min(ops[1], 16))][::-1]'''
new = '''                _args = []
                while len(_args) < min(ops[1], 16) and stack:
                    _a = pop_expr()
                    if _a != "frame_space":
                        _args.append(_a)
                while len(_args) < min(ops[1], 16):
                    _args.append(pop("dispatch_arg"))
                _args.reverse()'''
assert src.count(old) == 1; src = src.replace(old, new)
open('vb1_decoder.py', 'w', encoding='utf-8').write(src)
print('ok')
