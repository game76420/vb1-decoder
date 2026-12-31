#!/usr/bin/env python3
"""v41-D 量化 summary: quant_before/after + export new15 + alias + tabindex。"""
import json, os
HERE=os.path.dirname(os.path.abspath(__file__))
def load(p):
    with open(os.path.join(HERE,p),encoding="utf-8") as f: return json.load(f)
qb,qa=load("quant_before.json"),load("quant_after.json")
ex=load("export_validate_v41_new15.json")
def agg(a):
    return [sum(c["ok"] for c in a.values()),sum(c["total"] for c in a.values()),
            len(a),{k:[v["ok"],v["total"]] for k,v in a.items() if v["ok"]<v["total"]}]
summary=dict(
 lane="v41-D sig/declare/ide/winlite",
 sig34=dict(before=qb["sig"],after=qa["sig"],
            incomplete_after=[{k:p.get(k) for k in
                ("sample","mod","name","kind","nparam","types",
                 "complete_event_shape_inferred","complete_template_inferred",
                 "complete_combined_inferred")}
                for p in qa["incomplete"]]),
 declare99=dict(before=qb["declare"],after=qa["declare"],
   alias_required_proven_after=sum(
       (s.get("totals") or {}).get("declare_alias_required_proven",0)
       for s in qa["samples"] if s.get("in_decl"))),
 alias_census=load("alias_census_v41.json"),
 export_new15=dict(n=ex["meta"]["n"],strict=agg(ex["strict_agg"]),
                   roundtrip=agg(ex["roundtrip_agg"]),
                   errors=[r["name"] for r in ex["rows"] if "error" in r]),
 tabindex_laserlbl=load("tabindex_laserlbl_v41.json"),
 winlite=load("winlite_probe_v41.json"))
# 合併匯出: v40 355 支 (分批明標) + v41 新增 15 支
s15=summary["export_new15"]["strict"]; r15=summary["export_new15"]["roundtrip"]
summary["export_merged_370"]=dict(
 strict=[2757881+s15[0],2757910+s15[1]],
 roundtrip=[351713+r15[0],351739+r15[1]],
 note="355 支為 v40 分批合併數, 本輪未重跑; 新增 15 支為 v40 盲測 VB1-3")
json.dump(summary,open(os.path.join(HERE,"quant_v41_summary.json"),"w",
          encoding="utf-8"),ensure_ascii=False,indent=1)
print(json.dumps({k:summary[k] for k in
      ("export_new15","export_merged_370")},ensure_ascii=False,indent=1))
print("sig before",qb["sig"]); print("sig after",qa["sig"])
print("declare before",qb["declare"]); print("declare after",qa["declare"])
print("incomplete not combined-complete:",
      [(p["sample"],p["name"]) for p in qa["incomplete"]
       if not (p.get("complete_event_shape_inferred")
               or p.get("complete_template_inferred")
               or p.get("complete_combined_inferred"))])
