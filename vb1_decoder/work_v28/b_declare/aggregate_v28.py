# v27 B 路量化聚合（同 v26 分母 99 支 VB2/VB3 池分母）
# 用法: python3 aggregate_v27.py quant.json [label]
import collections, json, sys
rows = json.load(open(sys.argv[1], encoding="utf-8"))
label = sys.argv[2] if len(sys.argv) > 2 else sys.argv[1]
decls = [(r, d) for r in rows for d in r.get("declares") or []]
pool = len(decls)
def n(cond): return sum(1 for r, d in decls if cond(d))
out = dict(
    samples=len(rows), pool=pool,
    core=n(lambda d: d.get("signature_complete")),
    typed=n(lambda d: d.get("signature_typed_complete")),
    typed_zeroarg=n(lambda d: d.get("signature_typed_complete_zeroarg")),
    strict=n(lambda d: d.get("signature_typed_complete_strict")),
    transfer=n(lambda d: d.get("signature_typed_complete_transfer")),
    transfer_by_source=dict(collections.Counter(
        d.get("transfer_source") for r, d in decls
        if d.get("signature_typed_complete_transfer"))),
    nargs_inferred=n(lambda d: d.get("nargs_inferred_transfer") is not None),
    transfer_zeroarg=n(lambda d: d.get("signature_typed_complete_transfer") and d.get("nargs")==0),
    alias_inferred=n(lambda d: d.get("alias_inferred_vb_name")),
    arg_names_inferred=n(lambda d: d.get("arg_names_inferred")),
    with_transfer=n(lambda d: d.get("signature_typed_complete")
                    or d.get("signature_typed_complete_transfer")),
    positions=sum(len(d.get("arg_types") or []) for r, d in decls),
    positions_typed=sum(d.get("arg_typed_positions") or 0 for r, d in decls),
    byref_any=sum(d.get("arg_byref_any_positions") or 0 for r, d in decls),
    calls=sum((r.get("totals") or {}).get("declare_call_sites_tracked", 0) for r in rows),
    unique=sum((r.get("totals") or {}).get("declare_call_sites_solved_unique", 0) for r in rows),
    multi=sum((r.get("totals") or {}).get("declare_call_sites_solved_multi", 0) for r in rows),
    none=sum((r.get("totals") or {}).get("declare_call_sites_solved_none", 0) for r in rows),
)
grades = collections.Counter((a["type"], a["grade"]) for r, d in decls
                             for a in d.get("arg_types") or [])
print(label, json.dumps(out, ensure_ascii=False))
print("type_grade", dict(grades))
for k in ("core", "typed", "strict", "transfer", "with_transfer"):
    print(k, out[k], "/", pool, f"{out[k]/pool:.1%}")
print("typed excl zeroarg", out["typed"] - out["typed_zeroarg"],
      "strict excl zeroarg", out["strict"] - out["typed_zeroarg"])
print("calls unique", out["unique"], "/", out["calls"],
      f"{out['unique']/out['calls']:.1%}", "multi", out["multi"], "none", out["none"])
json.dump({"agg": out, "type_grade": {str(k): v for k, v in grades.items()}},
          open(sys.argv[1] + ".summary.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
