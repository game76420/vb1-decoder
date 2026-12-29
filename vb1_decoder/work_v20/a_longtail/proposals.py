#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二十輪 A：unknown/family 長尾逐 token 提案產生器（靜態證據分類）。

輸入 signed.json（census+模板+handler path 簽名），輸出 proposals.json。
每條提案：ver/token/occ/mnemonic/tier(A 證據足可計 restored /
B 推定明標不計 / F operand 假 token 不標籤)/oplen override/證據類。
規則順序：手動定案表 > body_known 收斂 > 陣列尾形 > desc/field 尾形 >
prop_idx > dispatch id 定案表 > dispatch guess > 跨版同 token（head 相似）>
其餘 Tier B guess（堆疊模型僅供渲染）或未解。
"""
import collections
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
signed = json.load(open(os.path.join(HERE, "signed.json")))

# (ver, token) -> (mnemonic, tier, oplen_override, 證據)
MANUAL = {
    # --- VB2 手動定案（handler/thunk 反組譯，見 report.md）---
    (2, 0x2950): ("TEXT_WIDTH_FN", "A", 2, "掃行測寬+USER extent，尾 inc si x2 跳 operand 旗標字"),
    (2, 0x28E3): ("TEXT_HEIGHT_FN", "A", 2, "數行數*字高，尾 inc si x2 跳 operand 旗標字"),
    (2, 0x19B4): ("LOAD_ERR", "A", None, "push ss:[0DF0]（Err 全域，鄰 19BD pop 存回）"),
    (2, 0x4137): ("VARIANT_NOT", "A", None, "Variant 堆疊 dword not（同 VB3 42D3 形）"),
    (2, 0x3AB7): ("FCMP_GT", "A", None, "call FPU 比較，ja 回 -1"),
    (2, 0x3ACA): ("FCMP_GE", "A", None, "call FPU 比較，jae 回 -1"),
    (2, 0x3ADD): ("FCMP_LE", "A", None, "call FPU 比較，ja 回 0 否則 -1"),
    (2, 0x3AF0): ("FCMP_LT", "A", None, "call FPU 比較，jb 回 -1（舊 DISPATCH_155_GUESS 更正）"),
    (2, 0x3C4C): ("STR_GE_CMP", "A", None, "call 字串比較 3BED，jae 回 -1（同 3C55/3C5E 族）"),
    (2, 0x5DC5): ("ARG_FRAME_STORE_B", "A", None, "frame 槽 pop dword 存入+push ds:ax（同 v19 ARG_FRAME_STORE 形）"),
    (2, 0x35BA): ("OPEN_FILE_LEN", "A", None, "lods push 記錄長，dispatch id107 Open（無 push -1 形）"),
    (2, 0x09C2): ("ERASE_ARRAY_DESC", "A", None, "dispatch id4 Erase（thunk 定案+跨版同 token）"),
    (2, 0x50FB): ("KILL_STMT", "A", None, "dispatch id102 thunk DOS AH=41 刪檔+4F 萬用字元迴圈=Kill"),
    (2, 0x5107): ("NAME_STMT", "A", None, "dispatch id106 thunk DOS AH=56 改名，lret 8=Name As"),
    (2, 0x5081): ("CHDRIVE_STMT", "A", None, "dispatch id78 thunk 取首字元 DOS AH=0E 選磁碟=ChDrive"),
    (2, 0x681A): ("LCASE_FN", "A", None, "dispatch id17 thunk xor dx 走 AnsiLower（id41 UCase 對照）"),
    (2, 0x0AEF): ("UBOUND_FN", "A", None, "push 1 維度 dispatch id40 thunk 回 lower+count-1=UBound"),
    (2, 0x0AF4): ("UBOUND_FN_DIM", "A", None, "dispatch id40 入口（維度已在堆疊）"),
    (3, 0x0AEF): ("UBOUND_FN", "A", None, "push 1 維度 dispatch id40=UBound"),
    (2, 0x686A): ("MID_FN_2ARG", "A", None, "push 0/dec/push -1 長度省略 dispatch id10 Mid$"),
    (2, 0x53BD): ("PRINT_ITEM_VARIANT", "A", None, "pop tag jmp Print 分派表（同 60A4 形）"),
    (2, 0x539E): ("PRINT_ITEM_VARIANT", "A", None, "pop tag jmp Print 分派表"),
    (3, 0x6012): ("PRINT_ITEM_VARIANT", "A", None, "pop tag jmp Print 分派表"),
    (2, 0x5458): ("PRINT_TAB_GUESS", "B", None, "Print al62，Tab/Spc 推定未證"),
    (3, 0x613F): ("PRINT_TAB_GUESS", "B", None, "Print al62，Tab/Spc 推定未證"),
    (2, 0x5416): ("PRINT_EMPTY_SEMI_GUESS", "B", None, "push 0,0 al78 Print 空字串分號推定"),
    (3, 0x60FD): ("PRINT_EMPTY_SEMI_GUESS", "B", None, "push 0,0 al78 Print 空字串分號推定"),
    (2, 0x40DC): ("VARIANT_UNARY_GUESS", "B", None, "Variant 一元運算 far stub，身分未證"),
    (2, 0x6A15): ("FORMAT_VARIANT_GUESS", "B", None, "Variant->字串格式轉換推定"),
    (2, 0x6826): ("LOAD_VARIANT_DESC_B", "A", None, "add sp,4 棄位址，push 0/operand desc/型別3"),
    (2, 0x5C9D): ("ARG_FRAME_STORE_C", "A", None, "call frame 解析 operand=[槽,序]，引數框存入 identity"),
    (2, 0x1A8C): ("FOR_LONG_SETUP_B", "A", None, "operand=[frame,desc,label] Long For 設定（pop limit/start）"),
    (2, 0x4B7A): ("GET_PROP_IDX_D", "A", None, "inc si x2 lods desc，索引預設屬性 get"),
    (2, 0x69F0): ("STACK_CLEANUP_GUESS", "B", None, "pop 暫存清理推定"),
    (2, 0x3559): ("FILE_INPUT_VAR_GUESS", "B", None, "檔案輸入 typed 陣列變體推定"),
    (2, 0x6838): ("COERCE_VARIANT_LONG_B", "A", 2, "pop tag 表分派轉 Long（push 型別3 尾），operand 型別字 inc si 跳過"),
    (2, 0x1FAA): ("ON_ERROR_GOTO_B", "A", None, "lods 標籤位址 push 錯誤鏈 jmp 標籤=On Error GoTo"),
    (2, 0x0F52): ("PRECISION_ROUND", "A", None, "fldcw 單精度控制+fadd/fsub 常數捨入 identity"),
    (2, 0x0F8D): ("SINGLE_TO_LONG_FRAME", "A", None, "sub sp,4 fistl [bx] Single->Long 存槽 identity"),
    (2, 0x37B8): ("LONG_MUL", "A", None, "pop4/push4 farcall seg57:1A08 Long 乘（上下文 *65536）"),
    (2, 0x379E): ("LONG_DIV", "A", None, "pop4/push4 farcall seg57:1AA2 Long 除（上下文 /256）"),
    (3, 0x3924): ("LONG_DIV", "A", None, "pop4/push4 farcall Long 除"),
    (2, 0x608A): ("OBJECT_ASSIGN_GUESS", "B", None, "vtable 物件指派推定"),
    (2, 0x2F95): ("STORE_RECORD_DESC", "A", None, "rep movsb 記錄複製存入 desc"),
    (2, 0x53C7): ("PRINT_ITEM_SINGLE", "A", None, "ax=173 fstp Single Print 項目"),
    (2, 0x53B6): ("PRINT_ITEM_SINGLE", "A", None, "fstp Single Print 項目變體"),
    # --- VB3 手動定案 ---
    (3, 0x4EA9): ("GET_PROP_IDX_D", "A", 4, "dx=1 入口，49E0 讀 es:[si+2]、4EEA lods+add si,2，operand=[dim,desc]"),
    (3, 0x4EC0): ("GET_PROP_IDX_D", "A", 4, "dx=1 入口同 4EA9 形，operand=[dim,desc]"),
    (3, 0x6298): ("CALL_PROC_C", "A", 4, "kind 入口鏈收斂 62A7，inc si x2+lods operand=[nargs,slot]"),
    (3, 0x62A1): ("CALL_PROC_C", "A", 4, "kind 入口鏈收斂 62A7，operand=[nargs,slot]"),
    (3, 0x629B): ("CALL_PROC_C", "A", 4, "kind 入口鏈收斂 62A7，operand=[nargs,slot]"),
    (2, 0x55B4): ("CALL_PROC_C", "A", 4, "kind 入口收斂 55C0 間接呼叫"),
    (3, 0x67A2): ("EXPR_MARK", "A", None, "handler 純 NEXT identity"),
    (2, 0x5AA2): ("EXPR_MARK", "A", None, "handler 純 NEXT identity"),
    (2, 0x0E72): ("EXPR_MARK", "A", None, "handler 純 NEXT identity"),
    (3, 0x3761): ("EXPR_MARK", "A", None, "mov ax kind 鏈收斂 NEXT identity"),
    (3, 0x613F): ("PRINT_TAB_GUESS", "B", None, "Print al62 推定"),
    (3, 0x609D): ("PRINT_ITEM_SINGLE", "A", None, "ax=184 fstp Single Print 項目"),
    (3, 0x0DFA): ("LOAD_PICTURE_FN", "A", 4, "lods x2 farcall 載圖（跨版同 token+handler 形）"),
    (3, 0x6834): ("DOUBLE_ARG_FRAME_B", "A", None, "sub sp,8 fstpl [bx] Double 引數框 identity"),
    (3, 0x6AC5): ("ARG_FRAME_STORE_B", "A", None, "frame 槽 pop dword 存入 identity"),
    (3, 0x4841): ("VARIANT_BOOL", "A", None, "pop tag 型別分派轉布林（tag8 字串轉數值測零）"),
    (3, 0x3B51): ("LONG_TO_BOOL", "A", None, "call Long 測零 je push 0"),
    (3, 0x10D7): ("COERCE_VARIANT_INT_B", "A", None, "bx=1009 pop tag 表分派 Variant->Integer"),
    (3, 0x7A26): ("OBJECT_RELEASE_GUESS", "B", None, "vtable+10 release 物件清理推定"),
    (3, 0x4A08): ("PUSH_NULL_OBJECT", "A", None, "push 0,push 0 空物件參照"),
    (3, 0x0E9D): ("CURRENCY_OP_GUESS", "B", None, "pop ax farcall Currency 運算推定"),
    (3, 0x3CB0): ("CURRENCY_CMP_GUESS", "B", None, "farcall Currency 比較方向未定"),
    (3, 0x3CC4): ("CURRENCY_CMP_GUESS", "B", None, "farcall Currency 比較方向未定"),
    (3, 0x3D0D): ("CURRENCY_CMP_GUESS", "B", None, "farcall Currency 比較方向未定"),
    (3, 0x3CFC): ("CURRENCY_CMP_GUESS", "B", None, "farcall Currency 比較方向未定"),
    (3, 0x3A63): ("LONG_ADD_GUESS", "B", None, "farcall Long 加減方向未定"),
    (3, 0x0EFD): ("CURRENCY_FROM_DOUBLE", "A", None, "fmul 常數 fistp qword Double->Currency identity"),
    (3, 0x1139): ("CURRENCY_TO_DOUBLE", "A", None, "fild qword fdiv 常數 Currency->Double identity"),
    (3, 0x7535): ("VARIANT_COERCE_GUESS", "B", None, "Variant 轉換推定"),
    (3, 0x472C): ("TABLE_DISPATCH_GUESS", "B", None, "pop tag 表分派推定"),
    (3, 0x4BC0): ("TABLE_DISPATCH_GUESS", "B", None, "pop tag 表分派推定"),
    (3, 0x7564): ("LCASE_FN", "A", None, "dispatch id17 LCase$"),
    (3, 0x5407): ("NAME_STMT", "A", None, "dispatch id106 Name As"),
    (3, 0x5381): ("CHDRIVE_STMT", "A", None, "dispatch id78 ChDrive"),
    (2, 0x4705): ("BOS_OP", "A", None, "inc si x2 跳 operand 字+dec 事件計數，BOS 敘述邊界"),
    (2, 0x0813): ("MARK_ARRAY_DEREF", "A", None, "ax=1A 陣列解參照標記（同 VB3 0816 本體）"),
    (3, 0x0813): ("MARK_ARRAY_DEREF", "A", None, "ax=1A 收斂 0816 本體"),
    (2, 0x0808): ("MARK_ARRAY_DEREF", "A", None, "陣列解參照標記入口"),
    (3, 0x0808): ("MARK_ARRAY_DEREF", "A", None, "陣列解參照標記入口"),
    (2, 0x07E0): ("MARK_ARRAY_DEREF", "A", None, "陣列解參照標記入口"),
    (3, 0x07E0): ("MARK_ARRAY_DEREF", "A", None, "陣列解參照標記入口"),
    (2, 0x5D02): ("ARG_FRAME_GUESS", "B", None, "method/引數框變體推定"),
    (3, 0x6AE2): ("ARG_FRAME_GUESS", "B", None, "引數框變體推定"),
    (3, 0x6B1B): ("ARG_FRAME_GUESS", "B", None, "引數框變體推定"),
    (3, 0x43F9): ("VARIANT_OP_GUESS", "B", None, "Variant 運算表入口推定"),
    (3, 0x43E8): ("VARIANT_OP_GUESS", "B", None, "Variant 運算表入口推定"),
    (3, 0x7731): ("MID_ASSIGN_GUESS", "B", None, "Mid$ 指派省略長度推定"),
    (2, 0x47FC): ("BOS_OP", "A", None, "add si,6 dec 事件計數 BOS 邊界"),
    (2, 0x4714): ("BOS_OP", "A", None, "add si,6 dec 事件計數 BOS 邊界"),
    (3, 0x48BE): ("BOS_OP", "A", None, "add si,6 dec 事件計數 BOS 邊界"),
    (2, 0x19BD): ("STORE_ERR", "A", None, "pop ax 存 ss:[0DF0] Err"),
    (2, 0x3C67): ("STR_LE_CMP", "A", None, "call 字串比較 jbe 回 -1"),
    (2, 0x3ADA): ("FCMP_LE", "A", None, "FPU 比較入口 ja 回 0 否則 -1"),
    (2, 0x5382): ("PRINT_ITEM_DOUBLE", "A", None, "ax=177 fstp qword Print 項目"),
    (3, 0x7A0A): ("OBJECT_RELEASE_GUESS", "B", None, "物件清理 kind 入口推定"),
    (3, 0x7A11): ("OBJECT_RELEASE_GUESS", "B", None, "物件清理 kind 入口推定"),
    (3, 0x7A1F): ("OBJECT_RELEASE_GUESS", "B", None, "物件清理 kind 入口推定"),
    (2, 0x1FC6): ("ON_ERROR_GUESS", "B", None, "錯誤鏈操作推定"),
    (3, 0x1FE2): ("ON_ERROR_GUESS", "B", None, "錯誤鏈操作推定"),
}
FAKE = {(2, 0x4000), (3, 0x4000), (2, 0x0212), (2, 0x022E), (2, 0x065A)}

# dispatch id 定案（thunk 證據，見 report.md）；其餘 id 一律 Tier B guess
DISPATCH_A = {
    4: "ERASE_ARRAY_DESC", 17: "LCASE_FN", 40: "UBOUND_FN",
    78: "CHDRIVE_STMT", 102: "KILL_STMT", 106: "NAME_STMT",
}


def kind_of(e):
    """entry 鏈 ax kind 低 byte（0E load / 0F store 等）。"""
    for s in e.get("entry") or []:
        if s.startswith("ax="):
            try:
                return int(s[3:], 16) & 0xFF
            except ValueError:
                pass
    path = e.get("path") or []
    for p in path[:3]:
        if p.startswith("MOV_R0="):
            try:
                return int(p[7:], 16) & 0xFF
            except ValueError:
                pass
    return None


def array_tail(e):
    path = e.get("path") or []
    joined = " ".join(path)
    kind = kind_of(e)
    if "DISPATCH_ID31" in joined:
        return "STORE_ARRAY_STRING", "A", "元素位址+dispatch id31 字串指派"
    if "DISPATCH_ID20" in joined:
        return "STORE_ARRAY_STRING", "A", "元素位址+dispatch id20 定長字串存入"
    if "DISPATCH_ID18" in joined:
        return "LOAD_ARRAY_STRING_GUESS", "B", "dispatch id18 字串元素 load 推定"
    if "X87_D9_07" in joined:
        return "LOAD_ARRAY_ELEM_SINGLE", "A", "元素解析後 fld dword [bx]"
    if "X87_DD_03" in joined:
        return "LOAD_DESC_DOUBLE_LOCAL", "A", "fld qword [bp+di]"
    if "X87_D9_03" in joined:
        return "LOAD_DESC_SINGLE_LOCAL", "A", "fld dword [bp+di]"
    if "X87_DD_07" in joined:
        return "LOAD_ARRAY_ELEM_DOUBLE", "A", "元素解析後 fld qword [bx]"
    if "X87_D9_1F" in joined:
        return "STORE_ARRAY_ELEM_SINGLE", "A", "元素解析後 fstp dword [bx]"
    if "X87_DD_1F" in joined:
        return "STORE_ARRAY_ELEM_DOUBLE", "A", "元素解析後 fstp qword [bx]"
    if "one_byte:f3a4" in joined:
        return "STORE_ARRAY_RECORD", "A", "rep movsb 記錄元素複製存入"
    if any(p.startswith("JMP_RM@") for p in path):
        if kind == 0x0F:
            return "STORE_ARRAY_TYPED", "A", "kind0F 型別表分派元素存入"
        return "LOAD_ARRAY_ELEM_VARIANT", "A", "kind0E 型別表分派 Variant 元素 load"
    tail = path[-6:]
    if "POP_RM_07" in tail and "POP_RM_47" in tail:
        if "grp1_imm8:83c304" in joined:
            return "STORE_ARRAY_ELEM_CURRENCY", "A", "add bx,4 後 pop dword Currency 元素存入"
        return "STORE_ARRAY_ELEM", "A", "pop [bx]/pop [bx+2] dword 元素存入"
    if tail.count("PUSH_RM_77") >= 2:
        return "LOAD_ARRAY_ELEM_CURRENCY", "A", "push [bx+6]/[bx+4]/[bx+2]/[bx] Currency 元素 load"
    if "PUSH_RM_77" in tail and "PUSH_RM_37" in tail:
        return "LOAD_ARRAY_ELEM_LONG", "A", "push [bx+2]/push [bx] dword 元素 load"
    if "PUSH_R2" in tail and "PUSH_R3" in tail:
        return "LOAD_ARRAY_ELEM_ADDR_B", "A", "push dx,bx 元素 far 位址"
    if "POP_RM_07" in tail:
        return "STORE_ARRAY_ELEM_INT", "A", "pop [bx] Integer 元素存入"
    if "PUSH_RM_37" in tail:
        return "LOAD_ARRAY_ELEM_INT", "A", "push [bx] Integer 元素 load"
    if any(p.startswith("BAD@") for p in path):
        # 簽名 walker 遇 0F 停；handler 為 kind0E/0F 元素解析入口
        if kind == 0x0F:
            return "STORE_ARRAY_TYPED", "A", "kind0F 元素解析入口（型別檢查 je 尾）"
        return "LOAD_ARRAY_ELEM_VARIANT", "A", "kind0E 元素解析入口（型別檢查 je 尾）"
    return None


def desc_tail(e):
    path = e.get("path") or []
    joined = " ".join(path)
    if path == ["NEXT"]:
        return "EXPR_MARK", "A", "handler 純 NEXT identity"
    if "DISPATCH_ID31" in joined:
        return "STORE_DESC_STRING", "A", "push desc dword+dispatch id31 字串指派"
    if "DISPATCH_ID18" in joined:
        return "LOAD_FIELD_STRING_GUESS", "B", "dispatch id18 推定"
    if "X87_DD_03" in joined:
        return "LOAD_DESC_DOUBLE_LOCAL", "A", "fld qword [bp+di]"
    if "X87_D9_03" in joined:
        return "LOAD_DESC_SINGLE_LOCAL", "A", "fld dword [bp+di]"
    if "X87_DD_07" in joined:
        if "modrm_op:8b3f" in joined and "368e1e" not in joined:
            return "LOAD_DESC_DOUBLE_LOCAL", "A", "fld qword [bp+di]"
        return "LOAD_DESC_DOUBLE", "A", "fld qword [bx] desc"
    if "X87_D9_07" in joined:
        return "LOAD_DESC_SINGLE", "A", "fld dword [bx] desc"
    if "X87_D9_1F" in joined:
        return "STORE_DESC_SINGLE", "A", "fstp dword [bx] desc"
    if "X87_DD_1F" in joined:
        if e["template"] == "field_store":
            return "STORE_FIELD_DOUBLE", "A", "fstp qword field"
        return "STORE_DESC_DOUBLE", "A", "fstp qword [bx] desc"
    if "X87_DD_1B" in joined:
        return "STORE_LOCAL_CURRENCY", "A", "fistp qword [bp+di]"
    if "one_byte:f3a4" in joined:
        return "STORE_RECORD_DESC", "A", "rep movsb 記錄複製"
    tail = path[-6:]
    if tail.count("PUSH_RM_73") >= 2:
        return "LOAD_DESC_CURRENCY", "A", "push [di+2]x3/push [di] Currency desc load"
    if "POP_RM_03" in tail and "POP_RM_43" in tail:
        return "STORE_LOCAL_VARIANT_C", "A", "pop [bp+di]+2/+4/+6 Variant 存入"
    if "POP_RM_07" in tail and tail.count("POP_RM_47") >= 2:
        return "STORE_DESC_VARIANT_C", "A", "pop desc Variant 四字"
    if "POP_RM_07" in tail and "POP_RM_47" in tail:
        if e["template"] == "field_store":
            return "STORE_FIELD_DWORD", "A", "pop field dword"
        return "STORE_DESC_DWORD", "A", "pop [bx]/pop [bx+2] desc dword"
    if "loop:e30a" in joined or "loop:e308" in joined:
        if "POP_R3" in joined:
            return "LOAD_FIELD_DWORD", "A", "pop base+offset push field dword"
        return "LOAD_DESC_DWORD", "A", "push [bx+2]/push [bx] desc dword"
    if "PUSH_RM_77" in tail and "PUSH_RM_37" in tail:
        return "LOAD_DESC_CURRENCY_B", "A", "push [bx+2]...push [bx] Currency desc"
    if "PUSH_R30" in joined and "PUSH_R3" in joined:
        return "LOAD_DESC_VARIANT_REF", "A", "push seg/[bx]/[bx-2] Variant 參照"
    if "034706" in joined:  # add bx,[bp+6] field 位址計算
        return "FIELD_ADDR", "A", "field 位址計算 identity（pop ax/push ax）"
    return None


def head_similar(a, b):
    if not a or not b:
        return False
    ba = bytes.fromhex(a) if isinstance(a, str) else bytes(a)
    bb = bytes.fromhex(b) if isinstance(b, str) else bytes(b)
    n = min(len(ba), len(bb), 24)
    if n < 8:
        return False
    same = sum(1 for i in range(n) if ba[i] == bb[i])
    return same >= n - 4


proposals = []
for e in signed:
    ver, tok = int(e["ver"]), int(e["token"], 16)
    occ = e["occ"]
    prop = None
    if (ver, tok) in FAKE:
        prop = (None, "F", None, "operand假token",
                "前 token operand 長度不足產生的假 token，修 operand 後消失")
    elif (ver, tok) in MANUAL:
        mn, tier, oplen, ev = MANUAL[(ver, tok)]
        prop = (mn, tier, oplen, "手動定案", ev)
    elif e["template"] == "body_known" and e["proposal"]:
        mn = e["proposal"]
        tier = "B" if mn.endswith("_GUESS") else "A"
        prop = (mn, tier, None, "kind入口收斂本體",
                f"入口鏈 {e.get('entry')} 收斂本體 {e.get('body')}")
    elif e["template"] == "array_elem":
        r = array_tail(e)
        if r:
            prop = (r[0], r[1], None, "陣列元素尾形", r[2])
    elif e["template"] in ("desc_load_store", "lods_operand",
                           "field_load", "field_store"):
        r = desc_tail(e)
        if r:
            prop = (r[0], r[1], None, "desc/field尾形", r[2])
    elif e["template"] == "prop_idx":
        oplens = e.get("oplens") or {}
        oplen = 4 if oplens.get("0") else None
        prop = ("GET_PROP_IDX_D", "A", oplen, "索引屬性形",
                "dx=1 入口 prop idx 解析，operand=[dim,desc]")
    elif e["template"] == "dispatch_id" and e["proposal"]:
        # proposal 形如 DISPATCH_40_GUESS / OPEN_FILE / MID_FN
        note = e.get("note") or ""
        did = None
        for part in note.replace(";", " ").split():
            if part.startswith("id") and part[2:].isdigit():
                did = int(part[2:])
        if did in (20, 31) and "LODS" in " ".join(e.get("path") or []):
            prop = ("STORE_DESC_STRING", "A", None, "dispatch字串指派",
                    f"lods desc push dword dispatch id{did} 字串指派")
        elif did in DISPATCH_A:
            prop = (DISPATCH_A[did], "A", None, "dispatch thunk定案",
                    f"dispatch id{did} thunk 證據")
        elif e["proposal"].endswith("_GUESS"):
            prop = (e["proposal"], "B", None, "dispatch未定案",
                    f"dispatch id{did} 身分未證")
        else:
            prop = (e["proposal"], "B", None, "dispatch模板推定",
                    f"dispatch id{did} 模板提案未逐一驗證，降 Tier B")
    if prop is None and e["template"] in (
            "push_const", "fpu_unary", "bos_entry", "cleanup",
            "branch", "field_load", "field_store") and e["proposal"] \
            and e["tier"] == "A":
        mn = {"PUSH_SINGLE_CONST": "PUSH_SINGLE_VALUE",
              "PUSH_SINGLE_INLINE": "PUSH_SINGLE_INLINE_VALUE",
              "BOS": "BOS_ENTRY"}.get(e["proposal"], e["proposal"])
        prop = (mn, "A", None, "模板尾形定案", e.get("note") or "")
    if prop is None and (tok < 0x0100 or 0x8000 <= tok < 0x8100):
        prop = (None, "F", None, "operand假token",
                "前 token operand 長度不足產生的假 token，修 operand 後消失")
    if prop is None and e.get("other_mnemonic") and \
            not e["other_mnemonic"].endswith(("_GUESS", "_FAMILY")) and \
            head_similar(e.get("head"), e.get("other_head")):
        prop = (e["other_mnemonic"], "A", None, "跨版同token",
                "另一版同 token 已定案且 handler head 相似")
    if prop is None:
        # operand 假 token：低位址/80xx 且 prev 為單一未知族
        if tok < 0x0100 or 0x8000 <= tok < 0x8100:
            prop = (None, "F", None, "operand假token",
                    "前 token operand 長度不足產生的假 token，修 operand 後消失")
        elif e["proposal"] and e["proposal"].endswith("_GUESS"):
            prop = (e["proposal"], "B", None, "模板推定", e.get("note") or "")
        else:
            prop = (None, "U", None, "未解", e.get("note") or e["template"])
    mn, tier, oplen, cls, ev = prop
    proposals.append({
        "ver": ver, "token": e["token"], "occ": occ,
        "kind": e["kind"], "family": e.get("family_mnemonic"),
        "template": e["template"], "mnemonic": mn, "tier": tier,
        "oplen_override": oplen, "class": cls, "evidence": ev,
        "samples": e.get("samples"), "groups": e.get("groups"),
    })

# 已知 token 更正（不在 census bad 清單內，operand 長度錯誤產生假 token）
EXTRA = [
    {"ver": 2, "token": "64D4", "occ": 0, "kind": "known_relabel",
     "mnemonic": "LOAD_ARRAY_ELEM_DWORD", "tier": "A", "oplen_override": 4,
     "class": "operand長度更正",
     "evidence": "call 63F4/63F9 陣列解析 lods dim+desc，舊標 LOAD_DESC_DWORD_B oplen0 產生 0001 假 token"},
    {"ver": 2, "token": "659F", "occ": 0, "kind": "known_relabel",
     "mnemonic": "STORE_ARRAY_ELEM_INT", "tier": "A", "oplen_override": 4,
     "class": "operand長度更正",
     "evidence": "call 63F9 lods dim+desc 後 pop [bx]，舊標 STORE_DESC_WORD_C oplen2 產生 022E/065A 假 token"},
    {"ver": 2, "token": "6587", "occ": 0, "kind": "known_relabel",
     "mnemonic": "LOAD_ARRAY_ELEM_ADDR_B", "tier": "A", "oplen_override": 4,
     "class": "operand長度更正",
     "evidence": "call 63F9 lods dim+desc 後 push ds,bx 元素位址，舊 oplen2"},
    {"ver": 2, "token": "3AF0", "occ": 0, "kind": "known_relabel",
     "mnemonic": "FCMP_LT", "tier": "A", "oplen_override": None,
     "class": "已知標籤更正",
     "evidence": "call FPU 比較 jb 回 -1，舊 DISPATCH_155_GUESS 誤名"},
]
proposals.extend(EXTRA)

json.dump(proposals, open(os.path.join(HERE, "proposals.json"), "w"),
          ensure_ascii=False, indent=1)

agg = collections.Counter()
for p in proposals:
    agg[(p["tier"], p["class"])] += p["occ"]
    agg[("distinct", p["tier"])] += 1
print("tier occ (census 含 BOS family):")
for tier in "ABFU":
    occ = sum(p["occ"] for p in proposals if p["tier"] == tier)
    n = sum(1 for p in proposals if p["tier"] == tier)
    print(f"  Tier {tier}: {occ} occ / {n} distinct")
print("\nby class:")
for (tier, cls), occ in sorted(agg.items()):
    if tier != "distinct":
        print(f"  {tier} {cls}: {occ}")
print("\nTier U top:")
for p in sorted([p for p in proposals if p["tier"] == "U"],
                key=lambda x: -x["occ"])[:30]:
    print(f"  VB{p['ver']} {p['token']} occ={p['occ']} {p['template']} {p['evidence']}")
print("\nTier B top:")
for p in sorted([p for p in proposals if p["tier"] == "B"],
                key=lambda x: -x["occ"])[:20]:
    print(f"  VB{p['ver']} {p['token']} occ={p['occ']} {p['mnemonic']}")
