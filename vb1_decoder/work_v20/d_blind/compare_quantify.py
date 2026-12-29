#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""修前修後量化對照（精簡輸出，供 report.md 引用）。"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
b = json.load(open(os.path.join(HERE, "quantify.json")))
a = json.load(open(os.path.join(HERE, "quantify_after.json")))
dims = b["meta"]["headline_dimensions"]
out = {"groups": {}, "changed_samples": []}
for g in ["VB1", "VB2", "VB3", "all", "game", "app", "tool"]:
    bg, ag = b["groups"][g], a["groups"][g]
    out["groups"][g] = {
        "code_before": bg["code_totals"], "code_after": ag["code_totals"],
        "equal_proven_before": bg["composite"]["equal_weight_proven_pct"],
        "equal_proven_after": ag["composite"]["equal_weight_proven_pct"],
        "equal_coverage_before": bg["composite"]["equal_weight_coverage_pct"],
        "equal_coverage_after": ag["composite"]["equal_weight_coverage_pct"],
        "dims": {d: {"denom": bg["metrics"][d]["denominator"],
                     "before": [bg["metrics"][d][k] for k in
                                ("proven", "inferred", "unresolved",
                                 "proven_pct")],
                     "after": [ag["metrics"][d][k] for k in
                               ("proven", "inferred", "unresolved",
                                "proven_pct")]}
                 for d in dims}}
for x, y in zip(b["per_sample"], a["per_sample"]):
    row = {"name": x.get("name")}
    for k in ("procs", "desyncs", "pseudo_statements",
              "pseudo_restored", "restored_pct", "completion_pct",
              "tokens"):
        if k in x and x.get(k) != y.get(k):
            row[k] = [x.get(k), y.get(k)]
    if len(row) > 1:
        out["changed_samples"].append(row)
json.dump(out, open(os.path.join(HERE, "compare_quantify.json"), "w"),
          ensure_ascii=False, indent=1)
for g, v in out["groups"].items():
    cb, ca = v["code_before"], v["code_after"]
    print(g, "desync", cb["desyncs"], "->", ca["desyncs"],
          "restored", "%d/%d=%.2f" % (cb["pseudo_restored"],
          cb["pseudo_statements"], cb["restored_pct"]), "->",
          "%d/%d=%.2f" % (ca["pseudo_restored"],
          ca["pseudo_statements"], ca["restored_pct"]),
          "equal", v["equal_proven_before"], "->",
          v["equal_proven_after"], "/", v["equal_coverage_before"],
          "->", v["equal_coverage_after"])
    for d, dv in v["dims"].items():
        if dv["before"] != dv["after"]:
            print("  ", d, dv["denom"], dv["before"], "->", dv["after"])
print("changed samples:")
for r in out["changed_samples"]:
    print(" ", r)
