#!/usr/bin/env python3
"""v26A 批次一編輯（副本 vb1_decoder.py，每步 assert）。"""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "vb1_decoder.py")
src = open(p, encoding="utf-8").read()

def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:80], src.count(old))
    src = src.replace(old, new, cnt)

# 1. VB2 math labels + Sqr mislabel fix (VB2 3A33/VB3 3BB9 fsqrt)
rep("    0x3A27: 'ATN_FN',                # id143 fpatan\n"
    "    0x3A33: 'LOG_FN', 0x3A3E: 'LOG_FN',  # id149 fldln2/fyl2x",
    "    0x3A27: 'ATN_FN',                # id143 fpatan\n"
    "    0x3A15: 'SIN_FN',                # id152（inline byte 97+1；VB3 3B9B 同 id 定案）\n"
    "    0x3A1B: 'COS_FN',                # id144（8f+1；VB3 3BA1）\n"
    "    0x3A21: 'TAN_FN',                # id153（98+1；VB3 3BA7）\n"
    "    0x3A2D: 'EXP_FN',                # id145（90+1；VB3 3BB3）\n"
    "    0x3A33: 'SQR_FN',                # fsqrt 直讀（原誤名 LOG_FN）\n"
    "    0x3A3E: 'LOG_FN',                # id149（94+1）")
rep("    0x3BB9: ('CALL', 'LOG_FN（dispatch id149 Log）'),",
    "    0x3BB9: ('CALL', 'SQR_FN（fsqrt 直讀，原誤名 LOG_FN）'),")
rep('        elif m in ("ATN_FN", "COS_FN", "EXP_FN", "SIN_FN", "TAN_FN"):',
    '        elif m in ("ATN_FN", "COS_FN", "EXP_FN", "SIN_FN", "TAN_FN",\n'
    '                   "SQR_FN"):')

# 2. Long Mod/Div/Mul relabels (seg58 body: 1CA0 remainder, 1C06 quotient,
#    0100 multiply; VB2 farcall offsets 1AA2/1A08/00A0 same pattern)
rep("    0x379E: 'LONG_DIV',\n    0x37B8: 'LONG_MUL',",
    "    0x379E: 'LONG_MOD',   # farcall 回餘數（原誤名 LONG_DIV）\n"
    "    0x37B8: 'LONG_DIV',   # farcall 回商（原誤名 LONG_MUL）")
rep("    0x38DD: 'MARK_LONG_B', 0x3A62: 'MARK_LONG_VARIANT_B',",
    "    0x38DD: 'LONG_MUL',   # farcall seg:00A0 有號 Long 乘（原 MARK_LONG_B）\n"
    "    0x3A62: 'MARK_LONG_VARIANT_B',")
rep("    0x3924: ('EXPR', 'LONG_DIV（第二十輪A 手動定案 Tier A：pop4/push4 farcall Long 除）'),",
    "    0x3924: ('EXPR', 'LONG_MOD（farcall seg58:1CA0 回餘數，符號隨被除數）'),\n"
    "    0x393E: ('EXPR', 'LONG_DIV（farcall seg58:1C06 回商）'),")
rep("    0x393E: ('EXPR', 'LONG_OP_393E_GUESS（far call 長整數運算，Tier B）'),\n",
    "")
rep("    0x3A63: ('RUNTIME', 'LONG_ADD_GUESS（第二十輪A 手動定案 Tier B：farcall Long 加減方向未定）'),",
    "    0x3A63: ('EXPR', 'LONG_MUL（farcall seg58:0100 有號 Long 乘，溢位檢查）'),")
rep('_VB23_BINOPS.update({"LONG_LE_CMP": "<=", "LONG_MUL": "*", "LONG_DIV": "\\\\",',
    '_VB23_BINOPS.update({"LONG_LE_CMP": "<=", "LONG_MUL": "*", "LONG_DIV": "\\\\",\n'
    '                     "LONG_MOD": "Mod",')
rep('_VB23_BINOP_WIDTH.update({"LONG_MUL": 2, "LONG_DIV": 2})',
    '_VB23_BINOP_WIDTH.update({"LONG_MUL": 2, "LONG_DIV": 2, "LONG_MOD": 2})')
# LONG_ADD_GUESS step branch cleanup (no longer produced)
rep('            elif m in ("CURRENCY_CMP_GUESS", "LONG_ADD_GUESS"):',
    '            elif m in ("CURRENCY_CMP_GUESS",):')

