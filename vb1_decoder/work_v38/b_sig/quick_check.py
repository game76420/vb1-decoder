#!/usr/bin/env python3
import importlib.util, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
spec=importlib.util.spec_from_file_location("dec",os.path.join(HERE,sys.argv[1] if len(sys.argv)>1 else "vb1_decoder.py"))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
S=[("Measures11","work_v22/c_blind/samples/Measures11/extracted/measures.exe",3),
("GradeBook302","work_v22/c_blind/samples/GradeBook302/extracted/GRADEBK.EXE",3),
("Spades27","work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE",3),
("GroceryManager202","work_v22/c_blind/samples/GroceryManager202/extracted/GMW.EXE",2)]
for name,rel,ver in S:
    rt=os.path.join(ROOT,"work_v6/runtime/VBRUN300.DLL" if ver==3 else "work_v6/runtime/VBRUN200.DLL")
    r=D.analyze(os.path.join(ROOT,rel),rt)
    print(name,r["totals"].get("sig_full_proven"),"/",r["totals"].get("sig_procs"),flush=True)
    for mod in r["modules"]:
        for pr in mod["procs"]:
            sg=pr.get("signature") or {}
            full=sg.get("kind_proven") and sg.get("nparam_proven") and sg.get("types_proven") and (sg.get("kind")=="Sub" or sg.get("return_type"))
            if not full:
                print(" inc",pr["name"],[(p["type"],p["byref"],p["proven"]) for p in sg.get("params",[])])
            if pr["name"] in ("seg5_Proc35","seg5_Proc42","seg5_Proc22","seg5_Proc24","seg5_Proc31","seg5_Proc16"):
                print(" ",pr["name"],[(p["type"],p["byref"],p["proven"]) for p in sg.get("params",[])])
print("DONE")
