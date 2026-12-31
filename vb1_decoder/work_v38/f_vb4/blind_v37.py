#!/usr/bin/env python3
"""v38 F路盲測：v37 本體（主程式副本 backup）對 VB4 樣本。只靜態分析。"""
import json,os,sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(HERE,"..","c_ide"))
# v37 本體 = c_ide/backup_v37_decoder.py（與主程式 v37 相同）
import importlib.util
spec=importlib.util.spec_from_file_location("v37",os.path.join(HERE,"..","c_ide","backup_v37_decoder.py"))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
SAMPLES=[
 ("QUOTEDAY","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE"),
 ("WORDADAY","work_v38/f_vb4/samples/WORD10_4_ZIP/unpacked/WORDADAY.EXE"),
 ("APHVB423","work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),
 ("RUMMY516","work_v38/f_vb4/samples/MRUMMY/unpacked/rummy516.EXE"),
 ("GINRUM16","work_v38/f_vb4/samples/GINRMM/unpacked/GINRUM16.EXE"),
 ("TDEMO40","work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
 ("T1VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),
 ("T2VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE"),
 ("fishoot","work_v37/e_blind/samples/fishoot/extracted/fishoot.exe"),
 ("ctltk16","work_v38/e_blind/samples/CTLTK16_ZIP/extracted/ctltk16.exe"),
 ("SETUP1","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE"),
]
out=[]
for name,rel in SAMPLES:
 p=os.path.join(ROOT,rel); rec={"name":name,"path":rel}
 try:
  rec["detect"]=D.detect_vb_version_file(p)
  rep=D.analyze(p)
  rec["vb_version"]=rep.get("vb_version"); rec["supported"]=rep.get("supported")
  rec["completion"]=rep["completion"]["percent"]; rec["forms"]=len(rep.get("forms") or [])
  rec["modules"]=len(rep.get("modules") or [])
 except Exception as e: rec["error"]=f"{type(e).__name__}: {e}"
 try:
  scan=D.scan_format(p); rec["scan_vb_version"]=scan.get("vb_version")
  rec["scan_referral_kind"]=scan.get("referral_kind"); rec["scan_format"]=scan.get("format")
 except Exception as e: rec["scan_error"]=str(e)
 print(rec)
 out.append(rec)
json.dump(out,open(os.path.join(HERE,"blind_v37.json"),"w"),ensure_ascii=False,indent=1)
