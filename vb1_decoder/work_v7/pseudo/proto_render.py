#!/usr/bin/env python3
"""VB2/VB3 偽 Basic 原型渲染器（第七輪 C 線，只研究不改解碼器本體）。

分階段模擬 restored 提升（每階段累加）：
 0 baseline     現版 _vb23_pseudo_proc（逐敘述堆疊重置）
 1 precise_fix  精確 token 角色修正（handler 證據，見 report.md）：
                PUSH_0B/0C=0、PUSH_-1B=-1、CMP_EQ_INT_B、CMP_LE->GT、
                CMP_GE->LT（方向修正）、陣列 load/store 依 handler 尾
                （00CC=store、006A/007E=load、VB3 CALL_DESC4=陣列存取）、
                PROP_DISPATCH_C/STORE_DESC=設定、PROP_DISPATCH_8/
                STORE_DESC_B=取值、GET_PROP_DESC/COERCE_ONLY=屬性參照、
                LOAD_GLOBAL_STRING_VAR=字串存入、VB3 LOAD/LOAD_ARRAY_ELEM
                單 operand 描述子、BOOL_CMP、浮點描述字 identity、
                PUSH_SINGLE_1、fsubrp 等
 2 persist      程序層持久堆疊（跨 BOS 延續）+ TAG 合併 + 呼叫引數框
                （STORE_LOCAL_ADDR 轉 arg 參照、CALL 不彈 nargs）
 3 ctrl_variant Variant 二元/比較/Select 測試、For/Next/Select 標頭、
                Dim/bounds/cleanup、method 呼叫、VB3 62xx CALL_PROC
 4 family_kind  家族/未知 token 依 descriptor kind + handler 型態分類
                （推定上限，逐類信心見 report.md）
 5 runtime      runtime 函數/字串/frame op 以「彈引數推回傳」近似
                （上限估計，函數身分未定案者仍標 partial 的對照另計）

restored 定義同現版口徑（BOS 敘述分母不變）：敘述內 token 全有角色、
無堆疊下溢；stage>=2 殘留堆疊視為跨敘述延續不判 partial（另計
程序尾殘留與分支目標深度不一致風險）。只靜態分析，不執行樣本。
輸出 proto_render.json/txt。
"""
import collections, importlib.util, json, pathlib, struct
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]; WORK6 = ROOT / "work_v6"
spec = importlib.util.spec_from_file_location("dec", ROOT / "vb1_decoder.py")
dec = importlib.util.module_from_spec(spec); spec.loader.exec_module(dec)
import handler_dump as hd
import stats_partial as sp

CODE = {v: hd.interp_code(v)[0] for v in (2, 3)}

IDENTITY = ("TAG_", "TYPE_DESC", "PUSH_TYPE", "EXPR_MARK", "END_MARK",
            "MARK_", "NOP", "COERCE_DISPATCH", "BOOL_COERCE", "INT_TO_",
            "SINGLE_TO_", "VARIANT_DISPATCH", "STMT_MARK", "PROC_EPILOGUE",
            "PROC_CLEANUP", "END_PROC", "LOCAL_CLEANUP", "END_STMT", "BOS",
            "PUSH_浮點")
BINOPS = {"ADD_INT": "+", "SUB_INT": "-", "MUL_INT": "*", "FMUL": "*",
          "FDIV": "/", "FADD_SINGLE": "+", "CMP_EQ_INT": "=",
          "CMP_EQ_INT_B": "=", "CMP_EQ": "=", "VARIANT_EQ": "=",
          "CMP_NE_INT": "<>", "CMP_LT_INT": "<", "AND_INT": "And",
          "OR_INT": "Or",
          # 方向修正（handler 定案）：舊標籤 LE/GE 實為 GT/LT
          "CMP_LE_INT": ">", "CMP_GE_INT": "<"}
