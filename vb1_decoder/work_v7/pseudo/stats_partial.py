#!/usr/bin/env python3
"""VB2/VB3 偽 Basic partial 根因統計（第七輪 C 線研究，只讀不改解碼器）。

複刻 vb1_decoder._vb23_pseudo_proc 的判定邏輯並逐敘述標記根因：
一敘述可有多個根因；另計「唯一根因」敘述（只修該類即可 restored 的上限）。
樣本/runtime 只靜態分析，絕不執行。
輸出：stats_partial.json + stats_partial.txt（同目錄）。
"""
import collections
import importlib.util
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]                     # vb1_decoder/
WORK6 = ROOT / "work_v6"
spec = importlib.util.spec_from_file_location("vb1_decoder", ROOT / "vb1_decoder.py")
dec = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dec)

EXPLICIT_PREFIX = ("CALL_RECORD", "CALL_METHOD", "RUNTIME", "PROP_DISPATCH",
                   "DIM_", "FOR", "NEXT", "SELECT", "ARRAY", "VARIANT_OP",
                   "VARIANT_CMP", "CMP_VARIANT", "STRING_OP", "PUSH_浮點",
                   "PUSH_SINGLE", "PUSH_FRAME", "INIT_LOCAL", "LOAD_FIELD",
                   "STORE_FIELD", "ADJ_SP", "CALL_FRAME", "CALL_DESC")


def split_statements(version, insns):
    bos_range = dec.VB2_BOS_RANGE if version == 2 else dec.VB3_BOS_RANGE
    bos_static = set(dec.VB3_BOS_STATIC) if version == 3 else set()

    def is_bos(insn):
        m = insn["mnemonic"] or ""
        return m.startswith("BOS") or insn["token"] in bos_static or \
            (version == 2 and bos_range[0] <= insn["token"] <= bos_range[1])
    stmts, cur = [], []
    for insn in insns:
        if is_bos(insn):
            if cur:
                stmts.append(cur)
            cur = []
        else:
            cur.append(insn)
    if cur:
        stmts.append(cur)
    return stmts


