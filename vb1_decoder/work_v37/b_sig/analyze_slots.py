#!/usr/bin/env python3
"""單樣本未完整程序 signature params (desc_tag/slot/source) 查證。"""
import importlib.util, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
spec = importlib.util.spec_from_file_location(
    "dec", os.path.join(HERE, "vb1_decoder.py"))
DEC = importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
rows = json.load(open(os.path.join(ROOT, "work_v36/b_sig/census_v36.json")))
rel = {r["name"]: (r["rel"], r["ver"]) for r in rows}
RT = {2: "work_v6/runtime/VBRUN200.DLL", 3: "work_v6/runtime/VBRUN300.DLL"}
q = json.load(open(os.path.join(HERE, "quant_before.json")))
inc = {}
for i in q["incomplete"]:
    inc.setdefault(i["sample"], set()).add(i["name"])
for sample in ("Spades27", "PrintSwitch13", "GroceryManager202",
               "ViaPrint", "CardsMore25", "Measures11"):
    path, ver = rel[sample]
    r = DEC.analyze(os.path.join(ROOT, path),
                    os.path.join(ROOT, RT[ver]))
    print("\n===", sample)
    for m in r.get("modules", []):
        for p in m.get("procs", []):
            if p.get("name") in inc.get(sample, set()):
                sg = p.get("signature") or {}
                print(p["name"], "tile", sg.get("param_desc_tile"),
                      "scan", sg.get("param_desc_scan"),
                      "params", [(x.get("type"), x.get("byref"),
                                  x.get("proven"),
                                  x.get("frame_offset"),
                                  x.get("desc_tag"), x.get("slot"),
                                  x.get("array_dims"))
                                 for x in sg.get("params", [])])
                print("   src", sg.get("source"))
