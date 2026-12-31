#!/usr/bin/env python3
"""v40-D: Spades27/GroceryManager202 未完整程序 signature 全欄 (靜態)。"""
import importlib.util, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
dec_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    HERE, "vb1_decoder.py")
s = importlib.util.spec_from_file_location("dec", dec_path)
D = importlib.util.module_from_spec(s); s.loader.exec_module(D)
SAMPLES = {
    "GroceryManager202": (
        "work_v22/c_blind/samples/GroceryManager202/extracted/GMW.EXE",
        "work_v6/runtime/VBRUN200.DLL"),
    "Spades27": (
        "work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE",
        "work_v6/runtime/VBRUN300.DLL"),
    "CardsMore25": (
        "work_v22/c_blind/samples/CardsMore25/extracted/CARDS.EXE",
        "work_v6/runtime/VBRUN300.DLL"),
    "FootBall10": (
        "work_v22/c_blind/samples/FootSteps10/extracted/FOOTBALL.EXE",
        "work_v6/runtime/VBRUN200.DLL"),
}
want = sys.argv[2:] or list(SAMPLES)
for name in want:
    rel, rt = SAMPLES[name]
    r = D.analyze(os.path.join(ROOT, rel), os.path.join(ROOT, rt))
    print("====", name, "totals sig:",
          {k: v for k, v in (r.get("totals") or {}).items()
           if k.startswith("sig_")})
    for m in r.get("modules", []):
        for p in m.get("procs", []):
            sg = p.get("signature") or {}
            full = bool(sg.get("kind_proven")
                        and sg.get("nparam_proven")
                        and sg.get("types_proven")
                        and (sg.get("kind") == "Sub"
                             or sg.get("return_type")))
            if full:
                continue
            print(name, m.get("name"), p.get("name"),
                  json.dumps(sg, ensure_ascii=False, default=str))
