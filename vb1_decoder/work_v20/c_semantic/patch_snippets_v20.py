#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二十輪 C patch 片段（未套用主檔；副本驗證見 verify_patch_v20.py）。

P1 E_SINGLE_CONST_BITS 建模修正（renderer，vb1_decoder.py
   PUSH_SINGLE_CONST_ 分支，約 line 11924）：
   handler 為 mov bx,imm; fild word ptr cs:[bx]（VBRUN200 seg23
   0x3614 起、VBRUN300 seg25 0x379a 起，bx 指向 int16 常數表
   [2,3,4,...,10]），v11 gen_patch 誤讀 cs:[bx] dword 當 IEEE
   float bits，後綴=(n+1)<<16|n。修正：後綴 hi=lo+1 時值=lo，
   渲染 f"{lo}#"；其餘形狀維持 float 解碼（語料無此形）。
   影響：收集池 restored 37 句字面值更正，restored 計數不變。

P2 E_EXPR_OPERAND_LOST 守衛（_vb23_pseudo_proc 敘述迴圈，
   partial 判定前）：有 rendered_parts 且敘述結束堆疊殘留
   >=2、且殘留非全為模型 artifact（'0' 回傳槽/call:/select_expr）
   時 reasons["expr_operand_lost"]+=1 降 partial。
   理由：resid=1 多為 IF_BRANCH_DUP/回傳槽/Select dup 合法延續
   （普查 713 句不動）；resid>=2 普查 26 句中 24 句為運算元
   遺失形狀（複合 Or 條件、Get/Put 形 LOAD/STORE_DESC_*_B/C
   field 遺失、字串串接截斷、desc_????），2 句 artifact 豁免。
   長期建模（複合條件合併、desc dword/word field operand 定案）
   未解前先誠實降級，分母不變。

P3 Exit 歧義守衛補洞（step() EXIT_BRANCH 分支）：落點 tgt 指向
   程序 epilogue（PROC_EPILOGUE 前 BOS0 起，落點程序尾，Exit
   For/Do 與 Exit Sub/Function 不可區分；實測 4 例 tgt 皆為
   epilogue-2）時 reasons["exit_ambiguous"]+=1。
   現況 R9 文字守衛在 record 階段看不到結構化階段才產生的
   "Exit For/Sub/Function ' kind3c 落點程序尾" 文字，4 句漏降。
"""
import re, struct

# --- P1 renderer 片段（取代既有 PUSH_SINGLE_CONST_ 分支本體）---
def push_single_const_text(mnemonic):
    bits = int(mnemonic.rsplit("_", 1)[1], 16)
    lo = bits & 0xFFFF
    if lo >= 0x8000:
        lo -= 0x10000
    hi = (bits >> 16) & 0xFFFF
    if hi == lo + 1:
        # fild word cs:[bx] 常數表 int16（見檔頭 P1 證據）
        return f"{lo}#"
    val = struct.unpack("<f", struct.pack("<I", bits))[0]
    return repr(val) + "#"

# --- P2 守衛判定（純函式，供整合與自檢）---
_ARTIFACT = ("0", "select_expr")
def expr_operand_lost(rendered_parts, stack, prev_depth):
    resid = stack[prev_depth:]
    if not rendered_parts or len(resid) < 2:
        return False
    return not all(x in _ARTIFACT or x.startswith("call:") for x in resid)

# --- P3 守衛判定 ---
def exit_ambiguous(tgt, epilogue_off):
    return tgt is not None and epilogue_off is not None and tgt >= epilogue_off - 2

if __name__ == "__main__":
    cases = [
        (push_single_const_text("PUSH_SINGLE_CONST_00030002"), "2#"),
        (push_single_const_text("PUSH_SINGLE_CONST_00050004"), "4#"),
        (push_single_const_text("PUSH_SINGLE_CONST_00090008"), "8#"),
        (expr_operand_lost(["If (x)"], ["a", "Sgn(b)", "(c Or Sgn(d))"], 0), True),
        (expr_operand_lost(["If (x)"], ["0"], 0), False),
        (expr_operand_lost(["x = 1"], ["0", "0"], 0), False),
        (expr_operand_lost(["If (x)"], ["call:f()", "call:g()"], 0), False),
        (expr_operand_lost([], ["a", "b"], 0), False),
        (exit_ambiguous(0x465A, 0x465C), True),
        (exit_ambiguous(0x5100, 0x5F00), False),
        (exit_ambiguous(None, 0x5F00), False),
    ]
    for got, want in cases:
        assert got == want, (got, want)
    print(f"patch_snippets_v20 self-check {len(cases)}/{len(cases)} PASS")
