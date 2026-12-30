#!/usr/bin/env python3
"""依 token 查 harvest 語境：cluster2_v29.py harvest.json ver:token [n]"""
import collections, json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
ver, tok = sys.argv[2].split(":"); ver = int(ver); tok = int(tok, 0)
n = int(sys.argv[3]) if len(sys.argv) > 3 else 8
sel = []
for r in d:
    for s in r["stmts"]:
        if s.get("ver") == ver and any(t == tok for t, m, o in s["insns"]):
            sel.append(s)
print(f"VB{ver} {tok:#x} stmts={len(sel)} samples={collections.Counter(s['sample'] for s in sel)}")
print("delta", collections.Counter(k for s in sel for k in (s.get('delta') or {})))
ops = collections.Counter(tuple(o) for s in sel for t, m, o in s["insns"] if t == tok)
print("operands", ops.most_common(12))
prev = collections.Counter(); nxt = collections.Counter()
for s in sel:
    ins = s["insns"]
    for i, (t, m, o) in enumerate(ins):
        if t == tok:
            prev[ins[i-1][1] if i else None] += 1
            nxt[ins[i+1][1] if i+1 < len(ins) else None] += 1
print("prev", prev.most_common(10)); print("next", nxt.most_common(10))
for s in sel[:n]:
    print(f"\n{s['sample']} {s['proc']} @{s['off']:#x} parts={str(s['parts'][:3])[:200]} resid={s.get('resid')} delta={s.get('delta')}")
    print("  ", [(hex(t), m, o) for t, m, o in s["insns"]][:20])
