#!/usr/bin/env python3
"""v28-E 錨點編輯：套到 v27 基線副本產生修後 vb1_decoder.py（可重現）。"""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
p=os.path.join(HERE,'vb1_decoder.py'); s=open(p,encoding='utf-8').read()
def rep(old,new):
    global s
    assert s.count(old)==1, (old[:60],s.count(old))
    s=s.replace(old,new)
# 1) token 語意表（v27-E 區塊後、vb23_token_semantics 前）
rep("""def vb23_token_semantics(version, tok):""",
"""# --- 第二十八輪 E 新盲測（work_v28/e_blind）：handler 靜態
# 反組譯（VBRUN200/300 handler segment，probe_handler.log、
# handler_windows.log）---
# VB2 0x6996/0x699F MID_ASSIGN_STMT_2ARG：69E7
# MID_ASSIGN_STMT（dispatch id139）同尾家族，ax=0x8A
# （id138）入口，長度槽 [e56]=-1/[e58]=0 常數不入堆疊
# （69E7 則 pop [e56]/[e58]）；BLINC 語境 start,source,
# target_ref 三項（unknown 42+2）。699F 為 pop ax 本體
# 入口（6996 xor ax jmp 69A0 pop bx 同尾）。
# VB2 陣列 kind13/14 家族本體入口：63F9 lods dim+desc
# （operand 4，sim 只讀 2/0，VB2_OVERRIDE 補 4，同
# 6587/659F）；0x6513 kind13 08 load push [bx+4..0] 3w
# （WEREWOLF STR_LONG_FN 前，unknown 9+operand 誤讀
# ARRAY_FAMILY 18）、0x65AF kind14 08 store pop
# [bx]/[bx+2] dword（659F kind14 04 Integer pop 1w
# 同族，unknown 6+誤讀 6）、0x65FA kind14 00 記錄元素
# 複製 jmp 6099 rep movsw（身分未定案 Tier B guess，
# getset unknown 2）。
# VB2 0x6B1E DISPATCH_42_GUESS：6B03 入口鏈 push
# type&3、mov ax,138 後本體 pop [1E2]，call 4055/11EA
# 轉換後 push 3 引數 call 6C1B，id byte 0x29（id42）；
# 身分未證 Tier B（WEREWOLF unknown 10）。
# VB2 0x4EBC GET_PROP_DESC_D：4EBA push 0 後本體
# pop bx/es、sub sp,4 暫存、ax=0x34 call 49CA
# vtable 分派（49F7 GET_PROP_DESC_C ax=8 同形）；
# setuser RESOLVE_PROP_DESC 後 unknown 8。
# VB3 0x0126/0x01E6：kind 入口 0124/01E4 後 mov
# ax,0E/0F 本體入口，同 0129 LOAD_ARRAY_ELEM_LONG／
# 01E9 STORE_ARRAY_ELEM（LUNARBBL unknown 10+6）。
# VB3 0x2FB1 STORE_LOCAL_RECORD：kind 0C 00 入口
# 2FAF 後 lods desc、di=[desc]+bp、bx=[desc-2]、
# push ss jmp 6DBC 記錄複製 rep movsw（ECNEUQES
# LOAD_ARRAY_ELEM_ADDR_B 後 unknown 4）。
# VB3 0x70B8 LOAD_FIELD_ADDR_B：kind 11 1C 入口
# 70B3 後 lods desc、pop base、push base+[desc+6] 與
# [desc-2] far 位址（70D5 LOAD_FIELD_STRING 同形但
# 多 call 793F id18 字串複製；PDHPRO97 unknown 2）。
# VB3 0x19E9 LOAD_ERL：19CE LOAD_ERR push [DD6]／
# 19D7 STORE_ERR 同族，19E7 mov dl,0 後 push 0+
# push [DD8] Long（Erl；PDHPRO97 unknown 1）。
VB2_LABELS.update({
    0x6996: 'MID_ASSIGN_STMT_2ARG', 0x699F: 'MID_ASSIGN_STMT_2ARG',
    0x6513: 'LOAD_ARRAY_ELEM_LONG_B', 0x65AF: 'STORE_ARRAY_ELEM_LONG_B',
    0x65FA: 'RECORD_ELEM_LOAD_GUESS', 0x6B1E: 'DISPATCH_42_GUESS',
    0x4EBC: 'GET_PROP_DESC_D',
})
VB2_OVERRIDE.update({0x6513: 4, 0x65AF: 4, 0x65FA: 4})
VB3_SEMANTICS.update({
    0x0126: ('LOAD', 'LOAD_ARRAY_ELEM_LONG（mov ax,0E 本體入口，同 0129）'),
    0x01E6: ('STORE', 'STORE_ARRAY_ELEM（mov ax,0F 本體入口，同 01E9）'),
    0x2FB1: ('STORE', 'STORE_LOCAL_RECORD（lods desc 記錄複製 jmp 6DBC）'),
    0x70B8: ('LOAD', 'LOAD_FIELD_ADDR_B（pop base push field far 位址）'),
    0x19E9: ('LOAD', 'LOAD_ERL（push 0+push [DD8] Long，LOAD_ERR 同族）'),
})

def vb23_token_semantics(version, tok):""")
# 2) 渲染：Mid$ 二引數（長度省略）
rep("""        elif m == "MID_ASSIGN_STMT":""",
"""        elif m == "MID_ASSIGN_STMT_2ARG":
            # v28-E id138：堆疊 start,source,target_ref（長度 -1 常數）
            target = pop("mid_assign2")
            source = pop("mid_assign2")
            start = pop("mid_assign2")
            stats["mid_assign"] += 1
            return f"Mid$({target}, {start}) = {source}"
        elif m == "MID_ASSIGN_STMT":""")