def analyze_stmt(stmt, call_names):
    """回傳 (partial_bool, reasons_set, detail_counter, risks_set)。
    判定順序與 _vb23_pseudo_proc 逐字對齊。"""
    reasons = set()
    detail = collections.Counter()   # (reason, token, mnemonic) 次數
    risks = set()
    stack, rendered = [], None
    n_store = n_branch = 0
    for pos, insn in enumerate(stmt):
        tok, m, ops = insn["token"], insn["mnemonic"] or "", insn["operands"]
        if insn.get("family") or not m:
            r = "family_token" if insn.get("family") else "unknown_token"
            reasons.add(r)
            detail[(r, tok, m or "?")] += 1
            continue
        if m.startswith(dec._VB23_IDENTITY_PREFIX):
            if m == "COERCE_ONLY":
                risks.add("coerce_only_identity_skip")
            continue
        if m == "PUSH_IMM16":
            v = ops[0] if ops else 0
            stack.append(str(v - 65536 if v >= 32768 else v))
        elif m.startswith("PUSH_") and m[5:].lstrip("-").isdigit():
            stack.append(m[5:])
        elif m in ("PUSH_STRING_LIT", "PUSH_STRING_INLINE"):
            stack.append('"%s"' % (insn.get("string") or ""))
        elif m.startswith("LOAD_ARRAY"):
            dim = ops[0] if ops else 1
            idx = [stack.pop() if stack else "?" for _ in range(dim)]
            if "?" in idx:
                reasons.add("stack_underflow")
                detail[("stack_underflow", tok, m)] += 1
            stack.append("arr(...)")
        elif m.startswith("STORE_ARRAY"):
            n_store += 1
            dim = ops[0] if ops else 1
            idx = [stack.pop() if stack else "?" for _ in range(dim)]
            val = stack.pop() if stack else "?"
            if "?" in idx or val == "?":
                reasons.add("stack_underflow")
                detail[("stack_underflow", tok, m)] += 1
            rendered = "arr = val"
        elif m.startswith(("LOAD_", "GET_PROP", "PUSH_LOCAL_ADDR", "PUSH_DESC")):
            stack.append("desc")
            if m in ("LOAD_FIELD",):
                risks.add("load_field_as_load")
        elif m.startswith(("STORE_", "SET_PROP")):
            n_store += 1
            val = stack.pop() if stack else "?"
            if val == "?":
                reasons.add("stack_underflow")
                detail[("stack_underflow", tok, m)] += 1
            rendered = "desc = val"
            if m == "STORE_FIELD":
                risks.add("store_field_as_store")
        elif m in dec._VB23_BINOPS:
            b = stack.pop() if stack else "?"
            a = stack.pop() if stack else "?"
            if "?" in (a, b):
                reasons.add("stack_underflow")
                detail[("stack_underflow", tok, m)] += 1
            stack.append("(a op b)")
        elif m in ("NEG_INT", "ABS_INT"):
            a = stack.pop() if stack else "?"
            if a == "?":
                reasons.add("stack_underflow")
                detail[("stack_underflow", tok, m)] += 1
            stack.append("f(a)")
        elif m.startswith("CALL_PROC"):
            nargs = ops[0] if ops else 0
            desc = ops[1] if len(ops) > 1 else None
            args = [stack.pop() if stack else "?" for _ in range(min(nargs, 16))]
            if "?" in args:
                reasons.add("stack_underflow")
                detail[("stack_underflow", tok, m)] += 1
            if call_names.get(desc) is None:
                reasons.add("call_proc_unresolved")
                detail[("call_proc_unresolved", tok, m)] += 1
            rendered = "Call X(...)"
            stack.append(rendered)
            rendered = None
        elif m.startswith("CALL_DESC4"):
            nargs = ops[0] if ops else 0
            args = [stack.pop() if stack else "?" for _ in range(min(nargs, 16))]
            if "?" in args:
                reasons.add("stack_underflow")
                detail[("stack_underflow", tok, m)] += 1
            reasons.add("call_desc4_unresolved")
            detail[("call_desc4_unresolved", tok, m)] += 1
            stack.append("call_desc(...)")
        elif m.startswith(EXPLICIT_PREFIX):
            reasons.add("explicit_partial")
            detail[("explicit_partial", tok, m)] += 1
            stack.append("x(...)")
        elif m.startswith(("IF_FALSE", "IF_BRANCH", "CASE_BRANCH", "BRANCH_TYPED")):
            n_branch += 1
            if pos != len(stmt) - 1:
                risks.add("branch_not_last")
            cond = stack.pop() if stack else "?"
            if cond == "?":
                reasons.add("stack_underflow")
                detail[("stack_underflow", tok, m)] += 1
            rendered = "If ... GoTo"
        elif m.startswith("BRANCH"):
            n_branch += 1
            if pos != len(stmt) - 1:
                risks.add("branch_not_last")
            rendered = "GoTo"
        else:
            reasons.add("unhandled_precise")
            detail[("unhandled_precise", tok, m)] += 1
    if rendered is None:
        if len(stack) == 1:
            rendered = stack[0]
        elif stack:
            rendered = " ".join(stack)
            reasons.add("stack_residual")
        else:
            rendered = ""
            reasons.add("empty_no_expr")
    elif stack and not rendered.startswith(("GoTo", "If ")):
        if len(stack) > 1 or (stack and stack[0] != rendered):
            reasons.add("stack_residual")
    if rendered.startswith(("GoTo", "If ")) and stack:
        risks.add("branch_stack_leftover_ignored")
    if n_store > 1:
        risks.add("multi_store_overwrite")
    if n_branch > 1:
        risks.add("multi_branch")
    if n_branch and n_store:
        risks.add("branch_and_store_same_stmt")
    return bool(reasons), reasons, detail, risks


