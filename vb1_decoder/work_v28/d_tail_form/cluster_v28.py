#!/usr/bin/env python3
"""v27D harvest 聚類：各 reason 形狀/範例。用法 cluster_v27.py harvest.json [reason...]"""
import collections, json, sys
d=json.load(open(sys.argv[1],encoding="utf-8"))
stmts=[s for r in d for s in r["stmts"]]
reasons=sys.argv[2:] or sorted({k for s in stmts for k in (s.get("delta") or {})},
                               key=lambda k:-sum((s.get("delta") or {}).get(k,0) for s in stmts))[:12]
for reason in reasons:
    sel=[s for s in stmts if (s.get("delta") or {}).get(reason)]
    print(f"\n### {reason} stmts={len(sel)}")
    shapes=collections.Counter(); ex={}
    toks=collections.Counter()
    for s in sel:
        sig=tuple((x[1] or "UNK") for x in s["insns"])
        shapes[sig]+=1; ex.setdefault(sig,s)
        for t,m,o in s["insns"]:
            if m and ("GUESS" in m or m.startswith(("DISPATCH_","RUNTIME_STMT","PRINT_","GRAPHICS","CASE_","ON_ERROR","VARIANT_LOAD","LOAD_DESC"))):
                toks[(s["ver"],hex(t),m,tuple(o))]+=1
    print(" tokens:",toks.most_common(12))
    for sig,v in shapes.most_common(6):
        s=ex[sig]
        print(f" {v}x {s['sample']} VB{s['ver']} {s['proc']} @{s['off']:#x} parts={str(s['parts'][:2])[:130]} resid={str(s.get('resid'))[:80]}")
        print("   ",[(hex(t),m,o) for t,m,o in s["insns"]][:18])
