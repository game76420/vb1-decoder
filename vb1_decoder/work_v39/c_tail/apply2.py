#!/usr/bin/env python3
"""第三十九輪 C 第二批：Tier B 定案套用（只改本目錄 vb1_decoder.py）。"""
import os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vb1_decoder.py")
src = open(P, encoding="utf-8").read()

def rep(old, new, n=1):
    global src
    c = src.count(old)
    assert c == n, (c, old[:120])
    src = src.replace(old, new)

# --- 標籤定案區塊：插在 vb23_token_semantics 定義前，覆寫舊 GUESS 標 ---
anchor = "\ndef vb23_token_semantics(version, tok):"
block = '''
# --- 第三十九輪 C 第二批：Tier B 猜測身分定案 ---
# 證據：runtime handler 靜態反組譯（dis_guess1-6.log、
# dis_curdir.log，只讀不執行）+ 全語料 context harvest
# （harvest_v38.json/guess_ctx.log）。僅定案證據閉合者；
# 其餘維持 *_GUESS Tier B 明標、不計 restored（見 report.md）。
# VB2：3524 dispatch id126（inline byte 7d+1，call 6C07 後
# Variant 型別檢查迴圈，恆在 FILE_INPUT_SETUP..END 間消費
# farref/陣列元素目標，同 id123/124/127/134 Input # 變數族）；
# 19E1 dispatch id26（fstps Single 引數、call 6BDA、inline
# byte 19+1、fld Single 回傳，Int(Rnd*n) 語境，同 VB3 19FB
# RND_FN_ARG）；4FDF dispatch id8（call 6BEE、inline byte
# 07+1，字串字面值->String/Variant，同 VB3 52A9 ENVIRON_FN
# 已定案）；4FEB Shell 本體入口（push 2、ax=121、call 7094、
# lcall ffff:030a，舊 SHELL_FN 標中段 4FF0，編譯器實際 emit
# 前段 4FEB；堆疊 [style,cmd]，cmd 在頂）；535E/5364 Print
# 整數項目（mov al,75/76 jmp 53D2；al75 同 VB3 6045
# PRINT_ITEM_INT_SEMI 分號形，al76 分隔符形未定案、比照
# al6c PRINT_ITEM_INT_B 渲染不加分隔符並明標）；5093
# dispatch id63（call 6C07、inline byte 3e+1，字串/Variant
# 終端消費，Date = 值語境）；689F dispatch id67（call 6BEE、
# inline byte 42+1，OctMenu/"in octal notation" 語境）；
# 508D dispatch id84（call 6BEE、inline byte 53+1，緊鄰
# id83 CURDIR_FN 無引數形；恆一字串引數（"c"/Drive Path）
# 回路徑字串，Dir$/Kill/Path 比較語境，定案 CurDir$(drive)
# 帶引數形）；5C42 引數框清理（cx=8 call 5E35 取 frame、
# dx=[bp+di+16]、jmp 5C0B push ss/ax 與框欄位 call 1EC4；
# 恆 CALL_PROC_C 後、STORE_LOCAL_VARIANT 前，operand 與
# ARG_FRAME_CALL_B frame 偏移配對，非圖形，identity）；
# 22E4 di=10 座標對槽（call 21A6 jmp 22D3，同 22CD/22DA/
# 22EE GRAPHICS_COORD_10 族，Line 起點 (0,0) 語境）；
# 2364 Circle Single 參數槽（fld1/fcomp/fstps [bp+42]、
# 旗標 [bp+4c]，同 2320/2342 槽 3a/3e 族，半徑後語境）。
VB2_LABELS.update({
    0x3524: 'FILE_INPUT_VAR_F',
    0x19E1: 'RND_FN_ARG',
    0x4FDF: 'ENVIRON_FN',
    0x4FEB: 'SHELL_FN',
    0x535E: 'PRINT_ITEM_INT_SEMI',
    0x5364: 'PRINT_ITEM_INT_C',
    0x5093: 'DATE_SET',
    0x689F: 'OCT_FN',
    0x508D: 'CURDIR_FN_ARG',
    0x5C42: 'ARG_FRAME_CLEANUP_D',
    0x22E4: 'GRAPHICS_COORD_10_H',
    0x2364: 'GRAPHICS_COORD_SINGLE_E',
})
# VB3：36B0 dispatch id138（call 7958、inline byte 89+1，
# Input # 陣列元素連續讀取，同 VB2 id126 族）；
# 1A1E dispatch id52（push 1 call 793A、inline byte 33+1，
# 日期值轉 Double/Variant，同 VB2 1A04 DATE_CONVERT_ID52）；
# 43F2 Variant Select 測試（cx=3c79 比較表 jmp 4410，
# dx=-1 型別表分派，同 43FC CASE_TEST_VARIANT_EQ 族）；
# 5393 dispatch id63 Date 指派（同 VB2 5093）；
# 538D dispatch id84 CurDir$(drive)（同 VB2 508D）；
# 52B5 Shell 本體入口（push 2、ax=121、call 813C、
# lcall ffff:030a，舊標中段 52BA，堆疊 [style,cmd]）；
# 2A36 Point 方法（di=10 call 2214 座標轉換、test [bp+2a],4、
# lcall 圖形、push dx/ax Long 回傳、inc si x2 跳 operand，
# 同 2A69 POINT_FN 族，GFX frame+x/y->顏色語境）；
# 76AF 記錄複製本體（pop cx/di/es、pop si/ds、shr cx,1、
# rep movsw/adc/rep movsb，堆疊 [src,dst,size]，UDT 賦值
# 語境，handler 本體證實去 GUESS）；6039 Print Long 項目
# （mov al,6d jmp 60B9，同表 al75/76/87 項目族；舊
# PRINT_ITEM_LONG_B 標曾被 RUNTIME_STMT_AL6D_GUESS 覆寫，
# 本輪回復，分隔符形未定案明標）。
VB3_SEMANTICS.update({
    0x36B0: ('CALL', 'FILE_INPUT_VAR_G（dispatch id138 Input # 變數）'),
    0x1A1E: ('EXPR', 'DATE_CONVERT_ID52（dispatch id52 日期轉換）'),
    0x43F2: ('EXPR', 'CASE_TEST_VARIANT_EQ（cx=3c79 比較表 Select 測試）'),
    0x5393: ('CALL', 'DATE_SET（dispatch id63 Date 指派）'),
    0x538D: ('EXPR', 'CURDIR_FN_ARG（dispatch id84 CurDir$(drive)）'),
    0x52B5: ('RUNTIME', 'SHELL_FN（kind 121 本體入口，seg51:030A）'),
    0x2A36: ('CALL', 'POINT_FN（di=10 座標轉換+圖形 lcall，operand word 跳過）'),
    0x76AF: ('STORE', 'RECORD_COPY（pop cx/di/es、pop si/ds、rep movsw/movsb 記錄複製）'),
    0x6039: ('CALL', 'PRINT_ITEM_LONG_B（al=0x6d Print Long 項目，分隔符形未定案）'),
})
'''
rep(anchor, block + anchor)

