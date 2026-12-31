#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v40E 修後 rows 拼接收集（全量 collect 兩次因共用 CPU 負載
逾時時的備援，報告明標）：只重收含本輪量測相關類別
(Mh3dCalendar/CSPict/GRAPH) 的樣本，其餘樣本沿用修前 rows。
依據：本輪 VB1-3 量測相關改動僅此三類別；font_default 擴充
conf=預設推定，measure 字型證實需預設證實，不影響分級；
_fp_appearance 重構為等價搬移（synthetic/回歸驗證）。
另重收 rodent 作重構等價對照（evidence 欄位應全同）。"""
import os, pickle, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.argv = ["collect_v40.py", "pkg_after", "unused.pkl"]
sys.path.insert(0, HERE)
import collect_v40 as C  # noqa: E402

AFFECTED = {"VBX:Mh3dCalendar", "VBX:CSPict", "VBX:GRAPH"}
rows = pickle.load(open(os.path.join(HERE, "rows_before.pkl"), "rb"))
plan = {p[0]: p for p in C.plan92()}
todo = []
for r in rows:
    classes = {c.get("class_name") for f in r["forms"]
               for c in f["controls"]}
    if classes & AFFECTED:
        todo.append(r["sample"])
print("affected samples", todo)
for name in todo + ["rodent"]:
    item = plan[name]
    new = C.one(item)
    idx = next(i for i, r in enumerate(rows)
               if r["sample"] == name)
    old = rows[idx]
    if name == "rodent":
        diffs = 0
        for fo, fn in zip(old["forms"], new["forms"]):
            for co, cn in zip(fo["controls"], fn["controls"]):
                for k in ("geometry_evidence", "color_evidence",
                          "font_evidence", "border_evidence",
                          "zorder_evidence", "menu_evidence",
                          "geometry", "caption"):
                    if co.get(k) != cn.get(k):
                        diffs += 1
        print("rodent refactor evidence diffs", diffs)
        continue
    rows[idx] = new
    print("recollected", name, "forms", len(new["forms"]),
          "error", new.get("error"))
pickle.dump(rows, open(os.path.join(HERE, "rows_after_splice.pkl"),
                       "wb"))
print("samples", len(rows),
      "errors", sum(1 for r in rows if r.get("error")),
      "forms", sum(len(r["forms"]) for r in rows),
      "controls", sum(len(f["controls"]) for r in rows
                      for f in r["forms"]))
