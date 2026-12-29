#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""加權可接受% + Wilson 95% CI（同 v20/v21 口徑）。"""
import json, math, collections
samples = json.load(open("manual_samples_v22.json", encoding="utf-8"))
verdicts = json.load(open("verdicts_v22.json", encoding="utf-8"))
pools = json.load(open("pools_v22.json", encoding="utf-8"))["pools"]

def wilson(k, n, z=1.959964):
    if n == 0: return (0.0, 0.0)
    p = k / n; d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d
    h = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return (max(0.0, c-h), min(1.0, c+h))

def group(prefix, exclude_cats=()):
    by = collections.defaultdict(lambda: [0, 0])
    for s in samples:
        if not s["id"].startswith(prefix) or s["category"] in exclude_cats:
            continue
        by[s["category"]][1] += 1
        if verdicts[s["id"]][0] in ("correct", "identity"):
            by[s["category"]][0] += 1
    num = den = 0.0; k = n = 0; layers = {}
    for cat, (a, t) in sorted(by.items()):
        pool = pools[f"{prefix}:{cat}"]
        num += pool * a / t; den += pool; k += a; n += t
        layers[cat] = {"accept": a, "n": t, "pool": pool}
    lo, hi = wilson(k, n)
    return {"n": n, "accept": k, "unweighted": k/n if n else None,
            "weighted": num/den if den else None, "pool_den": den,
            "wilson95": [lo, hi], "layers": layers}

out = {"seed": 20270112,
       "VB2": group("VB2"), "VB3": group("VB3"),
       "VB1_old": group("VB1"),
       "VB1_new": group("VB1", exclude_cats=("comment_only",))}
# VB2+VB3 合併加權（池加權）與未加權 Wilson
num = sum(out[g]["weighted"]*out[g]["pool_den"] for g in ("VB2", "VB3"))
den = sum(out[g]["pool_den"] for g in ("VB2", "VB3"))
k = out["VB2"]["accept"] + out["VB3"]["accept"]
n = out["VB2"]["n"] + out["VB3"]["n"]
out["VB23"] = {"n": n, "accept": k, "unweighted": k/n,
               "weighted": num/den, "pool_den": den,
               "wilson95": list(wilson(k, n))}
out["errors"] = {i: v for i, v in verdicts.items() if v[0] == "error"}
json.dump(out, open("verdict_stats_v22.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
for g in ("VB2", "VB3", "VB23", "VB1_old", "VB1_new"):
    d = out[g]
    print(g, f"n={d['n']} accept={d['accept']} unweighted={d['unweighted']*100:.2f}% "
             f"weighted={d['weighted']*100:.2f}% pool={d['pool_den']:.0f} "
             f"Wilson95={d['wilson95'][0]*100:.1f}-{d['wilson95'][1]*100:.1f}%")
    if "layers" in d:
        print("  ", {c: f"{v['accept']}/{v['n']} pool{v['pool']}" for c, v in d["layers"].items()})