# --- 引擎：Shell 堆疊 [style, cmd]，cmd 在頂（舊 pop 順序顛倒）---
rep('''        elif m == "SHELL_FN":
            style, cmd = pop("shell"), pop("shell")
            push(f"Shell({cmd}, {style})")''',
'''        elif m == "SHELL_FN":
            # v39C: 堆疊 [style, cmd]（PUSH_0 後字串在頂），
            # 舊版 pop 順序顛倒致 Shell(0, "str")，文字更正。
            cmd, style = pop("shell"), pop("shell")
            push(f"Shell({cmd}, {style})")''')

# --- 引擎：RECORD_COPY/DATE_SET/OCT_FN（原 GUESS 模型同形，去 Tier B 閘門）---
rep('''        elif m == "HEX_VARIANT_FN":''',
'''        elif m == "RECORD_COPY":
            # v39C VB3 76AF：堆疊 [src, dst, size]，rep movsw
            # 記錄複製（UDT 賦值），handler 本體證實。
            pop("record_copy_size")
            _dst = pop("record_copy_dst")
            _src = pop("record_copy_src")
            stats["record_copy"] += 1
            return f"{_dst} = {_src}"
        elif m == "DATE_SET":
            # v39C dispatch id63：Date = 值（終端消費一引數）。
            stats["date_set"] += 1
            return f"Date = {pop('date_set')}"
        elif m == "OCT_FN":
            # v39C dispatch id67：Oct$(值) 回字串。
            push(f"Oct$({pop('oct_fn')})", 2)
            stats["oct_fn"] += 1
        elif m == "HEX_VARIANT_FN":''')

