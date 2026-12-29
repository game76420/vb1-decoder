# 量化聚合（同 v25 口徑）：python3 aggregate_quant.py quant.json [label]
import json, collections, sys
rows = json.load(open(sys.argv[1], encoding="utf-8"))
label = sys.argv[2] if len(sys.argv) > 2 else sys.argv[1]
out = {}
for ver in (2, 3):
    ss = [r for r in rows if r["ver"] == ver and "error" not in r]
    decls = [d for r in ss for d in r.get("declares") or []]
    t = ss[0]["totals"] if ss else {}
    agg = dict(samples=len(ss), pool=len(decls),
               ext=sum(len(r.get("ext_descriptors") or []) for r in ss),
               core=sum(1 for d in decls if d.get("signature_complete")),
               typed=sum(1 for d in decls if d.get("signature_typed_complete")),
               strict=sum(1 for d in decls if d.get("signature_typed_complete_strict")),
               partial=sum(1 for d in decls if 0 < (d.get("arg_typed_positions") or 0) and not d.get("signature_typed_complete")),
               positions=sum(len(d.get("arg_types") or []) for d in decls),
               positions_typed=sum(d.get("arg_typed_positions") or 0 for d in decls),
               byref_any=sum(d.get("arg_byref_any_positions") or 0 for d in decls),
               calls=sum((r.get("totals") or {}).get("declare_call_sites_tracked", 0) for r in ss),
               unique=sum((r.get("totals") or {}).get("declare_call_sites_solved_unique", 0) for r in ss),
               multi=sum((r.get("totals") or {}).get("declare_call_sites_solved_multi", 0) for r in ss),
               none=sum((r.get("totals") or {}).get("declare_call_sites_solved_none", 0) for r in ss))
    out[ver] = agg
tot = {k: out[2][k] + out[3][k] for k in out[2]}
out["total"] = tot
grades = collections.Counter()
for r in rows:
    for d in r.get("declares") or []:
        for a in d.get("arg_types") or []:
            grades[(a["type"], a["grade"])] += 1
print(label, json.dumps(out, ensure_ascii=False))
print("type_grade", dict(grades))
for k in ("core", "typed", "strict"):
    print(k, tot[k], "/", tot["pool"], f"{tot[k]/tot['pool']:.1%}")
print("calls unique", tot["unique"], "/", tot["calls"], f"{tot['unique']/tot['calls']:.1%}", "multi", tot["multi"], "none", tot["none"])
json.dump({"agg": out, "type_grade": {str(k): v for k, v in grades.items()}},
          open(sys.argv[1] + ".summary.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
