#!/usr/bin/env python3
"""strict v28 跑指定匯出目錄集：strict_on_exports.py <dir> <out.json>"""
import collections, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import strict_checker_v28 as strict
root, outj = sys.argv[1], sys.argv[2]
rows = []
for name in sorted(os.listdir(root)):
    d = os.path.join(root, name)
    if not os.path.isdir(d):
        continue
    sc = strict.check_project(d)
    rows.append({"name": name, "consistency": sc["consistency"],
                 "checks": sc["checks"], "errors": sc["errors"]})
    print(name, sc["consistency"], flush=True)
agg = collections.Counter(); okc = collections.Counter()
for r in rows:
    for k, c in r["checks"].items():
        agg[k] += c["total"]; okc[k] += c["ok"]
summary = {k: {"ok": okc[k], "total": agg[k]} for k in sorted(agg)}
data = {"root": root, "n": len(rows), "summary": summary,
        "total_ok": sum(okc.values()), "total": sum(agg.values()),
        "fails": {k: v for k, v in summary.items() if v["ok"] < v["total"]},
        "samples": rows}
json.dump(data, open(outj, "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("TOTAL", data["total_ok"], "/", data["total"], "fails", data["fails"])
