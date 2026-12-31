#!/usr/bin/env python3
"""抽查12支舊樣本以v37解碼器重匯出, FRM/BAS/MAK/VBP/FRX逐檔
與v36 exports比對 (復原報告/export_stats除外, 風險盤點文字
可能不同)。證明本輪未改匯出內容。"""
import importlib.util, json, os, shutil, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
spec=importlib.util.spec_from_file_location("dec",os.path.join(HERE,"vb1_decoder.py"))
DEC=importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
rows=json.load(open(os.path.join(ROOT,"work_v36/c_ide/export_validate_v36.json")))["samples"]
# 每版4支, 含TabIndex失敗樣本優先
pick=[]
for v in (1,2,3):
    cand=[r for r in rows if r["vb_version"]==v]
    cand.sort(key=lambda r: 0 if (r.get("export_stats_extra") or {}).get("ide_risks") else 1)
    pick+=cand[:4]
same=diff=0
for r in pick:
    out=os.path.join(HERE,"spotcheck_v37",r["group"]+"_"+r["name"])
    if os.path.isdir(out) and os.listdir(out):
        pass  # resume
    else:
        os.makedirs(out,exist_ok=True)
    exe=os.path.join(ROOT,r["exe_path"])
    if not os.listdir(out):
        rep=DEC.analyze(exe,os.path.join(ROOT,RT[r["vb_version"]]))
        DEC.export_project(exe,rep,out)
    old=os.path.join(ROOT,"work_v36/c_ide/exports_v36",r["group"]+"_"+r["name"])
    for f in sorted(os.listdir(old)):
        if f in ("復原報告.md","export_stats.json"): continue
        a=open(os.path.join(old,f),"rb").read()
        bpath=os.path.join(out,f)
        b=open(bpath,"rb").read() if os.path.isfile(bpath) else None
        if a==b: same+=1
        else: diff+=1; print("DIFF",r["name"],f,len(a),None if b is None else len(b))
    print(r["name"],"VB",r["vb_version"],"done",flush=True)
print(f"spotcheck files same={same} diff={diff} samples={len(pick)}")
