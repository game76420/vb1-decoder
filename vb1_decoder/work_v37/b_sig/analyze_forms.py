#!/usr/bin/env python3
"""未綁定事件程序: 表單/控制項/事件綁定普查 (靜態不執行)。"""
import collections, importlib.util, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
spec = importlib.util.spec_from_file_location(
    "dec", os.path.join(os.path.dirname(__file__), "vb1_decoder.py"))
DEC = importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
RT = {2: "work_v6/runtime/VBRUN200.DLL", 3: "work_v6/runtime/VBRUN300.DLL"}
SAMPLES = [
    ("FootBall10", "work_v22/c_blind/samples/FootSteps10/extracted/FOOTBALL.EXE", 2),
    ("CardsMore25", "work_v22/c_blind/samples/CardsMore25/extracted/CARDS.EXE", 3),
    ("GroceryManager202", "work_v22/c_blind/samples/GroceryManager202/extracted/GMW.EXE", 2),
    ("HANGEM.EXE", "work_v6/samples/vb2/hangem/HANGEM.EXE", 2),
    ("AMAZONS.EXE", "work_v6/samples/vb3/game-of-the-amazons/AMAZONS.EXE", 3),
]
for name, rel, ver in SAMPLES:
    r = DEC.analyze(os.path.join(ROOT, rel), os.path.join(ROOT, RT[ver]))
    print("\n===", name, "forms", len(r.get("forms", [])),
          "modules", [(m.get("name"), len(m.get("procs", [])))
                      for m in r.get("modules", [])])
    for f in r.get("forms", []):
        evs = f.get("events", [])
        print(" form", f.get("name"), "controls", len(f.get("controls", [])),
              "records", len(f.get("control_records", [])),
              "events", len(evs),
              collections.Counter(e.get("class_guess") for e in evs))
        for c in f.get("control_records", []):
            print("   ctl", c.get("index"), c.get("name"),
                  c.get("class_guess"), "code", c.get("class_code"))
    for m in r.get("modules", []):
        for p in m.get("procs", []):
            sg = p.get("signature") or {}
            if not sg.get("nparam_proven"):
                print("  unbound?", m.get("name"), p.get("name"),
                      "event", p.get("event"), "n", sg.get("nparam"),
                      "insns", len(p.get("instructions", [])),
                      "desc", p.get("desc"))
