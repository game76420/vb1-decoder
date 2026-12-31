#!/usr/bin/env python3
"""反組譯 VB40016 指定 segment:offset（靜態）。用法: disasm_rt.py 18:1e32 17:ed8"""
import os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vb1_decoder as D
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
data = open(os.path.join(ROOT, "work_v38/personal_src/runtime/VB40016.DLL"), "rb").read()
ne = D.NEFile(data)
for a in sys.argv[1:]:
    seg_i, off = a.split(":"); seg_i = int(seg_i); off = int(off, 16)
    code = ne.segment_bytes(ne.segments[seg_i - 1])
    tmp = os.path.join(tempfile.gettempdir(), f"vb40016_seg{seg_i}.bin")
    open(tmp, "wb").write(code)
    print(f"\n== seg{seg_i}:{off:04x} len={len(code)}")
    out = subprocess.run(["objdump", "-D", "-b", "binary", "-m", "i8086",
                          "-M", "intel", f"--start-address={off:#x}",
                          f"--stop-address={off+0x90:#x}", tmp],
                         capture_output=True, text=True).stdout
    for l in out.splitlines():
        if ":" in l and "\t" in l:
            parts = l.split("\t")
            print("  ", parts[0].strip(), parts[-1].strip())
            if parts[-1].strip().startswith("ret"):
                break
