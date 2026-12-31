#!/usr/bin/env python3
"""v38 F路 VB4 量化：11 支真樣本 analyze/scan/匯出（只靜態分析）。"""
import json,os,sys,hashlib
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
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
out=[]; agg={}
for name,rel in SAMPLES:
 p=os.path.join(ROOT,rel); b=open(p,'rb').read()
 rep=D.analyze(p); scan=D.scan_format(p)
 exp=D.export_project(p,rep,os.path.join(HERE,"exports",name))
 rec={"name":name,"path":rel,"bytes":len(b),
      "sha256":hashlib.sha256(b).hexdigest(),
      "vb_version":rep["vb_version"],"totals":rep["totals"],
      "scan_vb_version":scan.get("vb_version"),
      "scan_code_kind":scan.get("code_kind"),
      "export_forms":len(exp["form_files"]),
      "project":rep["project"]["name"],
      "public_members":rep["public_members"]}
 # 表單名與 _IID 對照（大寫）
 iid={x.upper() for x in rep["project"]["iid_forms"]}
 fnames={f["name"].upper() for f in rep["forms"]}
 rec["iid_match"]=len(iid & fnames); rec["iid_total"]=len(iid)
 rec["forms_not_in_iid"]=sorted(fnames-iid)
 out.append(rec)
 for k,v in rep["totals"].items():
  if isinstance(v,int): agg[k]=agg.get(k,0)+v
 print(name,rep["totals"],"iid",rec["iid_match"],"/",rec["iid_total"],
       "scan",scan.get("vb_version"),scan.get("code_kind"))
print("AGG",agg)
print("forms/iid",agg["forms"],agg["iid_forms"],
      "controls named",agg["controls_named"],"/",agg["controls_total"],
      "geom",agg["control_geometry"],"caption",agg["control_caption"],
      "form caption",agg["form_caption"],"/",agg["forms"],
      "form geom",agg["form_geometry"],"/",agg["forms"])
# SZDD 直掃（.EX_ 安裝壓縮檔）
for rel in ["work_v38/f_vb4/samples/QUOTE10_ZIP/extracted/QUOTEDAY.EX_",
            "work_v38/f_vb4/samples/APHVB423_ZIP/extracted/VB4CONST.BA_"]:
 scan=D.scan_format(os.path.join(ROOT,rel))
 print("SZDD scan",rel,scan.get("format"),scan.get("vb_version"),
       scan.get("code_kind"),scan.get("evidence"))
 # 解壓正確性：VB4CONST 文字檢查
 if "VB4CONST" in rel:
  data=open(os.path.join(ROOT,rel),'rb').read()
  txt,info=D.decompress_mscompress(data)
  print(" VB4CONST head",txt[:60],"Global Const count",
        txt.count(b"Global Const"))
json.dump({"samples":out,"aggregate":agg},
          open(os.path.join(HERE,"quantify_vb4.json"),"w"),
          ensure_ascii=False,indent=1)
