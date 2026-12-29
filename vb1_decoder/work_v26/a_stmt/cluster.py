#!/usr/bin/env python3
"""聚類 partial 敘述：python3 cluster.py harvest.json [reason ...]"""
import collections, json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
stmts = [s for r in d for s in r["stmts"]]
print("samples", [(r["name"], r.get("totals")) for r in d])
print("stmts", len(stmts))
reasons = sys.argv[2:] or None
tot = collections.Counter()
for s in stmts:
    for k, v in (s.get("delta") or {}).items():
        tot[k] += v
print(tot.most_common(30))
for reason in (reasons or [k for k, _ in tot.most_common(12)]):
    sel = [s for s in stmts if (s.get("delta") or {}).get(reason)]
    c = collections.Counter(); ex = {}
    for s in sel:
        for tok, m, ops in s["insns"]:
            key = (s["ver"], tok, m)
            c[key] += 1; ex.setdefault(key, s)
    print(f"\n== {reason} stmts={len(sel)}")
    for (ver, tok, m), v in c.most_common(18):
        s = ex[(ver, tok, m)]
        print(v, f"VB{ver}", hex(tok), m, "|", s["sample"], s["proc"],
              "|", s["parts"][:2], "| resid", s.get("resid"),
              "|", [(x[1], x[2]) for x in s["insns"]][:16])
