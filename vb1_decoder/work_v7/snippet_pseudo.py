# --- 偽 Basic 渲染（第七輪：handler 角色修正 + 持久堆疊/引數框 +
# Variant/For/Select/method 保守版，階段 3r；階段 4 家族/未知推定
# 分類不計 restored，避免灌水。證據 work_v7/pseudo/report.md）---
_VB23_BINOPS = {
    "ADD_INT": "+", "SUB_INT": "-", "MUL_INT": "*", "FMUL": "*",
    "FDIV": "/", "FADD_SINGLE": "+", "CMP_EQ_INT": "=", "CMP_EQ": "=",
    "CMP_EQ_INT_B": "=", "VARIANT_EQ": "=", "CMP_NE_INT": "<>",
    "CMP_LT_INT": "<", "AND_INT": "And", "OR_INT": "Or",
    # VB2 比較方向修正（handler 定案）：舊標籤 CMP_LE/CMP_GE 已更名
    # CMP_GT_INT/CMP_LT_INT_B（見 VB2_LABELS），此處防舊名殘留
    "CMP_LE_INT": ">", "CMP_GE_INT": "<", "CMP_GT_INT": ">",
    "CMP_LT_INT_B": "<",
}
_VB23_IDENTITY_PREFIX = ("TAG_", "TYPE_DESC", "PUSH_TYPE", "EXPR_MARK",
                         "END_MARK", "MARK_", "NOP", "COERCE_DISPATCH",
                         "BOOL_COERCE", "INT_TO_", "SINGLE_TO_",
                         "VARIANT_DISPATCH", "STMT_MARK", "PROC_EPILOGUE",
                         "PROC_CLEANUP", "END_PROC", "LOCAL_CLEANUP",
                         "END_STMT", "BOS")
# 屬性 get/set/resolve（descriptor kind 定案）：
# 設定 kind 0x12、取值 kind 0x11 dispatch 8、參照解析 kind 0x11
_VB23_PROP_GET = {"GET_PROP_DISPATCH", "GET_PROP_DESC_B"}
_VB23_PROP_SET = {"SET_PROP_DISPATCH", "SET_PROP_DESC"}
_VB23_PROP_RESOLVE = {"RESOLVE_PROP_DESC", "RESOLVE_PROP_DESC_B"}
_VB23_ARRAY_LOAD_TOKENS = {0x006A, 0x007E, 0x0609, 0x0425, 0x050F, 0x0481}
_VB23_ARRAY_STORE_TOKENS = {0x00CC, 0x00E0, 0x024A}


def _vb23_desc_expr(mnemonic, operand, seg_idx=None, controls=None,
                    form_name=None, version=None):
    """描述子 operand 身分名：真名（控制項索引且表單已證實）>
    身分名（var_segN_xxxx / prop_nn / ctl_idx / local_/global_）>
    特殊標記。原變數名不在 exe，身分名不冒充原名。"""
    if operand is None:
        return "desc_????"
    if 0xC000 <= operand < 0xD000:
        return f"prop_{operand - 0xC000:02x}"
    if 0x8000 <= operand < 0x9000 and version == 2:
        idx = operand - 0x8000
        if idx == 0 and form_name:
            return form_name
        if controls and 1 <= idx <= len(controls) and controls[idx - 1]:
            return controls[idx - 1]
        return f"ctl_{idx}"
    if operand >= 0xF000:
        return f"special_{operand:04x}"
    if "LOCAL" in mnemonic:
        return f"local_{operand:04x}"
    if "GLOBAL" in mnemonic:
        return f"global_{operand:04x}"
    if seg_idx is not None:
        return f"var_seg{seg_idx}_{operand:04x}"
    return f"desc_{operand:04x}"