# 3. Currency cmp direction by tail transform + from-int
rep("    0x3CB0: ('RUNTIME', 'CURRENCY_CMP_GUESS（第二十輪A 手動定案 Tier B：farcall Currency 比較方向未定）'),\n"
    "    0x3CC4: ('RUNTIME', 'CURRENCY_CMP_GUESS（第二十輪A 手動定案 Tier B：farcall Currency 比較方向未定）'),\n"
    "    0x3CFC: ('RUNTIME', 'CURRENCY_CMP_GUESS（第二十輪A 手動定案 Tier B：farcall Currency 比較方向未定）'),\n"
    "    0x3D0D: ('RUNTIME', 'CURRENCY_CMP_GUESS（第二十輪A 手動定案 Tier B：farcall Currency 比較方向未定）'),",
    "    # farcall seg58:0290 回符號，tail 變換定方向（kind 字 A6/F1/E2/DE/E3/DF 交叉）\n"
    "    0x3CB0: ('ARITH', 'CURRENCY_EQ_CMP（neg/cmc/sbb：等值真）'),\n"
    "    0x3CC4: ('ARITH', 'CURRENCY_NE_CMP（neg/sbb：非等真）'),\n"
    "    0x3CD7: ('ARITH', 'CURRENCY_LE_CMP（dec/sar：<= 真）'),\n"
    "    0x3CE9: ('ARITH', 'CURRENCY_GE_CMP（sar/not：>= 真）'),\n"
    "    0x3CFC: ('ARITH', 'CURRENCY_LT_CMP（sar：< 真）'),\n"
    "    0x3D0D: ('ARITH', 'CURRENCY_GT_CMP（neg/sar：> 真）'),")
rep("    0x0E9D: ('RUNTIME', 'CURRENCY_OP_GUESS（第二十輪A 手動定案 Tier B：pop ax farcall Currency 運算推定）'),",
    "    0x0E9D: ('EXPR', 'CURRENCY_FROM_INT（pop ax farcall seg58:02CF x10000 定標）'),")
rep('''_VB23_BINOP_WIDTH.update({"LONG_MUL": 2, "LONG_DIV": 2, "LONG_MOD": 2})''',
    '''_VB23_BINOP_WIDTH.update({"LONG_MUL": 2, "LONG_DIV": 2, "LONG_MOD": 2})
_VB23_BINOPS.update({"CURRENCY_EQ_CMP": "=", "CURRENCY_NE_CMP": "<>",
                     "CURRENCY_LE_CMP": "<=", "CURRENCY_GE_CMP": ">=",
                     "CURRENCY_LT_CMP": "<", "CURRENCY_GT_CMP": ">"})''')
rep('        elif m in ("CURRENCY_FROM_DOUBLE", "CURRENCY_FROM_LONG_B"):',
    '        elif m in ("CURRENCY_FROM_DOUBLE", "CURRENCY_FROM_LONG_B",\n'
    '                   "CURRENCY_FROM_INT"):')
rep('''            elif m == "CURRENCY_OP_GUESS":
                stats["guess_identity"] += 1
''', "")

# 4. field string / field addr stack model
rep('''            elif m == "LOAD_FIELD_STRING_GUESS":
                pop("field_string_base")
                push(f"field_string_{ops[0]:04x}" if ops
                     else "field_string", 2)''',
    '''            elif m == "LOAD_FIELD_STRING_GUESS":
                _base = pop("field_string_base")
                push(f"{_base}.field_string_{ops[0]:04x}" if ops
                     else f"{_base}.field_string", 2)''')
rep('''        elif m == "LOAD_FIELD_STRING":
            push(f"field_string_{ops[0]:04x}" if ops
                 else "field_string", 2)
            stats["load_field_string"] += 1
        elif m == "STORE_FIELD_STRING":
            _val = pop("field_string_val")
            stats["store_field_string"] += 1
            return (f"field_string_{ops[0]:04x} = {_val}" if ops
                    else f"field_string = {_val}")''',
    '''        elif m == "LOAD_FIELD_STRING":
            # id18：堆疊頂為 base far ptr，彈 base 推 field 字串
            # （第二十六輪 A；舊版不彈 base 致殘留/接收者錯位）
            _base = pop("field_string_base")
            push(f"{_base}.field_string_{ops[0]:04x}" if ops
                 else f"{_base}.field_string", 2)
            stats["load_field_string"] += 1
        elif m == "STORE_FIELD_STRING":
            # id20：堆疊 [.., val, base]，彈 base 再彈 val
            _base = pop("field_string_base")
            _val = pop("field_string_val")
            stats["store_field_string"] += 1
            return (f"{_base}.field_string_{ops[0]:04x} = {_val}" if ops
                    else f"{_base}.field_string = {_val}")''')
