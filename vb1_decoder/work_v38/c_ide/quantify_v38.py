#!/usr/bin/env python3
"""v38-C 量化彙總: export_validate_v38.json -> 對照 v37 數字。"""
import collections, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "export_validate_v38.json"),
                   encoding="utf-8"))
for name, a in [("strict v38", d["strict_agg"]),
                ("roundtrip", d["roundtrip_agg"])]:
    ok = sum(c["ok"] for c in a.values())
    tot = sum(c["total"] for c in a.values())
    print(name, f"{ok}/{tot}", "kinds", len(a))
    print(" fails", {k: v for k, v in a.items() if v["ok"] < v["total"]})
new_kinds = ["frm_charset_range", "font_charset_range",
             "frm_scrollbar_change_range", "frm_scrollbar_minmax_int16",
             "frm_scrollbar_value_in_range", "frm_drawwidth_range",
             "frm_borderwidth_range", "frm_tabindex_max",
             "frm_index_max", "proj_form_module_name_unique",
             "proj_control_module_name_unique"]
for k in new_kinds:
    print(" new", k, d["strict_agg"].get(k))
rows = d["rows"]
print("rows", len(rows), "errors", [r["name"] for r in rows if "error" in r])
rk = [x for r in rows for x in r.get("ide_risks") or []]
print("ide risks", len(rk), dict(collections.Counter(x["kind"] for x in rk)))
for r in rows:
    for x in r.get("ide_risks") or []:
        if x["kind"] not in ("tabindex_dup", "contextual_name"):
            print(" ", r["group"], r["name"], x)
es = [r.get("export_stats") or {} for r in rows]
print("parsed", sum(e.get("parsed_props") or 0 for e in es),
      "named", sum(e.get("exported_named") or 0 for e in es),
      "comment", sum(e.get("exported_comment") or 0 for e in es),
      "lost", sum(e.get("lost_props") or 0 for e in es),
      "pictures", sum(e.get("pictures") or 0 for e in es))
print("v37 對照: strict 2,244,848/2,244,870 (171種), "
      "roundtrip 296,032/296,054, ide risks 38")
