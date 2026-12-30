#!/usr/bin/env python3
"""Trace stack for one sample/proc/off range. Usage trace_one.py exe rt proc_substr off_lo off_hi [decoder]"""
import importlib.util, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
exe, rt, proc_sub, lo, hi = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4], 0), int(sys.argv[5], 0)
dec = sys.argv[6] if len(sys.argv) > 6 else os.path.join(os.path.dirname(__file__), "pkg_before_decoder.py")
src = open(dec, encoding="utf-8").read()
src = src.replace("import collections", "import collections\nTRACE_PROC=''\nTRACE_LO=0\nTRACE_HI=0", 1)
anchor = '        tok, m, ops = insn["token"], insn["mnemonic"] or "", insn["operands"]'
assert anchor in src
src = src.replace(anchor, anchor + '''
        _tr = TRACE_PROC in proc_name and TRACE_LO <= insn["off"] <= TRACE_HI
        if _tr:
            print(f"@{insn['off']:#x} {m} {ops} stack={list(stack)} widths={list(widths)}")''', 1)
p = os.path.join(os.path.dirname(__file__), "trace_decoder.py")
open(p, "w", encoding="utf-8").write(src)
s = importlib.util.spec_from_file_location("tr", p)
D = importlib.util.module_from_spec(s); s.loader.exec_module(D)
D.TRACE_PROC = proc_sub; D.TRACE_LO = lo; D.TRACE_HI = hi
r = D.analyze(os.path.join(ROOT, exe), os.path.join(ROOT, rt))
print("totals", r["totals"].get("pseudo_restored"), "/", r["totals"].get("pseudo_statements"), "desync", r["totals"].get("desyncs"))
