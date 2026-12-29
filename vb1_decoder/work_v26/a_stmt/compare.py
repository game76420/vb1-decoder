#!/usr/bin/env python3
"""對照兩份 harvest json：totals + delta reason 差異。"""
import collections, json, sys
def load(p):
    d = json.load(open(p, encoding="utf-8"))
    tot = {r["name"]: r.get("totals") or {} for r in d}
    reasons = collections.Counter()
    for r in d:
        for s in r["stmts"]:
            for k, v in (s.get("delta") or {}).items():
                reasons[k] += v
    return tot, reasons
a_tot, a_r = load(sys.argv[1]); b_tot, b_r = load(sys.argv[2])
for name in sorted(set(a_tot) | set(b_tot)):
    a, b = a_tot.get(name, {}), b_tot.get(name, {})
    print(name, f"{a.get('pseudo_restored')}/{a.get('pseudo_statements')}",
          "->", f"{b.get('pseudo_restored')}/{b.get('pseudo_statements')}",
          "desync", a.get("desyncs"), "->", b.get("desyncs"))
print("TOTAL restored", sum(v.get("pseudo_restored") or 0 for v in a_tot.values()),
      "->", sum(v.get("pseudo_restored") or 0 for v in b_tot.values()),
      "stmts", sum(v.get("pseudo_statements") or 0 for v in a_tot.values()),
      "->", sum(v.get("pseudo_statements") or 0 for v in b_tot.values()))
for k in sorted(set(a_r) | set(b_r), key=lambda k: -(abs(b_r[k] - a_r[k]))):
    if a_r[k] != b_r[k]:
        print(f"  {k}: {a_r[k]} -> {b_r[k]} ({b_r[k]-a_r[k]:+d})")
