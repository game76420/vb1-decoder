#!/usr/bin/env python3
"""v24-E 檢查器負向測試: 損壞專案必須被抓 (合成, 不執行樣本)。"""
import importlib.util, os, shutil, sys
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE)
import strict_checker
s=importlib.util.spec_from_file_location("d",os.path.join(HERE,"vb1_decoder.py"))
D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
SRC=os.path.join(HERE,"exports_before/v23c8_Hangem")
SRC_BAS=os.path.join(HERE,"exports_before/v23c8_rodent")
fails=[]
def expect(name,cond):
    print(("PASS" if cond else "FAIL"),name)
    if not cond: fails.append(name)
def clone(tag):
    d=f"/tmp/chk_{tag}"
    if os.path.isdir(d): shutil.rmtree(d)
    shutil.copytree(SRC,d); return d
# 真檔 SCROLL-1
r=D.parse_exported_project("/tmp/scroll1"); expect("scroll1 decoder rt 1.0",r["consistency"]==1.0)
r=strict_checker.check_project("/tmp/scroll1"); expect("scroll1 strict 1.0",r["consistency"]==1.0)
d=clone("ok"); expect("clean clone rt 1.0",D.parse_exported_project(d)["consistency"]==1.0)
# 孤兒 FRM
d=clone("orphan"); open(os.path.join(d,"Orphan.FRM"),"w").write("VERSION 2.00\r\n")
r=D.parse_exported_project(d); expect("orphan caught",r["checks"]["no_orphan_frm_bas"]["ok"]<r["checks"]["no_orphan_frm_bas"]["total"])
# FRX 尾端垃圾 (覆蓋不精確)
d=clone("frxtail")
frx=[f for f in os.listdir(d) if f.lower().endswith(".frx")][0]
open(os.path.join(d,frx),"ab").write(b"XXXX")
r=D.parse_exported_project(d); expect("frx tail caught",r["checks"]["frx_exact_coverage"]["ok"]<r["checks"]["frx_exact_coverage"]["total"])
r=strict_checker.check_project(d); expect("frx tail strict caught",r["consistency"]<1.0)
# VERSION 錯誤
d=clone("ver")
frm=[f for f in os.listdir(d) if f.lower().endswith(".frm")][0]
p=os.path.join(d,frm); t=open(p,"rb").read().replace(b"VERSION 2.00",b"VERSION 9.99",1); open(p,"wb").write(t)
r=D.parse_exported_project(d); expect("version caught",r["checks"]["frm_version_target"]["ok"]<r["checks"]["frm_version_target"]["total"])
# BAS 不平衡
d="/tmp/chk_bas"
if os.path.isdir(d): shutil.rmtree(d)
shutil.copytree(SRC_BAS,d)
bas=[f for f in os.listdir(d) if f.lower().endswith(".bas")]
if bas:
    open(os.path.join(d,bas[0]),"ab").write(b"\r\nSub Extra()\r\n")
    r=D.parse_exported_project(d); expect("bas balance caught",r["checks"]["bas_proc_balance"]["ok"]<r["checks"]["bas_proc_balance"]["total"])
print("FAILURES",fails)
sys.exit(1 if fails else 0)