# 陣列存取 token（handler 尾 push/pop [bx]、fstp、call 793F/7958 定案）
ARRAY_LOAD = {0x006A, 0x007E, 0x0609, 0x0425}          # VB2/VB3 共用低位址
ARRAY_STORE = {0x00CC, 0x00E0, 0x024A}
ARRAY_LOAD_RT = {0x050F, 0x0481}                        # string/variant elem load
GET_TOKENS = {"PROP_DISPATCH_8", "STORE_DESC_B"}        # kind 0x11 取值
SET_TOKENS = {"PROP_DISPATCH_C", "STORE_DESC"}          # kind 0x12 設定
RESOLVE_TOKENS = {"GET_PROP_DESC", "GET_PROP_DESC_B", "COERCE_ONLY"}


def desc_kind(version, tok):
    if tok < 2:
        return None
    return struct.unpack_from("<H", CODE[version], tok - 2)[0] & 0xFF


def handler_pattern(version, tok):
    """回傳 (pattern, detail)：family/unknown 的 handler 型態分類。"""
    code = CODE[version]
    b = code[tok:tok + 40]
    kind = desc_kind(version, tok)
    # FPU 二元：9b de xx NEXT
    if b[:2] == b"\x9b\xde" and b[3:7] == b"\x26\xad\xff\xe0":
        op = {0xC1: "+", 0xC9: "*", 0xE9: "-", 0xF1: "/", 0xF9: "-",
              0xE1: "-", 0xF8: "/"}.get(b[2], "?")
        return "fpu_binop", op
    if b[:3] == b"\x9b\xd9\xe8":
        return "push_const", "1#"
    # Integer 比較：59 58 / 58 59 + 33 db 3b c1 + jcc
    if b[:6] in (b"\x59\x58\x33\xdb\x3b\xc1", b"\x58\x59\x33\xdb\x3b\xc1"):
        jcc = b[6]
        # pop cx=b,ax=a; cmp a,b; jcc skip dec => 真值條件為 jcc 反面
        # pop ax=b,cx=a; cmp b,a; 同理以 a?b 表示需反轉
        rev = b[:2] == b"\x58\x59"
        table = {0x74: "<>", 0x75: "=", 0x7C: ">=", 0x7D: "<",
                 0x7E: ">", 0x7F: "<="}
        op = table.get(jcc, "?")
        if rev:
            op = {"<>": "<>", "=": "=", ">=": "<=", "<": ">",
                  ">": "<", "<=": ">="}[op]
        return "cmp_int", op
    # push 小常數
    if b[0] == 0x6A and b[2:6] == b"\x26\xad\xff\xe0":
        return "push_const", str(struct.unpack_from("<b", b, 1)[0])
    if b[0] == 0xB8 and b[3:7] == b"\x26\xad\xff\xe0":
        return "descriptor_identity", hex(struct.unpack_from("<H", b, 1)[0])
    if b[0] == 0xB8 and b[3] == 0x50:
        return "push_const", str(struct.unpack_from("<h", b, 1)[0])
    # 陣列 handler：lodsw,lodsw,...,call 0xB57
    if b[:4] == b"\x26\xad\x91\x26" or b[:7] == b"\xb8\x0e\x00\x26\xad\x91\x26" \
            or b[:7] == b"\xb8\x0f\x00\x26\xad\x91\x26":
        tail = b[:32]
        if b"\xff\x37" in tail:
            return "array_load", None
        if b"\x8f\x07" in tail or b"\xd9\x1f" in tail:
            return "array_store", None
        if b"\x52\x53" in tail:
            return "array_load", None
        return "array_access", None
    # runtime dispatch：call helper 後接 descriptor 資料
    if b[0] == 0xE8:
        rel = struct.unpack_from("<h", b, 1)[0]
        tgt = tok + 3 + rel
        if tgt in (0x6BEE, 0x6C07, 0x6C1B, 0x793F, 0x7958, 0x7E33):
            return "runtime_dispatch", hex(tgt)

    # BOS 變體：mov ax,imm(0x400 倍數) 鏈 + dec timeslice + js + NEXT
    if b[:1] == b"\xb8" and b"\x36\xff\x0e" in b[:24] and \
            b"\x26\xad\xff\xe0" in b[:28]:
        return "bos_identity", None
    if b[:2] == b"\x36\xff" and b"\x26\xad\xff\xe0" in b[:16]:
        return "bos_identity", None
    # push 型別標記 68 xx 80
    if b[0] == 0x68 and b[2] == 0x80 and b[3:7] == b"\x26\xad\xff\xe0":
        return "descriptor_identity", hex(struct.unpack_from("<H", b, 1)[0])
    # NOT 一元：8b dc 36 f7 17 NEXT
    if b[:5] == b"\x8b\xdc\x36\xf7\x17":
        return "unary_not", "Not"
    # Integer mul/div/mod：59 58 f7 e9 / 99 f7 f9 52 / 5a
    if b[:5] == b"\x59\x58\xf7\xe9":
        return "cmp_int", "*"
    if b[:6] == b"\x59\x58\x99\xf7\xf9\x52":
        return "cmp_int", "Mod"
    if b[:6] == b"\x59\x58\x99\xf7\xf9\x50":
        return "cmp_int", "\\"
    # 堆疊清理：83 c4 xx NEXT / mov ax,imm 83 c4 xx NEXT
    if b[:2] == b"\x83\xc4" and b[3:7] == b"\x26\xad\xff\xe0":
        return "stack_cleanup", str(b[2])
    if b[:1] == b"\xb8" and b[3:5] == b"\x83\xc4":
        return "stack_cleanup", str(b[5])
    # Variant dispatch：bf xxxx 5b 03 db jmp table
    if b[0] == 0xBF and b[3:6] == b"\x5b\x03\xdb":
        return "variant_dispatch", None
    # Variant frame：sub sp,4c（83 ec 4c）或 mov cx,8 pop ax pop es
    if b"\x83\xec\x4c" in b[:12]:
        return "variant_frame", None
    # Variant 二元表：ba xxxx bf xxxx / 58 8b d8 32 ff variant table
    if b[0] == 0xBA and b[3] == 0xBF:
        return "variant_binop", hex(struct.unpack_from("<H", b, 1)[0])
    if b[:5] == b"\x58\x8b\xd8\x32\xff":
        return "variant_binop", None
    # Variant 比較：call helper + mov ax,-1/0 + jcc + push ax push 2
    if b[0] == 0xE8 and b[3:5] in (b"\xb8\xff", b"\xb8\x00") and \
            b[8:10] == b"\x50\x6a":
        return "variant_cmp", hex(b[6])
    # 浮點常數 fild cs:[bx]
    if b[0] == 0xBB and b[3:7] == b"\x9b\x2e\xdf\x07":
        return "push_const", "float_const"
    # 浮點 frame 存入：83 ec 04 8b dc 9b 36 d9 1f
    if b[:9] == b"\x83\xec\x04\x8b\xdc\x9b\x36\xd9\x1f":
        return "float_frame_store", None
    # runtime 敘述 descriptor：b0 xx eb
    if b[0] == 0xB0 and b[2] == 0xEB:
        return "runtime_stmt", hex(b[1])
    # prop get 變體：b8 30 00 eb 05 / b8 2c 00
    if b[:5] in (b"\xb8\x30\x00\xeb\x05", b"\xb8\x2c\x00\x5b\x07"):
        return "kind_prop_get", None
    # 分支複製條件：58 50 50 26 8b 34
    if b[:6] == b"\x58\x50\x50\x26\x8b\x34":
        return "kind_branch", None
    # push 0 descriptor 鏈：b8 2b01 b8 e400 6a00
    if b[:9] == b"\xb8\x2b\x01\xb8\xe4\x00\x6a\x00":
        return "push_const", "0"
    # local desc 登記：5b 07 06 53 8b 7e f2（DIM_LOCAL 等價）
    if b[:7] == b"\x5b\x07\x06\x53\x8b\x7e\xf2":
        return "dim_local", None
    # kind 分類（推定）
    kind_map = {0x0B: "load_desc", 0x0C: "store_desc", 0x0E: "array_load",
                0x0F: "array_store", 0x11: "prop_get", 0x12: "prop_set",
                0x13: "prop_idx_ref", 0x14: "prop_idx_ref",
                0x43: "branch", 0x45: "if_branch", 0x49: "if_branch",
                0x4E: "for_next", 0x4D: "for_next", 0x3E: "for_next",
                0x23: "call_proc", 0x24: "call_proc"}
    if kind in kind_map:
        return "kind_" + kind_map[kind], hex(kind)
    return "unclassified", hex(kind) if kind is not None else None


