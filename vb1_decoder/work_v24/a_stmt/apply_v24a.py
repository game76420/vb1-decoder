#!/usr/bin/env python3
"""v24 A 路：對 backup_v23_decoder.py 副本套用定案修正 -> vb1_decoder.py。
證據見 report.md；只靜態分析，未執行樣本/runtime。"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "..", "backup_v23_decoder.py"),
           encoding="utf-8").read()
orig = src
def rep(old, new, n=1):
    global src
    c = src.count(old)
    assert c >= n, (old[:80], c)
    src = src.replace(old, new, n)
def repall(old, new):
    global src
    c = src.count(old); assert c, old[:80]
    src = src.replace(old, new); return c

# ---------- 1. handler 定案改名（Tier B -> Tier A） ----------
# VB2 0x6A6E 與 VB3 VARIANT_CONCAT 0x77B8 handler 同形：
# pop tag; size table; cmp tag; dispatch di=8（字串串接）
rep("    0x6A6E: 'MARK_VARIANT_TAGCHECK',",
    "    0x6A6E: 'VARIANT_CONCAT',  # v24A: handler 同 VB3 77B8（pop tag/dispatch di=8）")
# 物件指派：vtable 0x10 Release 舊值 / 0x14 AddRef 新值 / pop 入 [di]
repall("OBJECT_ASSIGN_GUESS", "OBJECT_ASSIGN")
# 目前物件 flag load：push es:[desc+0x16]&1（67C0/67EB 為 &3 變體）
repall("GET_PROP_FIELD_GUESS", "LOAD_OBJ_FLAG")
# ax=0x0106 型別碼 6（String）Variant->String 轉換（VB2 6A15 同形）
repall("FORMAT_VARIANT_GUESS", "COERCE_VARIANT_STRING_C")
# Input # 結尾清理：恆在 FILE_INPUT_VAR 後、敘述尾（dispatch id114）
repall("FILE_FINALIZE_GUESS", "FILE_INPUT_END")
# LOF：dispatch id94 thunk 檔案結構長度、引數為檔案號、回傳 Long
repall("DISPATCH_94_GUESS", "LOF_FN_B")
# TABLE_DISPATCH 四入口型別表：Neg(fchs)/Abs(fabs)/Int/Fix
for tok, name in [("0x4576", "VARIANT_NEG_B"), ("0x458E", "VARIANT_INT_B"),
                  ("0x4582", "VARIANT_ABS_B"), ("0x459A", "VARIANT_FIX_B")]:
    rep(f"{tok}: 'TABLE_DISPATCH_GUESS'", f"{tok}: '{name}'")
for tok, name in [("0x4720", "VARIANT_NEG_B"), ("0x4738", "VARIANT_INT_B")]:
    rep(f"{tok}: ('EXPR', 'TABLE_DISPATCH_GUESS（pop bx; jmp cs:[bx+table]）')",
        f"{tok}: ('EXPR', '{name}（pop tag 型別表一元運算）')")
rep("0x472C: ('RUNTIME', 'TABLE_DISPATCH_GUESS（第二十輪A 手動定案 Tier B：pop tag 表分派推定）')",
    "0x472C: ('RUNTIME', 'VARIANT_ABS_B（pop tag 型別表 Abs，v24A 定案）')")
# 0x4BC0 未查證，維持 GUESS（不動）

# ---------- 2. unknown token 定案（handler 本體） ----------
# VB3 0x2BA3 lods bx,desc; fld qword [bx]；0x2AE6 fld qword [[desc]]
# VB3 0x6C35/0x6D60 field Single load/store（pop base far、[di+6] 欄位）
# VB3 低位址 array kind 入口 operand=[dim,desc]（同 LOAD_ARRAY_ELEM_ADDR_B）
# VB2 0x2316 mov di,0x32 座標對；0x6018 field Variant store
# 注入點：VB3_OVERRIDE 表尾（找既有錨點）與 VB2 表
anchor = "    0x2BA0: ('LOAD', 'LOAD_DESC_DOUBLE（desc Double 載入）'),"
assert anchor in src
rep(anchor, anchor + """
    0x2BA3: ('LOAD', 'LOAD_DESC_DOUBLE_B（lods desc; fld qword [desc]，v24A）'),
    0x2AE6: ('LOAD', 'LOAD_DESC_DOUBLE_B（fld qword [[desc]]，v24A）'),
    0x6C35: ('LOAD', 'LOAD_FIELD_SINGLE_B（pop base; fld [base+欄位]，v24A）'),
    0x6D60: ('STORE', 'STORE_FIELD_SINGLE_B（pop base; fstp [base+欄位]，v24A）'),
    0x003F: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（array kind 入口，v24A）'),
    0x00A1: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（array kind 入口，v24A）'),
    0x0175: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（array kind 入口，v24A）'),
    0x0235: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（array kind 入口，v24A）'),
    0x015E: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（array kind 入口，v24A）'),
    0x0751: ('LOAD', 'LOAD_ARRAY_ELEM_ADDR_B（array kind 入口，v24A）'),""")
anchor2 = "    0x39F1: 'FSUB_SINGLE_B',  # stmt 5 FPU 二元/清理"
assert anchor2 in src
rep(anchor2, anchor2 + """
    0x2316: 'GRAPHICS_COORD_32_G',  # v24A mov di,0x32 座標對入口
    0x6018: 'STORE_FIELD_VARIANT_B',  # v24A pop base; 存 8B Variant 欄位""")

