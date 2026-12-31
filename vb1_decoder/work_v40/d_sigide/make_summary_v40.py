#!/usr/bin/env python3
"""彙總 v40-D 量化 json (quant before/after + tabindex + export57
+ winlite log 摘要手填欄位見 report)。"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))

def load(name):
    p = os.path.join(HERE, name)
    return json.load(open(p)) if os.path.exists(p) else None

qb, qa = load("quant_before.json"), load("quant_after.json")
out = {"lane": "v40-D sig/declare/ide/winlite"}
if qb and qa:
    out["sig34"] = {
        "before": qb["sig"], "after": qa["sig"],
        "incomplete_after": [
            {k: p.get(k) for k in (
                "sample", "mod", "name", "kind", "nparam", "types",
                "complete_event_shape_inferred",
                "complete_template_inferred",
                "complete_combined_inferred")}
            for p in qa["incomplete"]]}
    out["declare99"] = {"before": qb["declare"],
                        "after": qa["declare"]}
ti = load("tabindex_proof_v40.json")
if ti:
    files = [f for r in ti if "files" in r for f in r["files"]]
    out["tabindex"] = {
        "files": len(files),
        "multiset_equal": sum(1 for f in files if f["equal"]),
        "dup_proven": sum(
            1 for f in files
            if all(f["dup_in_bin"].get(k, 0) >= v
                   for k, v in f["dup"].items()))}
ex = load("export_validate_v40_new57.json")
if ex:
    def tot(a):
        return [sum(c["ok"] for c in a.values()),
                sum(c["total"] for c in a.values()), len(a),
                {k: [c["ok"], c["total"]] for k, c in a.items()
                 if c["ok"] < c["total"]}]
    out["export_new57"] = {
        "n": ex["meta"]["n"],
        "strict": tot(ex["strict_agg"]),
        "roundtrip": tot(ex["roundtrip_agg"]),
        "errors": [r["name"] for r in ex["rows"] if "error" in r]}
json.dump(out, open(os.path.join(HERE, "quant_v40_summary.json"),
                    "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1)[:4000])