def main():
    sources = json.loads((WORK6 / "samples/sources.json").read_text())
    out = {"samples": [], "by_version": {}}
    for ver_key, version in (("vb2", 2), ("vb3", 3)):
        runtime = WORK6 / "runtime" / ("VBRUN200.DLL" if version == 2 else "VBRUN300.DLL")
        agg = {
            "statements": 0, "restored": 0, "partial": 0,
            "reason_stmts": collections.Counter(),      # 含該根因的 partial 敘述數
            "sole_reason_stmts": collections.Counter(),  # 唯一根因敘述數
            "reason_token_hits": collections.Counter(),  # 根因 token 出現次數
            "detail": collections.Counter(),             # (reason,token,mnemonic)
            "sole_detail": collections.Counter(),        # 唯一根因時的 token 明細
            "restored_risks": collections.Counter(),
            "partial_risks": collections.Counter(),
            "token_total": collections.Counter(),        # (token,mnemonic,family)
            "token_in_partial": collections.Counter(),
            "operand_patterns": collections.defaultdict(collections.Counter),
        }
        for s in sources[ver_key]:
            exe = WORK6 / s["dir"] / s["main_exe"]
            rep = dec.analyze(str(exe), runtime_path=str(runtime))
            # VB2 call_names 重建（同 analyze_vb23：desc_off -> 推定名）
            call_names = {int(k): v["name"] for k, v in rep["proc_names"].items()}
            st = collections.Counter()
            for mod in rep["modules"]:
                for proc in mod["procs"]:
                    for stmt in split_statements(version, proc["instructions"]):
                        meaningful = [i for i in stmt if not (
                            (i["mnemonic"] or "").startswith(
                                ("PROC_EPILOGUE", "PROC_CLEANUP", "END_PROC",
                                 "LOCAL_CLEANUP", "MARK_", "NOP", "END_MARK",
                                 "EXPR_MARK", "STMT_MARK")))]
                        if not meaningful:
                            continue
                        partial, reasons, detail, risks = analyze_stmt(stmt, call_names)
                        st["statements"] += 1
                        agg["statements"] += 1
                        for insn in stmt:
                            key = (insn["token"], insn["mnemonic"] or "?",
                                   bool(insn.get("family")))
                            agg["token_total"][key] += 1
                            if partial:
                                agg["token_in_partial"][key] += 1
                            agg["operand_patterns"][(insn["token"],
                                insn["mnemonic"] or "?")][tuple(insn["operands"][:4])] += 1
                        if partial:
                            st["partial"] += 1
                            agg["partial"] += 1
                            for r in reasons:
                                agg["reason_stmts"][r] += 1
                            if len(reasons) == 1:
                                r = next(iter(reasons))
                                agg["sole_reason_stmts"][r] += 1
                                for (rr, tok, m), c in detail.items():
                                    agg["sole_detail"][(rr, tok, m)] += 1
                            for (r, tok, m), c in detail.items():
                                agg["detail"][(r, tok, m)] += c
                                agg["reason_token_hits"][r] += c
                            for r in risks:
                                agg["partial_risks"][r] += 1
                        else:
                            st["restored"] += 1
                            agg["restored"] += 1
                            for r in risks:
                                agg["restored_risks"][r] += 1
            tot = rep["totals"]
            out["samples"].append({
                "version": version, "title": s["title"], "exe": s["main_exe"],
                "statements": st["statements"], "restored": st["restored"],
                "partial": st["partial"],
                "decoder_statements": tot["pseudo_statements"],
                "decoder_restored": tot["pseudo_restored"],
                "match": st["statements"] == tot["pseudo_statements"]
                         and st["restored"] == tot["pseudo_restored"],
                "tokens": tot["tokens"], "family": tot["family"],
                "precise": tot["precise"], "known": tot["known"],
            })
            print(f"VB{version} {s['title']}: stmt={st['statements']} "
                  f"restored={st['restored']} partial={st['partial']} "
                  f"match_decoder={out['samples'][-1]['match']}")
        # 序列化
        def ser_counter(c, limit=None):
            items = sorted(c.items(), key=lambda kv: -kv[1])
            if limit:
                items = items[:limit]
            return [{"key": [str(x) for x in k] if isinstance(k, tuple) else k,
                     "count": v} for k, v in items]
        out["by_version"][f"vb{version}"] = {
            "statements": agg["statements"], "restored": agg["restored"],
            "partial": agg["partial"],
            "restored_pct": round(100 * agg["restored"] / agg["statements"], 2),
            "reason_stmts": dict(agg["reason_stmts"].most_common()),
            "sole_reason_stmts": dict(agg["sole_reason_stmts"].most_common()),
            "reason_token_hits": dict(agg["reason_token_hits"].most_common()),
            "detail_top": ser_counter(agg["detail"], 120),
            "sole_detail_top": ser_counter(agg["sole_detail"], 80),
            "restored_risks": dict(agg["restored_risks"].most_common()),
            "partial_risks": dict(agg["partial_risks"].most_common()),
            "family_tokens": ser_counter(collections.Counter(
                {k: v for k, v in agg["token_total"].items() if k[2]}), 500),
            "unknown_tokens": ser_counter(collections.Counter(
                {k: v for k, v in agg["token_total"].items() if k[1] == "?"}), 700),
            "operand_patterns_top": {
                f"{tok:04x} {m}": [[list(k), v] for k, v in
                                   c.most_common(6)]
                for (tok, m), c in sorted(
                    agg["operand_patterns"].items(),
                    key=lambda kv: -sum(kv[1].values()))[:160]},
        }
        v = out["by_version"][f"vb{version}"]
        print(f"== VB{version}: {v['restored']}/{v['statements']} "
              f"= {v['restored_pct']}%  partial={v['partial']}")
        print("   reason_stmts:", v["reason_stmts"])
        print("   sole_reason :", v["sole_reason_stmts"])
        print("   restored_risks:", v["restored_risks"])
    (HERE / "stats_partial.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1))
    lines = []
    for s in out["samples"]:
        lines.append(f"VB{s['version']} {s['title']}: {s['restored']}/"
                     f"{s['statements']} restored, partial {s['partial']}, "
                     f"與解碼器計數一致={s['match']}")
    for k, v in out["by_version"].items():
        lines.append(f"\n{k}: restored {v['restored']}/{v['statements']} "
                     f"({v['restored_pct']}%), partial {v['partial']}")
        lines.append(f"  含根因敘述: {v['reason_stmts']}")
        lines.append(f"  唯一根因敘述: {v['sole_reason_stmts']}")
        lines.append(f"  根因 token 次數: {v['reason_token_hits']}")
        lines.append(f"  restored 風險: {v['restored_risks']}")
        lines.append(f"  partial 風險: {v['partial_risks']}")
        lines.append("  明細 top40 (reason, token, mnemonic, 次數):")
        for d in v["detail_top"][:40]:
            lines.append(f"    {d['key']} x{d['count']}")
    (HERE / "stats_partial.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
