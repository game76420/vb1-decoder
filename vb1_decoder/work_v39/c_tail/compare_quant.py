#!/usr/bin/env python3
"""v38 vs v39C 量化逐支對照。用法 compare_quant.py [v38.json] [v39.json] [out.log]"""
import collections, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
a_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "work_v38", "quant_v38.json")
b_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "quant_v39.json")
out_path = sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, "quant_diff.log")
A = json.load(open(a_path, encoding="utf-8")); B = json.load(open(b_path, encoding="utf-8"))
def key(s): return (s["name"], s["rel"], s["group"])
am = {key(s): s for s in A["samples"]}; bm = {key(s): s for s in B["samples"]}
assert set(am) == set(bm), (len(am), len(bm))
lines = []
def emit(x=""): lines.append(x); print(x)
for k in ("all479", "all458", "blind38", "all479_VB1", "all479_VB2", "all479_VB3",
          "all458_VB1", "all458_VB2", "all458_VB3"):
    x, y = A["agg"][k], B["agg"][k]
    emit(f"{k}: v38 {x['restored']}/{x['statements']}={x['pct']}% desync{x['desyncs']} -> "
         f"v39C {y['restored']}/{y['statements']}={y['pct']}% desync{y['desyncs']} "
         f"(restored {y['restored']-x['restored']:+d}, 分母 {y['statements']-x['statements']:+d})")
emit(f"errors v38={A['meta']['errors']} v39C={B['meta']['errors']}")
imp, reg, den, des = [], [], [], []
for k in am:
    x, y = am[k], bm[k]
    dr = (y["restored"] or 0) - (x["restored"] or 0)
    ds = (y["statements"] or 0) - (x["statements"] or 0)
    dd = (y["desyncs"] or 0) - (x["desyncs"] or 0)
    row = (k[0], k[2], x["ver"], x["restored"], x["statements"], y["restored"], y["statements"], dr, ds, dd)
    if dr > 0: imp.append(row)
    if dr < 0: reg.append(row)
    if ds: den.append(row)
    if dd: des.append(row)
for title, rows in (("改善", imp), ("退步", reg), ("分母變化", den), ("desync變化", des)):
    emit(f"\n{title} {len(rows)} 支:")
    for r in sorted(rows, key=lambda r: (r[7], r[0])):
        emit(f"  {r[0]} [{r[1]} VB{r[2]}] {r[3]}/{r[4]} -> {r[5]}/{r[6]} "
             f"(restored {r[7]:+d}, 分母 {r[8]:+d}, desync {r[9]:+d})")
for k in ("all479", "all458"):
    ra = collections.Counter(A["agg"][k]["reasons"]); rb = collections.Counter(B["agg"][k]["reasons"])
    emit(f"\n{k} reason 變化 (v39C-v38):")
    for r in sorted(set(ra) | set(rb), key=lambda r: (rb[r] - ra[r], r)):
        if rb[r] != ra[r]: emit(f"  {r}: {ra[r]} -> {rb[r]} ({rb[r]-ra[r]:+d})")
    emit(f"{k} unknown={rb.get('unknown',0)} family={sum(v for r,v in rb.items() if 'family' in r)}")
open(out_path, "w", encoding="utf-8").write("\n".join(lines) + "\n")
