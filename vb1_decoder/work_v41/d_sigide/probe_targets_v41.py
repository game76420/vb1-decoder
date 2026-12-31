#!/usr/bin/env python3
"""v41-D: 剩餘未完整 9 支 (Grocery UDT 7 + Spades frmAbout 2) 深挖。
靜態分析 only。輸出 descriptor/params/access/callers/body/UDT 型別盤點。"""
import collections, importlib.util, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
s = importlib.util.spec_from_file_location("dec", os.path.join(HERE, "vb1_decoder.py"))
D = importlib.util.module_from_spec(s); s.loader.exec_module(D)
TARGETS = {
 "GroceryManager202": ("work_v22/c_blind/samples/GroceryManager202/extracted/GMW.EXE", 2,
   ["seg4_Proc2","seg4_Proc13","seg4_Proc22","seg4_Proc32","seg4_Proc40","seg4_Proc45","seg4_Proc46"]),
 "Spades27": ("work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE", 3,
   ["frmAbout_Proc6","frmAbout_Proc7","seg5_Proc19"]),
}
RT = {2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
out = {}
for name,(rel,ver,want) in TARGETS.items():
    r = D.analyze(os.path.join(ROOT,rel), os.path.join(ROOT,RT[ver]))
    print("="*20, name, "keys:", sorted(r.keys()))
    # UDT/type-ish top-level fields
    for k in r:
        if any(t in k.lower() for t in ("type","udt","record","global","const")):
            v=r[k]; print(" FIELD",k,type(v).__name__, (len(v) if hasattr(v,'__len__') else v))
    print(" totals sig:", {k:v for k,v in r["totals"].items() if "sig" in k or "declare" in k})
    print(" declares:", len(r.get("declares") or []))
    for d in r.get("declares") or []:
        print("  DECL", json.dumps(d, default=str)[:300])
    for mod in r["modules"]:
        for pr in mod["procs"]:
            if pr["name"] in want:
                sg = pr.get("signature") or {}
                print(f"\n-- {mod['name']} seg{mod.get('segment')} {pr['name']} desc={pr.get('desc')}")
                print("   sig:", json.dumps({k:v for k,v in sg.items() if k!='params'}, default=str)[:900])
                for p in sg.get("params",[]):
                    print("   param:", json.dumps(p, default=str))
                print("   descriptor:", json.dumps(pr.get("descriptor"), default=str)[:600])
                print("   event:", pr.get("event"))
                ins = pr.get("insns") or []
                print(f"   insns={len(ins)} mn:", collections.Counter(i.get('mnemonic') for i in ins).most_common(25))
                pseudo = pr.get("pseudo") or pr.get("lines") or []
                print("   pseudo keys/sample:", type(pseudo), str(pseudo)[:1200])
    out[name]=r
# 全域: 型別名候選字串 (Type 名是否在 exe)
for name,(rel,ver,want) in TARGETS.items():
    data=open(os.path.join(ROOT,rel),'rb').read()
    print(name, "exe bytes", len(data))
