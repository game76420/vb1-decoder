#!/usr/bin/env python3
"""compare_quant.py <before.json> <after.json>"""
import json, sys
b = json.load(open(sys.argv[1], encoding="utf-8"))
a = json.load(open(sys.argv[2], encoding="utf-8"))
for k in ("all311", "all311_VB1", "all311_VB2", "all311_VB3",
          "main31_VB2", "main31_VB3"):
    if k in b["agg"] and k in a["agg"]:
        x, y = b["agg"][k], a["agg"][k]
        print(k, f"{x['restored']}/{x['statements']}={x['pct']}% -> "
              f"{y['restored']}/{y['statements']}={y['pct']}% "
              f"(restored {y['restored']-x['restored']:+d}, "
              f"stmt {y['statements']-x['statements']:+d}, "
              f"desync {x['desyncs']}->{y['desyncs']})")
for k in ("all311", "all311_VB1", "all311_VB2", "all311_VB3"):
    rb = b["agg"][k].get("reasons", {}); ra = a["agg"][k].get("reasons", {})
    keys = sorted(set(rb) | set(ra), key=lambda t: -abs(ra.get(t, 0) - rb.get(t, 0)))
    print(k, "reasons delta",
          [(t, rb.get(t, 0), ra.get(t, 0)) for t in keys[:15]
           if rb.get(t, 0) != ra.get(t, 0)])
bm = {(s["name"], s["rel"]): s for s in b["samples"]}
up = down = same = 0; gains = []
for s in a["samples"]:
    o = bm.get((s["name"], s["rel"]))
    if o is None:
        continue
    d = s["restored"] - o["restored"]
    if d > 0:
        up += 1; gains.append((d, s["name"], s["ver"]))
    elif d < 0:
        down += 1; gains.append((d, s["name"], s["ver"]))
    else:
        same += 1
print(f"per-sample up={up} down={down} same={same}")
print("top gains", sorted(gains, reverse=True)[:20])
print("down list", [g for g in gains if g[0] < 0])
print("errors after", a["meta"].get("errors"))
