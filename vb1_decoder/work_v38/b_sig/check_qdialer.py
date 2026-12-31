#!/usr/bin/env python3
import importlib.util, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
def load(p,n):
    s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
exe=os.path.join(ROOT,"work_v15/blind/samples/QDLR207_ZIP/extracted/QDIALER.EXE")
rt=os.path.join(ROOT,"work_v6/runtime/VBRUN300.DLL")
res={}
for tag,path in [("v37","backup_v37_decoder.py"),("v38","vb1_decoder.py")]:
    D=load(os.path.join(HERE,path),"dec_"+tag)
    r=D.analyze(exe,rt)
    res[tag]={d.get("name"):d for d in r.get("declares",[])}
    print(tag, r["totals"].get("declare_arg_positions_typed"), r["totals"].get("declare_call_sites_solved_unique"), r["totals"].get("declare_call_sites_solved_multi"), flush=True)
for name in res["v37"]:
    a,b=res["v37"][name],res["v38"].get(name,{})
    ka={k:a.get(k) for k in ("arg_types","arg_byref","signature_typed_complete","calls","nargs")}
    kb={k:b.get(k) for k in ("arg_types","arg_byref","signature_typed_complete","calls","nargs")}
    if ka!=kb: print(name,ka,"->",kb)
print("DONE")
