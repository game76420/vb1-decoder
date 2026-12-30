#!/usr/bin/env python3
"""v33 B: Declare 剩 13 支之 DLL 本體靜態證據彙整（只反組譯，不執行）。
對每個匯出函數反組譯較大範圍，彙整 lret imm（frame 清理量）、
[bp+disp] 存取偏移與存取寬度線索。"""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dll_probe import parse_ne

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TARGETS = [
    ('work_v13/blind/samples/BENV232_ZIP/extracted/PRINTENV.DLL', 'PrinterDialog'),
    ('work_v15/blind/samples/QDLR207_ZIP/extracted/QPRO200.DLL', 'EnumWins'),
    ('work_v15/blind/samples/QDLR207_ZIP/extracted/QPRO200.DLL', 'SortT'),
    ('work_v15/blind/samples/QDLR207_ZIP/extracted/QPRO200.DLL', 'SortT2'),
    ('work_v16/blind_vb3/samples/MLTLBL_ZIP/extracted/QPRO200.DLL', 'Find'),
    ('work_v16/blind_vb2/samples/WMM131_ZIP/extracted/JQWK.DLL', 'Jlongtoqwk'),
    ('work_v16/blind_vb2/samples/WMM131_ZIP/extracted/JQWK.DLL', 'JQWKToLong'),
    ('work_v16/blind_vb3/samples/NETCHESS_ZIP/extracted/CHESS.DLL', 'Test'),
    ('work_v16/blind_vb3/samples/NETCHESS_ZIP/extracted/CHESS.DLL', 'TestString'),
    ('work_v6/samples/vb2/neural-ned/NEDCALC.DLL', 'Stab_NED'),
    ('work_v6/samples/vb2/neural-ned/NEDCALC.DLL', 'Train_NED'),
]

def probe(rel, func, nbytes=2600):
    path = os.path.join(ROOT, rel)
    data, segs, entries, res, nonres, imports = parse_ne(path)
    names = {**res, **nonres}
    hit = [k for k in names if k.lower() == func.lower()]
    print(f"\n== {func} @ {rel}")
    if not hit:
        print("  NOT EXPORTED"); return
    ord_ = names[hit[0]]; seg, off, flag = entries[ord_]
    s = segs[seg - 1]
    blob = data[s['file_off']:s['file_off'] + s['length']]
    tmp = '/tmp/dllseg2.bin'; open(tmp, 'wb').write(blob)
    end = min(off + nbytes, len(blob))
    out = subprocess.run(['objdump', '-D', '-b', 'binary', '-m', 'i8086',
                          f'--start-address={off}', f'--stop-address={end}', tmp],
                         capture_output=True, text=True).stdout
    lines = [l for l in out.splitlines() if '\t' in l]
    # 截到第一個 lret 之後數行（函數本體結束線索）
    body = []
    for l in lines:
        body.append(l)
        if re.search(r'\blret\b', l):
            break
    print(f"  ord={ord_} seg={seg} off={off:#x} seglen={len(blob)} "
          f"insns_to_first_lret={len(body)}")
    for l in body:
        if re.search(r'\blret\b', l):
            print("  LRET:", l.strip())
    bp = {}
    for l in body:
        for m in re.finditer(r'(-?0x[0-9a-f]+)\(%bp\)', l):
            d = int(m.group(1), 16)
            if d >= 6:
                bp.setdefault(d, []).append(l.split('\t')[-1].strip())
    for d in sorted(bp):
        ex = bp[d][:4]
        print(f"  [bp+{d:#x}] x{len(bp[d])}: {ex}")
    # les/lds far ptr 載入
    for l in body:
        if re.search(r'\b(les|lds)\b.*\(%bp\)', l):
            print("  FARPTR:", l.split('\t')[-1].strip())

if __name__ == '__main__':
    for rel, fn in TARGETS:
        probe(rel, fn)
