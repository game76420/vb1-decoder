#!/usr/bin/env python3
"""MultiLabel ParseString 呼叫點靜態查證 (不執行)。"""
import importlib.util, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
spec = importlib.util.spec_from_file_location(
    "dec", os.path.join(HERE, "vb1_decoder.py"))
DEC = importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
exe = os.path.join(
    ROOT, "work_v16/blind_vb3/samples/MLTLBL_ZIP/extracted/MLTLBL.EXE")
r = DEC.analyze(exe, os.path.join(ROOT, "work_v6/runtime/VBRUN300.DLL"))
for d in r.get("declares", []):
    if d.get("name") == "ParseString":
        print(d)
for m in r.get("modules", []):
    for p in m.get("procs", []):
        ins = p.get("instructions", [])
        for i, x in enumerate(ins):
            if x.get("operands") and len(x["operands"]) >= 2 \
                    and x["operands"][1] == 24136:
                print("\n", m.get("name"), p.get("name"),
                      (p.get("signature") or {}).get("text"))
                for y in ins[max(0, i - 25):i + 3]:
                    print(" ", y.get("mnemonic"), y.get("operands"),
                          y.get("string", ""))
