#!/usr/bin/env python3
import collections, json
d=json.load(open("export_validate_v37.json"))
def show(name,a):
    ok=sum(c["ok"] for c in a.values()); tot=sum(c["total"] for c in a.values())
    print(name,f"{ok}/{tot} kinds={len(a)} fails",
          {k:v for k,v in a.items() if v["ok"]<v["total"]})
    return ok,tot
o=show("old277 strict v37 (v36 exports重查)",d["old277_strict_agg"])
n=show("new21 strict v37",d["new21_strict_agg"])
print("all298 strict",f"{o[0]+n[0]}/{o[1]+n[1]}")
show("new21 roundtrip",d["new21_roundtrip_agg"])
print("all298 roundtrip (舊277沿用v36 277851/277872)",
      f"{277851+sum(c['ok'] for c in d['new21_roundtrip_agg'].values())}/"
      f"{277872+sum(c['total'] for c in d['new21_roundtrip_agg'].values())}")
for k in ("frm_tabindex_nonneg","frm_index_nonneg","frm_index_unique",
          "frm_interval_max","frm_maxlength_max","frm_line_length",
          "bas_line_length","frm_control_name_count"):
    print(k,"old",d["old277_strict_agg"].get(k),"new",d["new21_strict_agg"].get(k))
rk=d["old277_ide_risks"]+[x for r in d["new21"] for x in r.get("ide_risks") or []]
print("ide risks all298",len(rk),dict(collections.Counter(x["kind"] for x in rk)))
