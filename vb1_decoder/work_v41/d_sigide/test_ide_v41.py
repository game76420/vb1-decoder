#!/usr/bin/env python3
"""v41-D 測試: currency 存取形 Long 合併推定 / Alias 存在證實 /
FontSize 守衛 / Grocery 維持未解 / WinLite 僅偵測。靜態分析。"""
import importlib.util, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
s=importlib.util.spec_from_file_location("dec",os.path.join(HERE,"vb1_decoder.py"))
D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
fails=[]
def chk(name,cond):
    print(("PASS " if cond else "FAIL ")+name)
    if not cond: fails.append(name)
chk("slot_classify currency->Long",
    D._vb32_slot_classify({"LOAD_DESC_CURRENCY_B"},set())=="Long")
chk("slot_classify currency+other->None or not Long-only",
    D._vb32_slot_classify({"LOAD_DESC_CURRENCY_B","LOAD_LOCAL_LONG"},set())!="Long")
r=D.analyze(os.path.join(ROOT,"work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE"),
            os.path.join(ROOT,"work_v6/runtime/VBRUN300.DLL"))
procs={pr["name"]:pr for m in r["modules"] for pr in m["procs"]}
for nm in ("frmAbout_Proc6","frmAbout_Proc7"):
    sg=procs[nm]["signature"]
    chk(nm+" combined Long inferred",
        sg.get("types_combined_inferred")==["Long"]
        and sg.get("complete_combined_inferred") and not sg["types_proven"])
chk("Spades combined total 3", r["totals"]["sig_full_combined_inferred"]==3)
chk("Spades proven unchanged 269", r["totals"]["sig_full_proven"]==269)
g=D.analyze(os.path.join(ROOT,"work_v22/c_blind/samples/GroceryManager202/extracted/GMW.EXE"),
            os.path.join(ROOT,"work_v6/runtime/VBRUN200.DLL"))
chk("Grocery proven unchanged 441", g["totals"]["sig_full_proven"]==441)
chk("Grocery combined unchanged 1", g["totals"]["sig_full_combined_inferred"]==1)
# Alias required 由 alias_census_v41 + quant totals 驗證 (10/1494)
# FontSize guard: WINGEN export AddEdit 無垃圾 FontSize 設計行
wingen=os.path.join(HERE,"exports_v41_new15","v40blind15_WINGEN","AddEdit.FRM")
if os.path.exists(wingen):
    txt=open(wingen,"rb").read().decode("latin1")
    bad=[ln for ln in txt.splitlines()
         if ln.strip().startswith("FontSize") and ("e+" in ln or ln.rstrip().endswith("=   0"))]
    chk("WINGEN no garbage FontSize design line", not bad)
    chk("WINGEN invalid-fontsize comment preserved",
        "invalid-fontsize" in txt)
else:
    chk("WINGEN export exists", False)
# WinLite 僅偵測
data=open(os.path.join(ROOT,"work_v31/c_ide_ne/samples/WINLITE.EXE"),"rb").read()
lay=D.winlite_layout(data)
chk("WinLite layout detection only", lay and lay.get("name")=="WinLite")
print("FAILURES",fails)
sys.exit(1 if fails else 0)