def _vb23_pseudo_proc(version, proc_name, insns, call_names,
                      seg_idx=None, controls=None, form_name=None,
                      name_source=None):
    """回傳 (lines, stats)。敘述以 BOS 切分（分母同第六輪）；
    程序層持久堆疊跨 BOS 延續，partial 敘述後回滾堆疊（resync），
    呼叫回傳未被下一敘述消費時丟棄。restored = 敘述內 token 全有
    handler 證實角色且無堆疊下溢/未對應呼叫；家族/未知/runtime
    身分未定案者明標 partial，不計 restored。"""
    bos_range = VB2_BOS_RANGE if version == 2 else VB3_BOS_RANGE
    bos_static = set(VB3_BOS_STATIC) if version == 3 else set()
    direct_tokens = VB23_DIRECT_CALL_TOKENS[version]
    indirect_token = VB23_INDIRECT_CALL_TOKEN[version]

    def is_bos(insn):
        m = insn["mnemonic"] or ""
        return m.startswith("BOS") or insn["token"] in bos_static or \
            (version == 2 and bos_range[0] <= insn["token"] <= bos_range[1])

    # 切敘述（保留 BOS offset 供分支目標對齊/Else 判定）
    statements, cur, cur_bos = [], [], None
    for insn in insns:
        if is_bos(insn):
            if cur:
                statements.append((cur_bos, cur))
            cur, cur_bos = [], insn["off"]
        else:
            cur.append(insn)
    if cur:
        statements.append((cur_bos, cur))

    def meaningful(stmt):
        return [i for i in stmt if not (
            (i["mnemonic"] or "").startswith(
                ("PROC_EPILOGUE", "PROC_CLEANUP", "END_PROC",
                 "LOCAL_CLEANUP", "MARK_", "NOP", "END_MARK",
                 "EXPR_MARK", "STMT_MARK")))]

    # 分支目標 -> 敘述索引（容忍目標落在 BOS 與首 token 之間）
    stmt_index_by_off = {}
    kept = []
    for bos_off, stmt in statements:
        if not meaningful(stmt):
            continue
        idx = len(kept)
        kept.append((bos_off, stmt))
        start = stmt[0]["off"]
        for off in range(bos_off if bos_off is not None else start,
                         start + 1):
            stmt_index_by_off[off] = idx
        stmt_index_by_off[start] = idx

    # Else 型態：IF 假跳目標 j，且 j-1 敘述以 BRANCH 跳到 k>j
    else_before, endif_before = set(), set()
    for idx, (_bos, stmt) in enumerate(kept):
        for insn in stmt:
            m = insn["mnemonic"] or ""
            if m.startswith(("IF_FALSE", "IF_BRANCH")) and insn["operands"]:
                j = stmt_index_by_off.get(insn["operands"][-1])
                if j is None or j == 0 or j <= idx:
                    continue
                prev = kept[j - 1][1]
                for pinsn in prev:
                    pm = pinsn["mnemonic"] or ""
                    if pm.startswith("BRANCH") and pinsn["operands"]:
                        k = stmt_index_by_off.get(pinsn["operands"][0])
                        if k is not None and k > j:
                            else_before.add(j)
                            endif_before.add(k)

    src = name_source or "程序名推定，非原名"
    lines = [f"' === {proc_name}（{src}） ==="]
    stats = collections.Counter()
    stats["else_markers"] = len(else_before)
    stack, args = [], []
    reasons = collections.Counter()

    def pop(why):
        if stack:
            return stack.pop()
        reasons[f"underflow:{why}"] += 1
        return "?"

    def desc_expr(mnemonic, operand):
        return _vb23_desc_expr(mnemonic, operand, seg_idx, controls,
                               form_name, version)

    def step(insn):
        """回傳渲染敘述字串或 None（堆疊效果已套用）。"""
        tok, m, ops = insn["token"], insn["mnemonic"] or "", insn["operands"]
        if insn.get("family") or not m:
            reasons["family" if insn.get("family") else "unknown"] += 1
            return None
        if m.startswith(_VB23_IDENTITY_PREFIX):
            if m == "BOOL_COERCE" and stack:
                stack[-1] = f"CBool({stack[-1]})"
            return None
        # --- push ---
        if m == "PUSH_IMM16":
            v = ops[0] if ops else 0
            stack.append(str(v - 65536 if v >= 32768 else v))
        elif m in ("PUSH_0B", "PUSH_0C"):
            stack.append("0")          # handler: push 0（kind 差異）
        elif m == "PUSH_-1B":
            stack.append("-1")
        elif m.startswith("PUSH_") and m[5:].lstrip("-").isdigit():
            stack.append(m[5:])
        elif m == "PUSH_SINGLE_1":
            stack.append("1#")
        elif m in ("PUSH_STRING_LIT", "PUSH_STRING_INLINE"):
            s = (insn.get("string") or "").replace('"', '""')
            stack.append(f'"{s}"')
        elif m == "PUSH_FRAME_WORDS":
            stack.append("frame_words")
        # --- 陣列存取（非呼叫；operand=[維度, 描述子]）---
        elif tok in _VB23_ARRAY_LOAD_TOKENS or m in (
                "LOAD_ARRAY_ELEM_B", "LOAD_ARRAY_ELEM_C",
                "LOAD_ARRAY_ELEM_D", "LOAD_ARRAY_ELEM_VARIANT",
                "LOAD_ARRAY_ELEM_ADDR", "LOAD_ARRAY_ELEM_RT",
                "LOAD_ARRAY_ELEM_RT_B"):
            dim = ops[0] if ops and ops[0] <= 8 else 1
            desc = ops[1] if len(ops) > 1 else None
            idx = [pop("array_idx") for _ in range(dim)]
            stack.append(f"{desc_expr('ARRAY', desc)}"
                         f"({', '.join(reversed(idx))})")
        elif tok in _VB23_ARRAY_STORE_TOKENS or m.startswith("STORE_ARRAY"):
            dim = ops[0] if ops and ops[0] <= 8 else 1
            desc = ops[1] if len(ops) > 1 else None
            idx = [pop("array_idx") for _ in range(dim)]
            val = pop("array_val")
            return (f"{desc_expr('ARRAY', desc)}"
                    f"({', '.join(reversed(idx))}) = {val}")
        # --- 索引屬性參照（推 far 參照，非 store）---
        elif m in ("GET_PROP_IDX", "SET_PROP_IDX"):
            operand = ops[1] if len(ops) > 1 else None
            stack.append(desc_expr(m, operand))
        # --- 描述子參照/值載入 ---
        elif m.startswith(("LOAD_", "PUSH_LOCAL_ADDR", "PUSH_DESC")) \
                or m == "LOAD":
            if m in ("STORE_GLOBAL_STRING", "STORE_GLOBAL_STRING_B"):
                val = pop("string_store")
                return f"{desc_expr(m, ops[0] if ops else None)} = {val}"
            if m == "LOAD_LOCAL_VARIANT_ADDR":
                args.append(f"arg_ref_{ops[0] if ops else 0}")
                stack.append(args[-1])
            else:
                stack.append(desc_expr(m, ops[0] if ops else None))
        elif m.startswith("STORE_GLOBAL_STRING"):
            val = pop("string_store")
            return f"{desc_expr(m, ops[0] if ops else None)} = {val}"
        elif m in _VB23_PROP_RESOLVE:
            obj = pop("prop_resolve")
            prop = (ops[0] & 0xFF) if ops else 0
            stack.append(f"{obj}.prop_{prop:02x}")
        elif m in _VB23_PROP_GET:
            obj = pop("prop_get")
            prop = (ops[0] & 0xFF) if ops else 0
            stack.append(f"{obj}.prop_{prop:02x}")
        elif m in _VB23_PROP_SET:
            target = pop("prop_set_target")
            val = pop("prop_set_val")
            return f"{target} = {val}"
        elif m.startswith("STORE_"):
            if m == "STORE_LOCAL_ADDR":
                # 引數框：值入 frame slot 並推 far 參照（CALL 不彈 nargs）
                val = pop("arg_store")
                args.append(val)
                stack.append(f"arg_ref({val})")
                return None
            if m == "STORE_LOCAL_VARIANT" and len(ops) >= 2:
                val = pop("store_variant")
                return f"local_variant_{ops[0]} = {val}"
            val = pop("store")
            return f"{desc_expr(m, ops[0] if ops else None)} = {val}"
        elif m in _VB23_BINOPS:
            b, a = pop("binop"), pop("binop")
            stack.append(f"({a} {_VB23_BINOPS[m]} {b})")
        elif m == "NEG_INT":
            stack.append(f"(-{pop('neg')})")
        elif m == "ABS_INT":
            stack.append(f"Abs({pop('abs')})")
        elif m.startswith("BOOL_CMP"):
            # 方向推定（handler jcc 證據，見報告）：44B0 >=、448C >
            b, a = pop("bool_cmp"), pop("bool_cmp")
            op = ">=" if tok == 0x44B0 else ">"
            stack.append(f"({a} {op} {b})")
        elif m == "FSUBR_SINGLE":
            b, a = pop("fbinop"), pop("fbinop")
            stack.append(f"({a} - {b})")
        # --- 呼叫（真呼叫家族；operand=[nargs(推定), 描述子/slot]）---
        elif tok in direct_tokens or tok == indirect_token:
            desc = ops[1] if len(ops) > 1 else None
            call_args = []
            while stack and stack[-1].startswith("arg_ref"):
                call_args.append(stack.pop())
            call_args.reverse()
            args.clear()
            if tok == indirect_token:
                # 間接：operand 為模組資料區 slot，執行期填描述子位址，
                # 靜態目標未對應，明標 partial
                reasons["call_indirect_unresolved"] += 1
                name = (f"indirect_call_slot_{desc:04x}"
                        if desc is not None else "indirect_call")
            else:
                name = call_names.get(desc)
                if name is None:
                    reasons["call_unresolved"] += 1
                    name = (f"call_desc_{desc:04x}"
                            if desc is not None else "call")
            stack.append(f"call:{name}({', '.join(call_args)})")
        # --- 分支 ---
        elif m.startswith(("IF_FALSE", "IF_BRANCH", "CASE_BRANCH",
                           "BRANCH_TYPED")):
            cond = pop("if_cond")
            tgt = ops[-1] if ops else None
            return (f"If ({cond}) = False Then GoTo @{tgt:#x}"
                    if tgt is not None else "If ... Then")
        elif m.startswith("BRANCH"):
            tgt = ops[0] if ops else None
            return f"GoTo @{tgt:#x}" if tgt is not None else "GoTo"
        # --- Variant/Select/For/Dim/method（保守版）---
        elif m == "CMP_VARIANT_TEST":
            # Select Case 測試：左值保留在堆疊下層
            right = pop("case_test")
            left = stack[-1] if stack else "?"
            if not stack:
                reasons["underflow:case_test"] += 1
            stack.append(f"({left} = {right})")
        elif m in ("VARIANT_CMP", "VARIANT_AND", "VARIANT_OP_TABLE",
                   "VARIANT_OP_TABLE_B", "VARIANT_TYPE_CHECK",
                   "VARIANT_TYPE_CHECK_B"):
            b, a = pop("variant_op"), pop("variant_op")
            if m == "VARIANT_AND":
                op = "And"
            elif m == "VARIANT_CMP" and version == 2:
                op = "="
            else:
                # 運算子對應未定案（dx 表），明標 placeholder
                op = "variant_op"
            stack.append(f"({a} {op} {b})")
        elif m.startswith(("FOR", "NEXT")):
            if stack and re.fullmatch(r"[A-Za-z_][\w.]*", stack[-1]):
                stack.pop()   # 迴圈變數參照（含控制項真名）
            return f"' {m}" + (f" @{ops[-1]:#x}" if ops else "")
        elif m.startswith("SELECT"):
            return "' Select Case"
        elif m.startswith(("DIM_", "ARRAY_BOUNDS", "INIT_LOCAL", "ADJ_SP")):
            if m == "ADJ_SP" and ops:
                adj = ops[0] - 65536 if ops[0] >= 32768 else ops[0]
                for _ in range(max(0, -adj // 2)):
                    stack.append("frame_space")
                for _ in range(max(0, adj // 2)):
                    pop("adj_sp")
            return None
        elif m.startswith(("CALL_RECORD", "CALL_METHOD", "CALL_FRAME",
                           "CALL_DESC")):
            # method 呼叫：object 參照在堆疊，引數個數未定案（明標 ...）
            obj = pop("method_obj")
            if m.startswith("CALL_FRAME"):
                return "' frame cleanup"
            stack.append(f"{obj}.method_{ops[0] if ops else 0}(...)")
        else:
            # runtime/家族外精確 token 身分未定案：明標 partial
            reasons[f"explicit:{m}"] += 1
            stack.append(f"{m.lower()}(...)")
        return None

    prev_partial, prev_depth = False, 0
    for idx, (_bos_off, stmt) in enumerate(kept):
        if idx in else_before:
            lines.append("    Else  ' （假跳目標+前敘述 Branch 判定）")
        if idx in endif_before:
            lines.append("    End If  ' （Else 本體結束推定）")
        stats["statements"] += 1
        if prev_partial:
            del stack[prev_depth:]       # resync：回滾不可信堆疊效果
        if stack and stack[-1].startswith("call:"):
            nxt = meaningful(stmt)[0]["mnemonic"] or ""
            consuming = nxt in _VB23_BINOPS or nxt.startswith(
                ("STORE_", "SET_PROP", "IF_", "CASE_", "BRANCH_TYPED",
                 "VARIANT", "CMP_", "GET_PROP", "RESOLVE_PROP",
                 "LOAD_ARRAY",
                 "STORE_ARRAY", "BOOL_", "NEG_", "ABS_"))
            if not consuming:
                stack.pop()              # Call 敘述回傳丟棄
        prev_depth = len(stack)
        before = sum(reasons.values())
        rendered_parts = []
        for insn in stmt:
            r = step(insn)
            if r is not None:
                rendered_parts.append(r)
        partial = sum(reasons.values()) > before
        if rendered_parts:
            rendered = " : ".join(rendered_parts)
        elif stack:
            rendered = stack[-1]
            if rendered.startswith("call:"):
                rendered = "Call " + rendered[5:]
        else:
            rendered = "' （無運算式/宣告清理）"
        off = stmt[0]["off"]
        if partial:
            stats["partial"] += 1
            lines.append(f"    {rendered}  ' partial @{off:#x}")
        else:
            stats["restored"] += 1
            lines.append(f"    {rendered}  ' @{off:#x}")
        prev_partial = partial
    return lines, stats


def _vb23_is_descriptor_op(insn, version=None):
    """描述子 operand 分母（口徑同第六輪/README 第五元件）：
    LOAD/STORE/PROP 類 token 且有 operand；VB3 陣列家族第六輪
    誤分類為呼叫、不在此分母，本輪維持同一分母以便對照
    （陣列 operand 另列，不混入）。"""
    if version == 3 and insn["token"] in VB23_ARRAY_TOKENS:
        return False
    m = insn["mnemonic"] or ""
    prefixes = ("LOAD_", "STORE_", "GET_PROP", "SET_PROP", "PROP_DISPATCH")
    if version == 2:
        # VB2 屬性參照解析第六輪名 GET_PROP_DESC 計入分母，維持口徑
        prefixes = prefixes + ("RESOLVE_PROP",)
    return m.startswith(prefixes) and bool(insn["operands"])


