#!/usr/bin/env python3
"""v34 B: MUSCLE.VBX MHPEEKBYTE/MHPOKEBYTE 本體靜態反組譯（不執行）。
沿用 v33 dll_probe.parse_ne。"""
import os, re, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v33", "b_sig_declare"))
from dll_probe import parse_ne

TARGETS = [
    ('work_v13/blind/samples/WIZFMT30_ZIP/extracted/MUSCLE.VBX',
     ['MHPEEKBYTE', 'MHPOKEBYTE', 'MHPEEKWORDVB', 'MHPOKEWORDVB',
      'INP', 'OUT']),
    ('work_v26/e_blind/samples/VB3_DISKERS_ZIP/extracted/MUSCLE.VBX',
     ['MHPEEKBYTE', 'MHPOKEBYTE']),
]

def probe(rel, func, nbytes=800):
    path = os.path.join(ROOT, rel)
    data, segs, entries, res, nonres, imports = parse_ne(path)
    names = {**res, **nonres}
    hit = [k for k in names if k.lower() == func.lower()]
    print(f"\n== {func} @ {rel}")
    if not hit:
        print("  NOT EXPORTED; exports sample:",
              [k for k in names if 'PEEK' in k.upper() or 'POKE' in k.upper()])
        return
    ord_ = names[hit[0]]; seg, off, flag = entries[ord_]
    s = segs[seg - 1]
    blob = data[s['file_off']:s['file_off'] + s['length']]
    tmp = '/tmp/muscle_seg.bin'; open(tmp, 'wb').write(blob)
    end = min(off + nbytes, len(blob))
    out = subprocess.run(['objdump', '-D', '-b', 'binary', '-m', 'i8086',
                          f'--start-address={off}', f'--stop-address={end}',
                          tmp], capture_output=True, text=True).stdout
    lines = [l for l in out.splitlines() if '\t' in l]
    body = []
    for l in lines:
        body.append(l)
        if re.search(r'\blret\b', l):
            break
    print(f"  ord={ord_} seg={seg} off={off:#x} insns={len(body)}")
    for l in body:
        print("   ", l.strip())

if __name__ == '__main__':
    for rel, fns in TARGETS:
        for fn in fns:
            probe(rel, fn)
