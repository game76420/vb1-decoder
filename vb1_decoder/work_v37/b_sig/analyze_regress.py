#!/usr/bin/env python3
import importlib.util, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
rows = json.load(open(os.path.join(ROOT, "work_v36/b_sig/census_v36.json")))
rel = {r["name"]: (r["rel"], r["ver"]) for r in rows}
RT = {2: "work_v6/runtime/VBRUN200.DLL", 3: "work_v6/runtime/VBRUN300.DLL"}
for label, decpath in [("before", os.path.join(HERE, "..",
                                               "backup_v36_decoder.py")),
                       ("after", os.path.join(HERE, "vb1_decoder.py"))]:
    spec = importlib.util.spec_from_file_location("dec_" + label, decpath)
    DEC = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(DEC)
    for sample, names in [("GroceryManager202", {"seg4_Proc21"}),
                          ("GradeBook302", {"seg7_Proc0", "seg7_Proc1",
                                            "seg7_Proc21"}),
                          ("Notebook23", None)]:
        if sample not in rel:
            print(label, sample, "no rel")
            continue
        path, ver = rel[sample]
        r = DEC.analyze(os.path.join(ROOT, path),
                        os.path.join(ROOT, RT[ver]))
        for m in r.get("modules", []):
            for p in m.get("procs", []):
                sg = p.get("signature") or {}
                if names and p.get("name") in names:
                    print(label, sample, p["name"], "tile",
                          sg.get("param_desc_tile"), "scan",
                          sg.get("param_desc_scan"),
                          [(x.get("type"), x.get("byref"),
                            x.get("proven"), x.get("frame_offset"),
                            x.get("desc_tag"), x.get("slot"),
                            x.get("array_dims"))
                           for x in sg.get("params", [])])
                    print("  src", sg.get("source"))
                if names is None and sg.get(
                        "complete_event_shape_inferred"):
                    print(label, sample, p["name"],
                          sg.get("types_event_shape_inferred"))