# --- 引擎：FILE_INPUT_VAR_F/G 入專門分支 ---
rep('''        elif m in ("FILE_INPUT_VAR", "FILE_INPUT_VAR_B", "FILE_INPUT_VAR_C",
                   "FILE_INPUT_VAR_D", "FILE_INPUT_VAR_E"):  # v27-E/v28D 同堆疊效果''',
'''        elif m in ("FILE_INPUT_VAR", "FILE_INPUT_VAR_B", "FILE_INPUT_VAR_C",
                   "FILE_INPUT_VAR_D", "FILE_INPUT_VAR_E",
                   "FILE_INPUT_VAR_F", "FILE_INPUT_VAR_G"):  # v27-E/v28D/v39C 同堆疊效果''')

# --- 引擎：CURDIR_FN_ARG ---
rep('''        elif m == "CURDIR_FN":
            push("CurDir$()", 2)
            stats["curdir"] += 1''',
'''        elif m == "CURDIR_FN":
            push("CurDir$()", 2)
            stats["curdir"] += 1
        elif m == "CURDIR_FN_ARG":
            # v39C dispatch id84：CurDir$(drive) 帶引數形
            # （id83 為無引數形），彈一字串引數回路徑字串。
            push(f"CurDir$({pop('curdir_arg')})", 2)
            stats["curdir"] += 1''')

# --- 引擎：PRINT_ITEM_INT_C 入 Print 項目清單 ---
rep('''        elif m in ("PRINT_ITEM", "PRINT_ITEM_SINGLE",
                   "PRINT_ITEM_DOUBLE", "PRINT_ITEM_INT_B",
                   "PRINT_ITEM_LONG_B", "PRINT_ITEM_VARIANT_C",''',
'''        elif m in ("PRINT_ITEM", "PRINT_ITEM_SINGLE",
                   "PRINT_ITEM_DOUBLE", "PRINT_ITEM_INT_B",
                   "PRINT_ITEM_INT_C",
                   "PRINT_ITEM_LONG_B", "PRINT_ITEM_VARIANT_C",''')

# --- 引擎：GRAPHICS_COORD_10_H 入座標對集合 ---
rep('_VB23_GRAPHICS_COORD.update({"GRAPHICS_COORD_10_G"})  # v29E di=0x10 座標對槽',
    '_VB23_GRAPHICS_COORD.update({"GRAPHICS_COORD_10_G",\n'
    '                             "GRAPHICS_COORD_10_H"})  # v29E/v39C di=0x10 座標對槽')

# --- 引擎：GRAPHICS_COORD_SINGLE_E 入 Circle 參數槽分支 ---
rep('''        elif m in ("GRAPHICS_COORD_SINGLE_B", "GRAPHICS_COORD_SINGLE_C",
                   "GRAPHICS_COORD_SINGLE_D"):''',
'''        elif m in ("GRAPHICS_COORD_SINGLE_B", "GRAPHICS_COORD_SINGLE_C",
                   "GRAPHICS_COORD_SINGLE_D", "GRAPHICS_COORD_SINGLE_E"):''')

open(P, "w", encoding="utf-8").write(src)
print("apply2 ok", len(src))