rep('''            elif m == "STORE_FIELD_DWORD_B":
                base = pop("field_dword_base")
                val = pop("field_store")
                stats["field_store"] += 1
                return (f"{base}.field_{ops[0]:04x} = {val}" if ops
                        else f"{base}.field = {val}")''',
    '''            elif m == "STORE_FIELD_DWORD_B":
                # handler 直讀：lods desc; pop base; add [desc+6]; push
                # addr——field 位址計算非 store，後續 LOAD/STORE_FIELD
                # 才存取（第二十六輪 A，原誤模型彈 val 致 underflow 池）
                stats["field_addr_b"] += 1
                return None''')

# 5. width model: far/addr/long/single/double loads, conversions
rep('''                width = 3 if "VARIANT" in m else (
                    1 if m == "LOAD_DESC_BYTE" else
                    2 if ("STRING" in m or "FAR" in m or "DESC" in m
                          or m in ("LOAD", "LOAD_LOCAL_ADDR",
                                   "LOAD_LOCAL_ADDR_B",
                                   "LOAD_LOCAL_ADDR_C")) else 1)''',
    '''                width = 3 if "VARIANT" in m else (
                    4 if "CURRENCY" in m else
                    1 if m == "LOAD_DESC_BYTE" else
                    2 if ("STRING" in m or "FAR" in m or "DESC" in m
                          or "ADDR" in m or "LONG" in m
                          or "SINGLE" in m or "DOUBLE" in m
                          or m in ("LOAD", "PUSH_LOCAL_ADDR")) else 1)''')
rep('''        if m.startswith(_VB23_IDENTITY_PREFIX):
            return None''',
    '''        if m.startswith(_VB23_IDENTITY_PREFIX):
            # 型別轉換 identity 改堆疊頂寬度（method 引數區 word 數
            # 模型依賴寬度；第二十六輪 A digit_method 根因）
            if widths:
                if m.endswith(("_TO_SINGLE", "_TO_DOUBLE", "_TO_LONG")) \\
                        or m in ("SINGLE_TO_STACK", "DOUBLE_TO_STACK"):
                    widths[-1] = 2
                elif m.endswith("_TO_CURRENCY"):
                    widths[-1] = 4
                elif m.endswith("_TO_INT"):
                    widths[-1] = 1
            return None''')

# 6. VB2 arg frame family + VB3 31BC global addr
rep("    0x5B45: 'ARG_FRAME_CALL_B', 0x5BFF: 'ARG_FRAME_CLEANUP_B',",
    "    0x5B45: 'ARG_FRAME_CALL_B', 0x5BFF: 'ARG_FRAME_CLEANUP_B',\n"
    "    0x5B81: 'ARG_FRAME_CALL_B',   # mov dx,5BAC/cx=5 jmp 5B4B 引數框\n"
    "    0x5C34: 'ARG_FRAME_CLEANUP_B',  # mov cx=5 jmp 5C02 清理框\n"
    "    0x5DB5: 'DOUBLE_ARG_FRAME_B',  # fstpl frame 槽+push far 引數")
rep("    0x31B0: ('LOAD', \"LOAD_GLOBAL_ADDR_C（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=140B', 'ax=100B', 'ax=080B', 'ax=0C0B', 'ax=040B', 'ax=000B'] 收斂本體 31C2）\"),",
    "    0x31B0: ('LOAD', \"LOAD_GLOBAL_ADDR_C（第二十輪A kind入口收斂本體 Tier A：入口鏈 ['ax=140B', 'ax=100B', 'ax=080B', 'ax=0C0B', 'ax=040B', 'ax=000B'] 收斂本體 31C2）\"),\n"
    "    0x31BC: ('LOAD', 'LOAD_GLOBAL_ADDR_C（mov ax,40B/B kind 入口，本體 31C2 lods/push ds/push ax）'),")

open(p, "w", encoding="utf-8").write(src)
print("batch1 ok")
