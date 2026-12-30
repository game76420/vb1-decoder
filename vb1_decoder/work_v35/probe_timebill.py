#!/usr/bin/env python3
"""TIMEBILL desync 根因探針（靜態分析，不執行樣本/runtime）。"""
import os, struct, subprocess, sys, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)
import vb1_decoder as D

exe = os.path.join(ROOT, "work_v35/e_blind/samples/MEDLEY_SE200040/extracted/TIMEBILL.EXE")
rt = os.path.join(ROOT, "work_v3/orig/vbrun100.dll")
rep = D.analyze(exe, rt)
for mod in rep["modules"]:
    for p in mod.get("procs") or []:
        if p.get("desync_off") is not None:
            print("module", mod.get("name"), "proc", p.get("name"),
                  "desync_off", p["desync_off"], hex(p["desync_off"]),
                  "code_start", p.get("code_start"), "code_end", p.get("code_end"))
            ins = p["instructions"]
            for i, x in enumerate(ins[-25:], len(ins) - 25):
                print(i, hex(x["off"]), hex(x["token"]), x.get("mnemonic"),
                      x.get("operands"), "oplen", x.get("oplen"))

# handler 位元組 + objdump 反組譯
h = D.HandlerTable(open(rt, "rb").read())
for tok in (0x2928, 0x0CCE, 0x02B2, 0x021E):
    print(f"\n=== handler {tok:#06x} operand_len={h.operand_len(tok)} "
          f"bytes {h.code[tok:tok+48].hex(' ')}")
    with tempfile.NamedTemporaryFile(delete=False) as f:
        f.write(h.code[tok:tok+64]); path = f.name
    out = subprocess.run(["objdump", "-D", "-b", "binary", "-m", "i8086",
                          "--adjust-vma=%d" % tok, path],
                         capture_output=True, text=True).stdout
    os.unlink(path)
    print("\n".join(l for l in out.splitlines() if ":\t" in l))