rep("_VB23_GRAPHICS_COORD.update({\"GRAPHICS_COORD_32_F\"})  # 第十三輪 di=0x32 座標對槽",
    "_VB23_GRAPHICS_COORD.update({\"GRAPHICS_COORD_32_F\", \"GRAPHICS_COORD_32_G\"})  # di=0x32 座標對槽")

# ---------- 3. step 堆疊模型 ----------
# 3a. LOAD_OBJ_FLAG push；LOF_FN_B pop 檔案號；VARIANT_NEG/ABS/INT/FIX 一元；
#     FSUB_SINGLE_B 二元（fsubrp）；FILE_INPUT_END identity；
#     STR_REGISTER 2E4F 型 store desc（其餘 token 維持 GUESS 分支）
rep("""        elif m == "UBOUND_FN":""",
"""        elif m == "LOAD_OBJ_FLAG":
            # 目前物件 desc+0x16 flag（&1/&3）push，作陣列索引/布林值
            push("current_flag")
            stats["load_obj_flag"] += 1
        elif m == "LOF_FN_B":
            push(f"LOF({pop('lof')})", 2)
            stats["lof_fn"] += 1
        elif m in ("VARIANT_NEG_B", "VARIANT_ABS_B",
                   "VARIANT_INT_B", "VARIANT_FIX_B"):
            _fn = {"VARIANT_NEG_B": "-", "VARIANT_ABS_B": "Abs",
                   "VARIANT_INT_B": "Int", "VARIANT_FIX_B": "Fix"}[m]
            _x = pop("variant_unary")
            push(f"(-{_x})" if _fn == "-" else f"{_fn}({_x})", 3)
            stats["variant_unary_table"] += 1
        elif m == "FSUB_SINGLE_B":
            _b, _a = pop("fbinop"), pop("fbinop")
            push(f"({_b} - {_a})", 2)  # fsubrp: st1 = st - st1
            stats["fsub_single_b"] += 1
        elif m == "FILE_INPUT_END":
            stats["file_input_end"] += 1
        elif m == "UBOUND_FN":""")
# OBJECT_ASSIGN 模型（原 GUESS 分支內）改名後需獨立分支（在 GUESS 分支前）
rep("""        elif m.endswith("_GUESS") or m.startswith(""",
"""        elif m == "OBJECT_ASSIGN":
            _src = pop("object_assign")
            _dst = pop("object_assign")
            stats["object_assign"] += 1
            return f"Set {_dst} = {_src}"
        elif m.endswith("_GUESS") or m.startswith(""")
# GUESS 分支內舊 OBJECT_ASSIGN 子分支移除（避免死碼混淆，保留無害亦可）-- 不動

# 3b. LOAD_FIELD_STRING/STORE_FIELD_STRING：operand desc 自帶欄位，
# handler 無堆疊 base（lods desc; [desc]/[desc-2] 定址），不得 pop base
rep("""        elif m == "LOAD_FIELD_STRING":
            base = pop("field_string_base")
            push(f"{base}.field_string_{ops[0]:04x}" if ops
                 else f"{base}.field_string", 2)
            stats["load_field_string"] += 1""",
"""        elif m == "LOAD_FIELD_STRING":
            push(f"field_string_{ops[0]:04x}" if ops
                 else "field_string", 2)
            stats["load_field_string"] += 1
        elif m == "STORE_FIELD_STRING":
            _val = pop("field_string_val")
            stats["store_field_string"] += 1
            return (f"field_string_{ops[0]:04x} = {_val}" if ops
                    else f"field_string = {_val}")""")

