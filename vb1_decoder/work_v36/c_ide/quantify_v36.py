#!/usr/bin/env python3
"""v36-C 量化彙總: export_validate_v36.json vs v35 整合 (256 支)。"""
import collections, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "export_validate_v36.json")))
old = json.load(open(os.path.join(
    HERE, "../../work_v35/export_validate_integrated.json")))

def agg(rows, key):
    tot = collections.Counter(); ok = collections.Counter()
    for r in rows:
        for k, c in (r.get(key) or {}).items():
            tot[k] += c["total"]; ok[k] += c["ok"]
    return ok, tot

for label, rows in (("all277", d["samples"]),
                    ("old256", [r for r in d["samples"]
                                if r["group"] != "v35blind21"]),
                    ("v35blind21", [r for r in d["samples"]
                                    if r["group"] == "v35blind21"])):
    for key in ("roundtrip_checks", "strict_checks"):
        ok, tot = agg(rows, key)
        fails = {k: tot[k] - ok[k] for k in tot if ok[k] < tot[k]}
        print(label, key, f"{sum(ok.values())}/{sum(tot.values())}",
              "kinds", len(tot), "fails", fails)
    print(label, "errors", [r["name"] for r in rows if "error" in r])
print("summary", json.dumps(d["summary"], ensure_ascii=False))
# IDE risks
rk = [x for r in d["samples"]
      for x in ((r.get("export_stats_extra") or {}).get("ide_risks") or [])]
print("ide_risks", len(rk), dict(collections.Counter(x["kind"] for x in rk)))
print("ide_risk_samples", len({r["name"] for r in d["samples"]
      if (r.get("export_stats_extra") or {}).get("ide_risks")}))
# v35 對照 (舊 strict 159 種)
ok, tot = agg(old["samples"], "strict_checks")
print("v35integrated strict", f"{sum(ok.values())}/{sum(tot.values())}",
      "kinds", len(tot),
      "fails", {k: tot[k] - ok[k] for k in tot if ok[k] < tot[k]})
ok, tot = agg(old["samples"], "roundtrip_checks")
print("v35integrated rt", f"{sum(ok.values())}/{sum(tot.values())}",
      "kinds", len(tot),
      "fails", {k: tot[k] - ok[k] for k in tot if ok[k] < tot[k]})
# 新檢查觸發量
ok, tot = agg(d["samples"], "strict_checks")
for k in ("frm_borderstyle_range", "frm_linkmode_range",
          "frm_value_range", "frm_nonnegative_prop",
          "begin_name_not_reserved", "dup_name_has_index",
          "frm_tabindex_unique"):
    print(k, ok[k], "/", tot[k])