# 3) 渲染：Erl
rep("""        elif m == "LOAD_ERR":""",
"""        elif m == "LOAD_ERL":
            push("Erl", 2)
            stats["erl_load"] += 1
        elif m == "LOAD_ERR":""")
# 4) 渲染：陣列 Long 元素（base 在堆疊頂，operand=[dim,desc]）
rep("""        # --- 陣列存取（非呼叫；operand=[維度, 描述子]）---""",
"""        elif m in ("LOAD_ARRAY_ELEM_LONG_B", "STORE_ARRAY_ELEM_LONG_B"):
            # v28-E VB2 kind13/14 08：堆疊 [.., val?, idx.., base]
            _dim = ops[0] if ops and ops[0] <= 8 else 1
            _base = pop("array_base")
            _idx = [pop("array_idx") for _ in range(_dim)]
            if m.startswith("LOAD"):
                push(f"{_base}({', '.join(reversed(_idx))})", 2)
            else:
                _val = pop("array_val")
                return (f"{_base}({', '.join(reversed(_idx))})"
                        f" = {_val}")
        # --- 陣列存取（非呼叫；operand=[維度, 描述子]）---""")
# 5) 渲染：field 位址
rep("""        elif m == "LOAD_FIELD_STRING":""",
"""        elif m == "LOAD_FIELD_ADDR_B":
            _base = pop("field_addr_base")
            push(f"{_base}.field_{ops[0]:04x}" if ops
                 else f"{_base}.field", 2)
            stats["load_field_addr_b"] += 1
        elif m == "LOAD_FIELD_STRING":""")
# 6) 渲染：GET_PROP_DESC_D（彈 prop 參照+索引 0，push 物件參照）
rep("""        elif m in _VB23_PROP_RESOLVE:""",
"""        elif m == "GET_PROP_DESC_D":
            _target = pop("prop_desc_d")
            pop("prop_desc_d_idx")
            push(_target, 2)
            stats["get_prop_desc_d"] += 1
        elif m in _VB23_PROP_RESOLVE:""")
open(p,'w',encoding='utf-8').write(s)
print('edits ok')
