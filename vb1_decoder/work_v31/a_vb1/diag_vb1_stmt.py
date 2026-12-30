#!/usr/bin/env python3
"""diag_vb1_stmt.py <decoder> <sample> <regex> [max]"""
import importlib.util, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v30"))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v24"))
import collect as C
from quant_v30 import plan311
s = importlib.util.spec_from_file_location("dec", os.path.abspath(sys.argv[1]))
D = importlib.util.module_from_spec(s); s.loader.exec_module(D)
pat, rx, mx = sys.argv[2].lower(), re.compile(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 8
for name, rel, ver, grp in plan311():
    if pat not in name.lower() or ver != 1:
        continue
    r = D.analyze(os.path.join(ROOT, rel), os.path.join(ROOT, C.RT[ver]))
    print(name, r["totals"].get("pseudo_restored"), "/",
          r["totals"].get("pseudo_statements"))
    shown = 0
    for mod in r.get("modules", []):
        procs = {p["name"] or "(init)": p for p in mod.get("procs", [])}
        for proc, lines in (mod.get("pseudo_basic") or {}).items():
            for ln in lines:
                if not rx.search(ln) or shown >= mx:
                    continue
                shown += 1
                print(proc, ln.strip())
                m = re.search(r"@([0-9a-fA-F]+)\s*$", ln.strip())
                p = procs.get(proc)
                if m and p:
                    off = int(m.group(1), 16)
                    ins = [i for i in p["instructions"]
                           if off - 2 <= i["off"] <= off + 40]
                    # 敘述界:取 off 起至下一 BOS 前(近似 12 個)
                    print("   ", [(hex(i["token"]), i["mnemonic"],
                                   i["operands"]) for i in ins[:14]])
