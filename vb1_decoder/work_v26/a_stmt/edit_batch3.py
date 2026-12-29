#!/usr/bin/env python3
"""v26A 批次三：field_string 兩形分名 + 通用 field 分支不攔 _DWORD_B。"""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "vb1_decoder.py")
src = open(p, encoding="utf-8").read()

def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:80], src.count(old))
    src = src.replace(old, new, cnt)

# 通用 LOAD_FIELD_/STORE_FIELD_ 分支先於專屬 _DWORD_B 分支攔截，
# STORE_FIELD_DWORD_B 位址計算模型不可達（第二十六輪 A 根因之二）
rep('''                (m.startswith(("LOAD_FIELD_", "STORE_FIELD_")) and
                 not m.endswith("_FIELD_STRING")):''',
    '''                (m.startswith(("LOAD_FIELD_", "STORE_FIELD_")) and
                 not m.endswith("_FIELD_STRING") and
                 not m.endswith("_FIELD_DWORD_B")):''')

# desc-only 形：handler 前綴 26 ad 93 8b 47 fe（desc 內含位址/長度，
# 不彈 base）與 326F/3282 全域形；pop-base 形 6399/63B2/70D5/70EE
# 前綴 26 ad 93 58 維持 LOAD/STORE_FIELD_STRING
rep("""    0x326F: 'LOAD_FIELD_STRING', 0x326C: 'LOAD_FIELD_STRING',
    0x3296: 'LOAD_FIELD_STRING', 0x3282: 'LOAD_FIELD_STRING',
    0x3293: 'LOAD_FIELD_STRING', 0x66B3: 'LOAD_FIELD_STRING',  # id18""",
    """    0x326F: 'LOAD_FIXED_STRING_DESC', 0x326C: 'LOAD_FIXED_STRING_DESC',
    0x3296: 'LOAD_FIXED_STRING_DESC', 0x3282: 'LOAD_FIXED_STRING_DESC',
    0x3293: 'LOAD_FIXED_STRING_DESC', 0x66B3: 'LOAD_FIXED_STRING_DESC',""")
rep("""    0x70D5: ('LOAD', 'LOAD_FIELD_STRING（dispatch id18 field 字串複製）'),
    0x32AF: ('LOAD', 'LOAD_FIELD_STRING（dispatch id18 field 字串複製）'),
    0x32B2: ('LOAD', 'LOAD_FIELD_STRING（dispatch id18 field 字串複製）'),
    0x70EE: ('STORE', 'STORE_FIELD_STRING（dispatch id20 定長字串存入）'),
    0x32EF: ('STORE', 'STORE_FIELD_STRING（dispatch id20 定長字串存入）'),
    0x32EC: ('STORE', 'STORE_FIELD_STRING（dispatch id20 定長字串存入）'),
    0x32F8: ('STORE', 'STORE_FIELD_STRING（dispatch id20 定長字串存入）'),""",
    """    0x70D5: ('LOAD', 'LOAD_FIELD_STRING（pop base，dispatch id18）'),
    0x32AF: ('LOAD', 'LOAD_FIXED_STRING_DESC（desc-only，dispatch id18）'),
    0x32B2: ('LOAD', 'LOAD_FIXED_STRING_DESC（desc-only，dispatch id18）'),
    0x70EE: ('STORE', 'STORE_FIELD_STRING（pop base，dispatch id20）'),
    0x32EF: ('STORE', 'STORE_FIXED_STRING_DESC（desc-only，dispatch id20）'),
    0x32EC: ('STORE', 'STORE_FIXED_STRING_DESC（desc-only，dispatch id20）'),
    0x32F8: ('STORE', 'STORE_FIXED_STRING_DESC（desc-only，dispatch id20）'),""")

# step：desc-only 形不彈 base
rep('''        elif m == "LOAD_FIELD_STRING":''',
    '''        elif m == "LOAD_FIXED_STRING_DESC":
            push(f"field_string_{ops[0]:04x}" if ops
                 else "field_string", 2)
            stats["load_fixed_string_desc"] += 1
        elif m == "STORE_FIXED_STRING_DESC":
            _val = pop("fixed_string_val")
            stats["store_fixed_string_desc"] += 1
            return (f"field_string_{ops[0]:04x} = {_val}" if ops
                    else f"field_string = {_val}")
        elif m == "LOAD_FIELD_STRING":''')
open(p, "w", encoding="utf-8").write(src)
print("batch3 ok")
