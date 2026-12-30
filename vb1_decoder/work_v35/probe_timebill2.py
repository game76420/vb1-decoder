#!/usr/bin/env python3
"""TIMEBILL 對齊假設試走：2928/0CCE oplen 組合評分（靜態）。"""
import collections, os, struct, subprocess, sys, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)
import vb1_decoder as D

exe = os.path.join(ROOT, "work_v35/e_blind/samples/MEDLEY_SE200040/extracted/TIMEBILL.EXE")
rt = os.path.join(ROOT, "work_v3/orig/vbrun100.dll")
rep = D.analyze(exe, rt)
# 取 module blob：經 NE 資源重取（analyze 不回 blob，用內部 API）
data = open(exe, "rb").read()
print("analyze keys", list(rep.keys()))
for mod in rep["modules"]:
    for p in mod.get("procs") or []:
        if p.get("desync_off") is not None:
            ins = p["instructions"]
            for i, x in enumerate(ins):
                if 680 <= i <= 700:
                    print(i, hex(x["off"]), hex(x["token"]), x.get("mnemonic"), x.get("operands"))
            print("pseudo around:")
            pb = mod.get("pseudo_basic") or {}
            for k, lines in pb.items():
                if "Standard_Click" in str(k):
                    for ln in lines:
                        print(" ", ln)
                    break

h = D.HandlerTable(open(rt, "rb").read())
for tok in (0x2975, 0x2990, 0x298D, 0x41D6, 0x0541):
    print(f"\n=== handler {tok:#06x} oplen={h.operand_len(tok)} bytes {h.code[tok:tok+40].hex(' ')}")
    with tempfile.NamedTemporaryFile(delete=False) as f:
        f.write(h.code[tok:tok+56]); path = f.name
    out = subprocess.run(["objdump", "-D", "-b", "binary", "-m", "i8086",
                          "--adjust-vma=%d" % tok, path], capture_output=True, text=True).stdout
    os.unlink(path)
    print("\n".join(l for l in out.splitlines() if ":\t" in l))