rep("""        elif m == "STORE_FIELD_STRING":
            base = pop("field_string_base")
            val = pop("field_string_val")
            stats["store_field_string"] += 1
            return (f"{base}.field_string_{ops[0]:04x} = {val}" if ops
                    else f"{base}.field_string = {val}")
""", "")
# 3c. CALL_FRAME：彈掉的是 call 回傳時渲染 Call 敘述（原吞掉成註解）
rep("""            pop("cleanup")
            return "' frame cleanup\"""",
"""            _v = pop("cleanup")
            if _v.startswith("call:"):
                stats["call_frame_call_stmt"] += 1
                return "Call " + _v[5:]
            return "' frame cleanup\"""")

# 3d. Input #：FILE_INPUT_SETUP 記檔案號，PRINT_FRAME_B 後接目標渲染 Input
rep("""    gfx = None          # 圖形 frame 狀態 {obj, coords:[(x,y)]}""",
"""    gfx = None          # 圖形 frame 狀態 {obj, coords:[(x,y)]}
    file_input_no = [None]  # v24A: Input # 檔案號（跨 token 狀態）""")
rep("""        elif m in ("FILE_INPUT_SETUP", "FILE_PRINT_SETUP"):
            pop("file_setup")
            stats["file_setup"] += 1""",
"""        elif m in ("FILE_INPUT_SETUP", "FILE_PRINT_SETUP"):
            _fno = pop("file_setup")
            if m == "FILE_INPUT_SETUP":
                file_input_no[0] = _fno
            stats["file_setup"] += 1""")
rep("""        elif m in ("PRINT_FRAME_B",):
            # Print # frame：檔案號在堆疊頂，frame 後接 Print 項目；
            # 以 gfx frame 呈現供 PRINT_ITEM 消費（同 GFX_FRAME_FILE）
            obj = pop("print_frame_file")
            gfx = {"obj": f"#{obj}", "coords": []}
            stats["print_frame"] += 1""",
"""        elif m in ("PRINT_FRAME_B",):
            # Print # frame：檔案號在堆疊頂，frame 後接 Print 項目；
            # 以 gfx frame 呈現供 PRINT_ITEM 消費（同 GFX_FRAME_FILE）。
            # v24A: 前有 FILE_INPUT_SETUP 時堆疊頂為 Input 目標變數，
            # 渲染 Input #n, target（原誤呈註解/無運算式）。
            obj = pop("print_frame_file")
            if file_input_no[0] is not None:
                _fno = file_input_no[0]
                file_input_no[0] = None
                stats["input_stmt_frame"] += 1
                return f"Input #{_fno}, {obj}"
            gfx = {"obj": f"#{obj}", "coords": []}
            stats["print_frame"] += 1""")

# 3e. Variant binop 型別標籤剝除：PUSH_8 等小整數標籤（型別碼 2-8）
# 在 variant 運算元後入堆疊，handler pop tag；模型原把標籤當運算元。
rep("""        elif m in _VB23_BINOPS:
            if len(stack) == 1 and m.startswith("CMP_"):""",
"""        elif m in _VB23_BINOPS:
            if m.startswith("VARIANT_") and len(stack) >= 3 and \\
                    stack[-1] in ("2", "3", "4", "5", "6", "7", "8") and \\
                    stack[-3] in ("2", "3", "4", "5", "6", "7", "8"):
                # [A, tag, B, tag] 形：雙標籤剝除（Chr$ & Chr$ 等）
                _tb = pop_expr(); _bv = pop_expr()
                _ta = pop_expr(); _av = pop_expr()
                push(f"({_av} {_VB23_BINOPS[m]} {_bv})",
                     _VB23_BINOP_WIDTH.get(m, 3))
                stats["variant_tag_strip"] += 1
                return None
            if m.startswith("VARIANT_") and len(stack) >= 3 and \\
                    stack[-1] == "8" and \\
                    ("$" in stack[-2] or stack[-2].startswith('"')):
                # [A, B(string), tag8] 形：右標籤剝除
                pop_expr(); _bv = pop_expr(); _av = pop("binop")
                push(f"({_av} {_VB23_BINOPS[m]} {_bv})",
                     _VB23_BINOP_WIDTH.get(m, 3))
                stats["variant_tag_strip"] += 1
                return None
            if len(stack) == 1 and m.startswith("CMP_"):""")

# 3f. bare 片段延後判定：bare_array_fragment/bare_var_ident 若下一敘述
# 消費殘留且出現在渲染，屬跨 BOS 運算式延續，不降 partial。
rep("""        _bare_paren = (not rendered_parts and len(parts) == 1
                       and parts[0].lstrip().startswith("("))
        if (bare_residual or _bare_paren) and not partial:
            pending_bare = (len(records) - 1, len(stack), parts[0])""",
"""        _bare_paren = (not rendered_parts and len(parts) == 1
                       and parts[0].lstrip().startswith("("))
        if (bare_residual or _bare_paren) and not partial:
            pending_bare = (len(records) - 1, len(stack), parts[0])
        elif not rendered_parts and len(parts) == 1 and partial and \\
                set(_delta_reasons) <= {"bare_array_fragment",
                                        "bare_var_ident"}:
            # v24A: 先暫記 restored，下一敘述未消費才回溯降級
            records[-1]["partial"] = False
            stats["restored"] += 1
            stats["partial"] -= 1
            pending_bare = (len(records) - 1, len(stack), parts[0])
            records[-1]["_bare_reason"] = next(iter(_delta_reasons))""")
