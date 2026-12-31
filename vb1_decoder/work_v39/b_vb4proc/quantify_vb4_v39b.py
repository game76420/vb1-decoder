#!/usr/bin/env python3
"""v39 B路 VB4 量化：11 支真樣本 analyze/匯出（只靜態分析）。
用法：python3 quantify_vb4_v39b.py [decoder_dir]
decoder_dir 預設本目錄（B 路副本）；樣本路徑相對專案根。"""
import json, os, sys, hashlib, collections, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else HERE)
import vb1_decoder as D

SAMPLES = [
    ("QUOTEDAY", "work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE"),
    ("WORDADAY", "work_v38/f_vb4/samples/WORD10_4_ZIP/unpacked/WORDADAY.EXE"),
    ("APHVB423", "work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),
    ("RUMMY516", "work_v38/f_vb4/samples/MRUMMY/unpacked/rummy516.EXE"),
    ("GINRUM16", "work_v38/f_vb4/samples/GINRMM/unpacked/GINRUM16.EXE"),
    ("TDEMO40", "work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
    ("T1VB416", "work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),
    ("T2VB416", "work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE"),
    ("fishoot", "work_v37/e_blind/samples/fishoot/extracted/fishoot.exe"),
    ("ctltk16", "work_v38/e_blind/samples/CTLTK16_ZIP/extracted/ctltk16.exe"),
    ("SETUP1", "work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE"),
]

out, agg = [], collections.Counter()
exports_dir = os.path.join(HERE, "exports_v39b")
if os.path.isdir(exports_dir):
    shutil.rmtree(exports_dir)
for name, rel in SAMPLES:
    path = os.path.join(ROOT, rel)
    data = open(path, "rb").read()
    rep = D.analyze(path)
    exp = D.export_project(path, rep, os.path.join(exports_dir, name))
    t = rep["totals"]
    rec = {
        "name": name, "path": rel, "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "vb_version": rep["vb_version"],
        "project": rep["project"]["name"],
        "totals": t,
        "completion_percent": rep["completion"]["percent"],
        "declares": [{"name": d["name"], "dll": d["dll"],
                      "complete": d["complete"],
                      "sig_field": d["sig_field"]}
                     for d in rep["declares"]],
        "public_members": rep["public_member_entries"],
        "form_captions": {f["name"]: f["caption"]
                          for f in rep["forms"]},
        "export": {"forms": len(exp["form_files"]),
                   "frx_files": sum(1 for f in exp["form_files"]
                                    if f.get("frx")),
                   "strict": exp.get("strict")},
    }
    out.append(rec)
    for k, v in t.items():
        if isinstance(v, int):
            agg[k] += v
    agg["export_strict_checks"] += exp["strict"]["checks"]
    agg["export_strict_passed"] += exp["strict"]["passed"]
    agg["export_frx_files"] += rec["export"]["frx_files"]
    print(name, "forms", t["forms"], "caption", t["form_caption"],
          "desc", t["descriptors_matched_proven"], "+",
          t["descriptors_matched_inferred"], "amb",
          t["descriptors_ambiguous"], "/", t["descriptors"],
          "events", t["events_bound_form"], "/", t["events_total"],
          "namedP/I", t["events_named_proven"],
          t["events_named_inferred"],
          "stubs", t["proc_stubs"], "decl",
          t["declares_complete"], "+", t["declares_tail_inferred"],
          "pic", t["pictures"], "props_ok",
          t["prop_streams_parse_ok"], "/", t["prop_streams_total"],
          "props_named", t["props_named"], "/", t["props_total"],
          "strict", exp["strict"]["passed"], "/",
          exp["strict"]["checks"], exp["strict"]["failures"][:3])
print("AGG", dict(sorted(agg.items())))
json.dump({"samples": out, "aggregate": dict(agg)},
          open(os.path.join(HERE, "quantify_vb4_v39b.json"), "w"),
          ensure_ascii=False, indent=1)
