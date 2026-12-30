#!/usr/bin/env python3
"""v29A step 模型 synthetic 驗證（不執行樣本，只餵 insn dict）。"""
import importlib.util, os
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "dec", os.path.join(HERE, "pkg_after_decoder.py"))
d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)

def insn(off, tok, mn, ops=()):
    return {"off": off, "token": tok, "mnemonic": mn,
            "operands": list(ops), "family": False}

def run(name, insns, expect_substr):
    lines, stats = d._vb23_pseudo_proc(3, name, insns, {})
    text = "\n".join(lines)
    ok = expect_substr in text and stats["restored"] >= 1
    print(("PASS" if ok else "FAIL"), name, "|", expect_substr)
    if not ok:
        print(text); print(dict(stats))
    return ok

results = []
# InStr 三引數：start, string, sub
results.append(run("instr", [
    insn(0, 0x37ED, "PUSH_1"), insn(2, 0x2D21, "LOAD_LOCAL_TYPED", [58]),
    insn(6, 0x389A, "PUSH_STRING_INLINE", [112, 1]),
    insn(12, 0x7535, "INSTR_FN_3ARG"),
    insn(14, 0x2F38, "STORE_LOCAL_INT", [62])], 'InStr(1, local_003a, "")'))
# GET_PROP_INT
results.append(run("getprop", [
    insn(0, 0x4A6E, "LOAD_DESC", [478]),
    insn(4, 0x4A3A, "GET_PROP_INT", [72]),
    insn(8, 0x3500, "IF_FALSE_BRANCH", [100])], "prop_48"))
# Case 範圍
results.append(run("caserange", [
    insn(0, 0x3834, "PUSH_IMM16", [65]),
    insn(4, 0x43F9, "CASE_RANGE_VARIANT_LO"),
    insn(6, 0x0CBD, "DUP_SELECT_C", [1304, 1294]),
    insn(12, 0x3834, "PUSH_IMM16", [90]),
    insn(16, 0x43E8, "CASE_RANGE_VARIANT_HI"),
    insn(18, 0x0D2F, "IF_BRANCH2", [200, 100])],
    "((65 <= select_expr) And (select_expr <= 90))"))
# For Variant 顯式 Step
results.append(run("forvariant", [
    insn(0, 0x3200, "LOAD_LOCAL_ADDR_C", [1254]),
    insn(4, 0x37ED, "PUSH_1"), insn(6, 0x2CC4, "LOAD_DESC_C", [1270]),
    insn(10, 0x3804, "PUSH_4"),
    insn(12, 0x1AAE, "FOR_VARIANT_CODE", [65464, 100])], "Step 4"))
# Next Long B
results.append(run("nextlong", [
    insn(0, 0x3200, "LOAD_LOCAL_ADDR_C", [1254]),
    insn(4, 0x1D08, "NEXT_LONG_B", [65464, 100])], "Next local_04e6"))
# Sgn B
results.append(run("sgn", [
    insn(0, 0x2CF0, "LOAD_DESC_SINGLE", [388]),
    insn(4, 0x3BE8, "SGN_FN_B"),
    insn(6, 0x2F74, "STORE_LOCAL_SINGLE", [404])], "Sgn("))
# IF_ZERO_FPU
results.append(run("ifzero", [
    insn(0, 0x389A, "PUSH_STRING_INLINE", [8, 1]),
    insn(6, 0x76A2, "VAL_FN"),
    insn(8, 0x3496, "IF_ZERO_FPU", [0x462])], "= 0) Then GoTo @0x462"))
print(f"{sum(results)}/{len(results)} PASS")
raise SystemExit(0 if all(results) else 1)
