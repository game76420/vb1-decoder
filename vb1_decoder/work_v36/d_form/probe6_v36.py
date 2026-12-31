#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v36D probe6: 反組譯字型快取段模板引用處 (VB1 seg74/VB2 seg26/VB3 seg28)。"""
import os, struct, subprocess, sys, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "pkg_before"))
import vb1_decoder as D

def dis(blob, base):
    with tempfile.NamedTemporaryFile(delete=False) as f:
        f.write(blob); p = f.name
    out = subprocess.run(["objdump", "-D", "-b", "binary", "-m", "i8086",
                          "--adjust-vma=%d" % base, p],
                         capture_output=True, text=True).stdout
    os.unlink(p)
    return "\n".join(l for l in out.splitlines() if ":\t" in l)

CASES = [("work_v3/orig/vbrun100.dll", 74, 0x22d6),
         ("work_v6/runtime/VBRUN200.DLL", 26, 0xb46),
         ("work_v6/runtime/VBRUN300.DLL", 28, 0xbf0)]
for rel, segn, tmpl in CASES:
    data = open(os.path.join(ROOT, rel), "rb").read()
    ne = D.NEFile(data)
    seg = [s for s in ne.segments if s["index"] == segn][0]
    blob = data[seg["file_off"]:seg["file_off"] + seg["length"]]
    print(f"\n== {rel} seg{segn} len={seg['length']:#x} tmpl={tmpl:#x}")
    for op, name in ((b"\xbe", "mov si"), (b"\x68", "push"),
                     (b"\xa3", "mov [tmpl],ax"), (b"\xbf", "mov di"),
                     (b"\xbb", "mov bx"), (b"\xb8", "mov ax")):
        pat = op + struct.pack("<H", tmpl)
        offs = []
        i = 0
        while True:
            i = blob.find(pat, i)
            if i < 0:
                break
            offs.append(i); i += 1
        print(f"  {name} tmpl hits {[hex(o) for o in offs]}")
    # 反組譯引用前後
    if segn in (74, 26):
        start = 0x780 if segn == 26 else 0x7f0
        print(dis(blob[start:start + 0x520], start))