class Renderer:
    def __init__(self, version, stage, call_names, resync=False):
        self.v, self.stage, self.call_names = version, stage, call_names
        self.resync = resync
        self.stack = []          # 邏輯值字串
        self.args = []           # 引數框參照
        self.reasons = collections.Counter()

    def pop(self, why):
        if self.stack:
            return self.stack.pop()
        self.reasons[f"underflow:{why}"] += 1
        return "?"

    def render_proc(self, insns):
        """回傳每敘述 (partial, reasons) 與程序尾殘留深度。"""
        stmts = sp.split_statements(self.v, insns)
        out = []
        if self.stage < 2:
            self.stack = []
        prev_partial = False
        prev_depth = 0
        for si, stmt in enumerate(stmts):
            meaningful = [i for i in stmt if not (
                (i["mnemonic"] or "").startswith(
                    ("PROC_EPILOGUE", "PROC_CLEANUP", "END_PROC",
                     "LOCAL_CLEANUP", "MARK_", "NOP", "END_MARK",
                     "EXPR_MARK", "STMT_MARK")))]
            if not meaningful:
                continue
            if self.stage < 2:
                self.stack = []
                self.args = []
            if self.resync and prev_partial:
                # partial 敘述堆疊效果不可信：回滾到敘述前深度
                del self.stack[prev_depth:]
            if self.resync and self.stack and \
                    self.stack[-1].startswith("call:"):
                # 呼叫回傳未被下一敘述消費則丟棄（Call 敘述）
                nxt = meaningful[0]["mnemonic"] or ""
                consuming = nxt in BINOPS or nxt.startswith(
                    ("STORE_", "SET_PROP", "IF_", "CASE_", "BRANCH_TYPED",
                     "VARIANT", "CMP_", "PROP_DISPATCH", "GET_PROP",
                     "LOAD_ARRAY", "STORE_ARRAY", "BOOL_", "NEG_", "ABS_"))
                if not consuming:
                    self.stack.pop()
            prev_depth = len(self.stack)
            before = sum(self.reasons.values())
            rendered = self.render_stmt(stmt)
            partial = sum(self.reasons.values()) > before
            if self.stage < 2:
                # baseline 口徑：殘留/空敘述判 partial（stage1 仍逐敘述）
                if rendered is None and len(self.stack) != 1:
                    partial = True
                    self.reasons["residual_or_empty"] += 1
                elif rendered is not None and self.stack and \
                        not rendered.startswith(("GoTo", "If ")):
                    if len(self.stack) > 1 or self.stack[0] != rendered:
                        partial = True
                        self.reasons["residual_or_empty"] += 1
            out.append(partial)
            prev_partial = partial
        return out, len(self.stack)

    def render_stmt(self, stmt):
        rendered = None
        for insn in stmt:
            r = self.step(insn)
            if r is not None:
                rendered = r
        return rendered

    def step(self, insn):
        tok, m, ops = insn["token"], insn["mnemonic"] or "", insn["operands"]
        stage = self.stage
        # 家族/未知
        if insn.get("family") or not m:
            if stage >= 4:
                return self.step_family(insn)
            self.reasons["family" if insn.get("family") else "unknown"] += 1
            return None
        if m.startswith(IDENTITY):
            if m == "BOOL_COERCE" and self.stack:
                self.stack[-1] = f"CBool({self.stack[-1]})"
            return None
        # --- push ---
        if m == "PUSH_IMM16":
            v = ops[0] if ops else 0
            self.stack.append(str(v - 65536 if v >= 32768 else v))
        elif m in ("PUSH_0B", "PUSH_0C"):
            self.stack.append("0")
        elif m == "PUSH_-1B":
            self.stack.append("-1")
        elif m.startswith("PUSH_") and m[5:].lstrip("-").isdigit():
            self.stack.append(m[5:])
        elif m == "PUSH_SINGLE_1":
            self.stack.append("1#")
        elif m in ("PUSH_STRING_LIT", "PUSH_STRING_INLINE"):
            self.stack.append('"%s"' % (insn.get("string") or ""))
        elif m == "PUSH_FRAME_WORDS":
            self.stack.append("frame_words")
        # --- VB3 單 operand 描述子（2F9A store / 3234 load ref）---
        elif m in ("LOAD_ARRAY_ELEM", "LOAD_ARRAY_ELEM_B") and len(ops) < 2:
            if tok == 0x2F9A:
                val = self.pop("desc_store")
                return f"desc_{ops[0]:04x} = {val}" if ops else "desc = ?"
            self.stack.append(f"desc_{ops[0]:04x}" if ops else "desc")
        # --- 陣列（精確 token，handler 定案）---
        elif tok in ARRAY_LOAD or tok in ARRAY_LOAD_RT or \
                m in ("LOAD_ARRAY_ELEM_B", "LOAD_ARRAY_ELEM_C",
                      "LOAD_ARRAY_ELEM_D"):
            dim = ops[0] if ops and ops[0] <= 8 else 1
            desc = ops[1] if len(ops) > 1 else None
            idx = [self.pop("array_idx") for _ in range(dim)]
            self.stack.append(f"desc_{desc:04x}({', '.join(reversed(idx))})"
                              if desc is not None else "arr(?)")
        elif tok in ARRAY_STORE or m in ("LOAD_ARRAY_ELEM", "STORE_ARRAY_ELEM") \
                and len(ops) >= 2:
            dim = ops[0] if ops and ops[0] <= 8 else 1
            desc = ops[1] if len(ops) > 1 else None
            idx = [self.pop("array_idx") for _ in range(dim)]
            val = self.pop("array_val")
            return (f"desc_{desc:04x}({', '.join(reversed(idx))}) = {val}"
                    if desc is not None else f"arr = {val}")
        # --- 描述子參照載入 / 值載入 ---
        elif m.startswith(("LOAD_", "GET_PROP_IDX", "PUSH_LOCAL_ADDR",
                           "PUSH_DESC", "LOAD_FIELD")) or m == "LOAD":
            if m == "LOAD_GLOBAL_STRING_VAR" or \
                    m == "LOAD_GLOBAL_STRING_VAR_B":
                # kind 0x0c：字串存入全域字串變數（2DDC handler 定案；
                # 2DDF 入口推定同義）
                val = self.pop("string_store")
                return f"global_{ops[0]:04x} = {val}" if ops else "global = ?"
            elif m == "LOAD_LOCAL_VARIANT_ADDR":
                self.args.append(f"arg_ref_{ops[0] if ops else 0}")
                self.stack.append(self.args[-1])
            else:
                self.stack.append(dec._vb23_desc_expr(m, ops[0] if ops else None)
                                  if m != "LOAD" else
                                  (f"desc_{ops[0]:04x}" if ops else "desc"))
        elif m in RESOLVE_TOKENS:
            obj = self.pop("prop_resolve")
            prop = (ops[0] & 0xFF) if ops else 0
            self.stack.append(f"{obj}.prop_{prop:02x}")
        elif m in GET_TOKENS:
            obj = self.pop("prop_get")
            prop = (ops[0] & 0xFF) if ops else 0
            self.stack.append(f"{obj}.prop_{prop:02x}")
        elif m in SET_TOKENS:
            target = self.pop("prop_set_target")
            val = self.pop("prop_set_val")
            return f"{target} = {val}"
        elif m.startswith(("STORE_", "SET_PROP")):
            if m == "STORE_LOCAL_ADDR":
                val = self.pop("arg_store")
                self.args.append(val)
                self.stack.append(f"arg_ref({val})")
                return None
            if m == "STORE_LOCAL_VARIANT" and len(ops) >= 2:
                val = self.pop("store_variant")
                return f"local_variant_{ops[0]} = {val}"
            val = self.pop("store")
            return f"{dec._vb23_desc_expr(m, ops[0] if ops else None)} = {val}"
        elif m in BINOPS:
            b = self.pop("binop"); a = self.pop("binop")
            self.stack.append(f"({a} {BINOPS[m]} {b})")
        elif m in ("NEG_INT",):
            self.stack.append(f"(-{self.pop('neg')})")
        elif m == "ABS_INT":
            self.stack.append(f"Abs({self.pop('abs')})")
        elif m == "BOOL_CMP":
            b = self.pop("bool_cmp"); a = self.pop("bool_cmp")
            op = ">=" if tok == 0x44B0 else ">"
            self.stack.append(f"({a} {op} {b})")
        elif m == "浮點運算變體":       # 3B77 fsubrp
            b = self.pop("fbinop"); a = self.pop("fbinop")
            self.stack.append(f"({a} - {b})")
        # --- 呼叫 ---
        elif m.startswith("CALL_PROC") or \
                (stage >= 3 and tok in (0x62DD, 0x62E0, 0x62A7)):
            desc = ops[1] if len(ops) > 1 else None
            name = self.call_names.get(desc)
            if stage >= 2:
                # 引數在 frame slot / arg 參照，不彈 nargs
                args = []
                while self.stack and self.stack[-1].startswith("arg_ref"):
                    args.append(self.stack.pop())
                args.reverse()
                self.args = []
            else:
                nargs = ops[0] if ops else 0
                args = [self.pop("call_arg") for _ in range(min(nargs, 16))]
                args.reverse()
            if name is None:
                self.reasons["call_unresolved"] += 1
                name = f"call_desc_{desc:04x}" if desc is not None else "call"
            self.stack.append(f"call:{name}({', '.join(args)})")
        elif m.startswith("CALL_DESC4"):
            # stage>=1 已由陣列分支處理（tok 在 ARRAY_*）；其餘未分類
            self.reasons["call_desc4_unclassified"] += 1
            self.stack.append("call_desc(...)")
        # --- 分支 ---
        elif m.startswith(("IF_FALSE", "IF_BRANCH", "CASE_BRANCH",
                           "BRANCH_TYPED")):
            cond = self.pop("if_cond")
            tgt = ops[-1] if ops else None
            return f"If ({cond}) = False Then GoTo @{tgt:#x}" if tgt is not None \
                else "If ... Then"
        elif m.startswith("BRANCH"):
            tgt = ops[0] if ops else None
            return f"GoTo @{tgt:#x}" if tgt is not None else "GoTo"
        # --- stage>=3 控制/Variant/method ---
        elif stage >= 3 and m in ("CMP_VARIANT_TEST",):
            # Select Case 測試：右值+tag 已合併，左值保留在堆疊下層
            right = self.pop("case_test")
            left = self.stack[-1] if self.stack else "?"
            if not self.stack:
                self.reasons["underflow:case_test"] += 1
            self.stack.append(f"({left} = {right})")
        elif stage >= 3 and m in ("VARIANT_CMP", "VARIANT_OP_TABLE",
                                  "VARIANT_OP_TABLE_B", "VARIANT_TYPE_CHECK",
                                  "VARIANT_TYPE_CHECK_B"):
            b = self.pop("variant_op"); a = self.pop("variant_op")
            op = "=" if m == "VARIANT_CMP" and self.v == 2 else \
                 "And" if m == "VARIANT_CMP" else "variant_op"
            self.stack.append(f"({a} {op} {b})")
        elif stage >= 3 and m.startswith(("FOR", "NEXT")) or \
                stage >= 3 and tok in (0x1C8A, 0x1A7E):
            # For 標頭/Next：彈迴圈變數參照（若有），標頭渲染
            if self.stack and ("desc" in self.stack[-1] or
                               "local" in self.stack[-1] or
                               "global" in self.stack[-1]):
                self.stack.pop()
            return f"' {m} @{ops[-1]:#x}" if ops else f"' {m}"
        elif stage >= 3 and m.startswith("SELECT"):
            return "' Select Case"
        elif stage >= 3 and m.startswith(("DIM_", "ARRAY_BOUNDS",
                                          "INIT_LOCAL", "ADJ_SP")):
            if m == "ADJ_SP" and ops:
                adj = ops[0] - 65536 if ops[0] >= 32768 else ops[0]
                for _ in range(max(0, -adj // 2)):
                    self.stack.append("frame_space")
                for _ in range(max(0, adj // 2)):
                    self.pop("adj_sp")
            return None
        elif stage >= 3 and m.startswith(("CALL_RECORD", "CALL_METHOD",
                                          "CALL_FRAME", "CALL_DESC")):
            # method 呼叫：object 參照在堆疊，operand[3] 推定引數 bytes/4
            obj = self.pop("method_obj")
            self.stack.append(f"{obj}.method_{ops[0] if ops else 0}(...)")
            if m.startswith("CALL_FRAME"):
                self.stack.pop()
                return "' frame cleanup"
        elif stage >= 5 and m.startswith(("RUNTIME", "STRING_OP",
                                          "VARIANT_FRAME", "ARG_FRAME")):
            # 上限近似：彈 1 推 1（函數身分/引數數未定案）
            a = self.pop("runtime_arg")
            self.stack.append(f"runtime_fn({a})")
        else:
            self.reasons[f"explicit:{m}"] += 1
            self.stack.append(f"{m.lower()}(...)")
        return None

    def step_family(self, insn):
        tok, ops = insn["token"], insn["operands"]
        pat, detail = handler_pattern(self.v, tok)
        if pat == "fpu_binop" or pat == "cmp_int":
            b = self.pop(pat); a = self.pop(pat)
            self.stack.append(f"({a} {detail} {b})")
        elif pat == "push_const":
            self.stack.append(detail)
        elif pat in ("descriptor_identity", "bos_identity",
                     "variant_dispatch", "dim_local"):
            pass
        elif pat == "unary_not":
            self.stack.append(f"(Not {self.pop('not')})")
        elif pat in ("variant_binop", "variant_cmp"):
            b = self.pop(pat); a = self.pop(pat)
            self.stack.append(f"({a} variant_op {b})")
        elif pat in ("variant_frame", "float_frame_store"):
            a = self.pop(pat)
            self.stack.append(f"variant_frame({a})")
        elif pat == "stack_cleanup":
            for _ in range(int(detail or 0) // 2):
                self.pop("cleanup")
        elif pat == "runtime_stmt" and self.stage >= 5:
            a = self.pop("runtime_arg")
            self.stack.append(f"runtime_stmt({a})")
        elif pat in ("array_load", "kind_array_load"):
            dim = ops[0] if ops and ops[0] <= 8 else 1
            desc = ops[1] if len(ops) > 1 else (ops[0] if ops else None)
            idx = [self.pop("array_idx") for _ in range(dim)]
            self.stack.append(f"desc_{desc:04x}({', '.join(reversed(idx))})"
                              if desc is not None else "arr(?)")
        elif pat in ("array_store", "kind_array_store"):
            dim = ops[0] if ops and ops[0] <= 8 else 1
            desc = ops[1] if len(ops) > 1 else (ops[0] if ops else None)
            idx = [self.pop("array_idx") for _ in range(dim)]
            val = self.pop("array_val")
            return f"desc_{desc:04x}({', '.join(reversed(idx))}) = {val}" \
                if desc is not None else f"arr = {val}"
        elif pat == "kind_load_desc":
            self.stack.append(f"desc_{ops[0]:04x}" if ops else "desc")
        elif pat == "kind_store_desc":
            val = self.pop("store")
            return f"desc_{ops[0]:04x} = {val}" if ops else "desc = ?"
        elif pat == "kind_prop_get":
            obj = self.pop("prop_get")
            self.stack.append(f"{obj}.prop_{(ops[0] & 0xFF) if ops else 0:02x}")
        elif pat == "kind_prop_set":
            target = self.pop("prop_set_target")
            val = self.pop("prop_set_val")
            return f"{target} = {val}"
        elif pat == "kind_prop_idx_ref":
            self.stack.append(f"prop_idx_{ops[1]:04x}" if len(ops) > 1
                              else "prop_idx")
        elif pat in ("kind_branch",):
            return f"GoTo @{ops[0]:#x}" if ops else "GoTo"
        elif pat in ("kind_if_branch",):
            cond = self.pop("if_cond")
            return f"If ({cond}) = False Then GoTo"
        elif pat == "kind_for_next":
            return "' For/Next"
        elif pat == "kind_call_proc":
            desc = ops[1] if len(ops) > 1 else None
            name = self.call_names.get(desc)
            if name is None:
                self.reasons["call_unresolved"] += 1
                name = f"call_desc_{desc:04x}" if desc is not None else "call"
            self.stack.append(f"call:{name}(...)")
        elif pat == "runtime_dispatch" and self.stage >= 5:
            a = self.pop("runtime_arg")
            self.stack.append(f"runtime_fn({a})")
        else:
            self.reasons[f"family_{pat}"] += 1
            self.stack.append("family(...)")
        return None


def main():
    sources = json.loads((WORK6 / "samples/sources.json").read_text())
    out = {}
    for version in (2, 3):
        runtime = WORK6 / "runtime" / ("VBRUN200.DLL" if version == 2
                                       else "VBRUN300.DLL")
        samples = []
        for s in sources[f"vb{version}"]:
            rep = dec.analyze(str(WORK6 / s["dir"] / s["main_exe"]),
                              runtime_path=str(runtime))
            samples.append((s, rep))
        stages = {}
        for stage in (0, 1, 2, 3, '3r', 4, '4r', 5):
            tot = rest = 0
            reasons = collections.Counter()
            tail_residual_procs = 0
            per_sample = {}
            for s, rep in samples:
                call_names = {int(k): v["name"]
                              for k, v in rep["proc_names"].items()}
                st = sr = 0
                for mod in rep["modules"]:
                    for proc in mod["procs"]:
                        if stage == 0:
                            partials = []
                            for stmt in sp.split_statements(
                                    version, proc["instructions"]):
                                meaningful = [i for i in stmt if not (
                                    (i["mnemonic"] or "").startswith(
                                        ("PROC_EPILOGUE", "PROC_CLEANUP",
                                         "END_PROC", "LOCAL_CLEANUP",
                                         "MARK_", "NOP", "END_MARK",
                                         "EXPR_MARK", "STMT_MARK")))]
                                if not meaningful:
                                    continue
                                partial, _rs, _dt, _rk = \
                                    sp.analyze_stmt(stmt, call_names)
                                partials.append(partial)
                            tail = 0
                            r = Renderer(version, stage, call_names)
                        else:
                            r = Renderer(version, int(str(stage)[0]), call_names,
                                         resync=str(stage).endswith('r'))
                            partials, tail = r.render_proc(
                                proc["instructions"])
                        st += len(partials)
                        sr += sum(1 for p in partials if not p)
                        reasons.update(r.reasons)
                        if stage != 0 and stage != 1 and tail > 2:
                            tail_residual_procs += 1
                per_sample[s["title"]] = [sr, st]
                tot += st; rest += sr
            stages[stage] = {
                "restored": rest, "statements": tot,
                "pct": round(100 * rest / tot, 2),
                "partial": tot - rest,
                "reasons": dict(reasons.most_common(25)),
                "tail_residual_procs_gt2": tail_residual_procs,
                "per_sample": per_sample}
            print(f"VB{version} stage{stage}: {rest}/{tot} "
                  f"= {stages[stage]['pct']}% partial={tot-rest} "
                  f"tail>2 procs={tail_residual_procs}")
            print(f"   reasons: {dict(reasons.most_common(12))}")
        out[f"vb{version}"] = stages
    (HERE / "proto_render.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1))
    lines = []
    for v, stages in out.items():
        for stage, d in stages.items():
            lines.append(f"{v} stage{stage}: {d['restored']}/{d['statements']}"
                         f" = {d['pct']}% (partial {d['partial']}) "
                         f"reasons={d['reasons']}")
    (HERE / "proto_render.txt").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