# 需要 _delta_reasons：partial 計算處補
rep("""        partial = sum(reasons.values()) > before
        if partial:""",
"""        partial = sum(reasons.values()) > before
        _delta_reasons = [k for k, v in reasons.items()
                          if v > _before_reasons.get(k, 0)]
        if partial:""")
rep("""        before = sum(reasons.values())
        stmt_notes = []""",
"""        before = sum(reasons.values())
        _before_reasons = dict(reasons)
        stmt_notes = []""")
# pending_bare 回溯降級時 reason 用原 bare reason（若有）
rep("""                stats["bare_residual_downgraded"] += 1
                reasons["bare_residual_not_rendered"] += 1""",
"""                stats["bare_residual_downgraded"] += 1
                reasons[records[pidx].get("_bare_reason",
                        "bare_residual_not_rendered")] += 1""")
rep("""                stats["bare_residual_downgraded"] += 1
                reasons["bare_residual_unconsumed"] += 1
            pending_bare = None""",
"""                stats["bare_residual_downgraded"] += 1
                reasons[records[pidx].get("_bare_reason",
                        "bare_residual_unconsumed")] += 1
            pending_bare = None""")
# 注意：bare 暫記 restored 時原 reason 已計入 reasons，消費成功須扣回
rep("""            if consumed and not peek and not _legit and \\
                    bare_text not in " ".join(parts) and \\
                    not records[pidx]["partial"]:""",
"""            if consumed and records[pidx].get("_bare_reason"):
                reasons[records[pidx]["_bare_reason"]] -= 1
                if reasons[records[pidx]["_bare_reason"]] <= 0:
                    del reasons[records[pidx]["_bare_reason"]]
                stats["bare_continuation_restored"] += 1
            if consumed and not peek and not _legit and \\
                    bare_text not in " ".join(parts) and \\
                    not records[pidx]["partial"]:""")
# 未消費回溯時原 reason 已在 reasons 中，不重複計：pending 處理分支
# 以 _bare_reason 存在時跳過 reasons 增計（上方 rep 已改名，仍會 +1，
# 故在此修正：消費成功扣回、未消費維持原計數）
src = src.replace("""                reasons[records[pidx].get("_bare_reason",
                        "bare_residual_not_rendered")] += 1""",
"""                if not records[pidx].get("_bare_reason"):
                    reasons["bare_residual_not_rendered"] += 1""")
src = src.replace("""                reasons[records[pidx].get("_bare_reason",
                        "bare_residual_unconsumed")] += 1
            pending_bare = None""",
"""                if not records[pidx].get("_bare_reason"):
                    reasons["bare_residual_unconsumed"] += 1
            pending_bare = None""")
# 程序尾 pending：同理不重複計
src = src.replace("""            stats["bare_residual_downgraded"] += 1
            reasons["bare_residual_unconsumed"] += 1
    for key, val in reasons.items():""",
"""            stats["bare_residual_downgraded"] += 1
            if not records[pidx].get("_bare_reason"):
                reasons["bare_residual_unconsumed"] += 1
    for key, val in reasons.items():""")

# 3g. marker-only 敘述不入分母（BREAK_CHECK/DO_MARK/ERR_HANDLER_MARK
# 為編譯器標記，非來源敘述；同 PROC_EPILOGUE 既有排除口徑）
rep("""                ("PROC_EPILOGUE", "PROC_CLEANUP", "END_PROC",
                 "LOCAL_CLEANUP", "MARK_", "NOP", "END_MARK",
                 "EXPR_MARK", "STMT_MARK")))""",
"""                ("PROC_EPILOGUE", "PROC_CLEANUP", "END_PROC",
                 "LOCAL_CLEANUP", "MARK_", "NOP", "END_MARK",
                 "EXPR_MARK", "STMT_MARK", "BREAK_CHECK", "DO_MARK",
                 "ERR_HANDLER_MARK")))""")

out = os.path.join(HERE, "vb1_decoder.py")
open(out, "w", encoding="utf-8").write(src)
print("written", out, len(src), "delta lines",
      src.count("\n") - orig.count("\n"))
