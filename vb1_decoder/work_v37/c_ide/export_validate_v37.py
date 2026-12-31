#!/usr/bin/env python3
"""v37-C 匯出驗證 (靜態):
1) 舊277: v36 exports 目錄以 strict v37 重查 (解碼器本輪僅改
   IDE 風險盤點/blocker 文字, 匯出 FRM/BAS 內容未改; 抽查
   12 支重匯出逐檔比對證明)。
2) 新 v36blind21: 全匯出+roundtrip+strict v37。
3) IDE 風險: 新21支 export_stats + 舊277 以 _exp_ide_risks
   對 v36 exports FRM 文字重盤點。
roundtrip 舊277 沿用 v36 量測 (匯出內容未改, 抽查佐證)。"""
import collections, hashlib, importlib.util, json, os, shutil, sys
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE)
import strict_checker_v37 as strict_checker
spec=importlib.util.spec_from_file_location("dec",os.path.join(HERE,"vb1_decoder.py"))
DEC=importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}

def strict_one(d):
    sc=strict_checker.check_project(d)
    return os.path.basename(d),sc

def main():
    old_dirs=sorted(os.path.join(ROOT,"work_v36/c_ide/exports_v36",x)
        for x in os.listdir(os.path.join(ROOT,"work_v36/c_ide/exports_v36"))
        if os.path.isdir(os.path.join(ROOT,"work_v36/c_ide/exports_v36",x)))
    print("old277 dirs",len(old_dirs),flush=True)
    with Pool(4) as p:
        old_strict=dict(p.map(strict_one,old_dirs))
    # IDE risks old277 from FRM texts
    risks_old=[]
    for d in old_dirs:
        texts=[]
        for f in sorted(os.listdir(d)):
            if f.lower().endswith(".frm"):
                texts.append((f,open(os.path.join(d,f),encoding="utf-8",
                                      errors="replace").read()))
        for r in DEC._exp_ide_risks(texts):
            risks_old.append(dict(sample=os.path.basename(d),**r))
    print("old277 ide risks",len(risks_old),
          dict(collections.Counter(r["kind"] for r in risks_old)),flush=True)
    # new 21 full export
    src=json.load(open(os.path.join(ROOT,"work_v36/e_blind/sources.json")))["selected"]
    rows=[]
    for s in src:
        exe=os.path.join(ROOT,s["exe_path"]); out=os.path.join(HERE,"exports_v37","v36blind21_"+s["name"])
        row=dict(name=s["name"],vb_version=s["vb_version"],exe_path=s["exe_path"])
        try:
            if os.path.isdir(out): shutil.rmtree(out)
            os.makedirs(out)
            r=DEC.analyze(exe,os.path.join(ROOT,RT[s["vb_version"]]))
            st=DEC.export_project(exe,r,out)
            row["export_stats"]={k:v for k,v in st.items() if isinstance(v,(int,float,str)) or v is None}
            row["ide_risks"]=st.get("ide_risks") or []
            rt=DEC.parse_exported_project(out)
            row["roundtrip_checks"]=rt["checks"]; row["roundtrip_errors"]=rt["errors"]
            sc=strict_checker.check_project(out)
            row["strict_checks"]=sc["checks"]; row["strict_errors"]=sc["errors"]
        except Exception as e:
            import traceback; row["error"]=repr(e); row["tb"]=traceback.format_exc()[-1200:]
        print("new",row["name"],row.get("error",""),flush=True)
        rows.append(row)
    def agg(checks_list):
        tot=collections.Counter(); ok=collections.Counter()
        for ch in checks_list:
            for k,c in (ch or {}).items(): tot[k]+=c["total"]; ok[k]+=c["ok"]
        return {k:{"ok":ok[k],"total":tot[k]} for k in sorted(tot)}
    data=dict(
      meta=dict(decoder_sha256=hashlib.sha256(open(os.path.join(HERE,"vb1_decoder.py"),"rb").read()).hexdigest()),
      old277_strict_agg=agg([v["checks"] for v in old_strict.values()]),
      old277_strict_errors={k:v["errors"] for k,v in old_strict.items() if v["errors"]},
      old277_ide_risks=risks_old,
      new21=rows,
      new21_strict_agg=agg([r.get("strict_checks") for r in rows]),
      new21_roundtrip_agg=agg([r.get("roundtrip_checks") for r in rows]))
    json.dump(data,open(os.path.join(HERE,"export_validate_v37.json"),"w",encoding="utf-8"),
              ensure_ascii=False,indent=1,default=str)
    for name,a in [("old277 strict",data["old277_strict_agg"]),
                   ("new21 strict",data["new21_strict_agg"]),
                   ("new21 roundtrip",data["new21_roundtrip_agg"])]:
        ok=sum(c["ok"] for c in a.values()); tot=sum(c["total"] for c in a.values())
        print(name,f"{ok}/{tot} kinds={len(a)}",
              "fails",{k:v for k,v in a.items() if v["ok"]<v["total"]})
    es=[r.get("export_stats") or {} for r in rows]
    print("new21 errors",[r["name"] for r in rows if "error" in r],
          "parsed",sum(e.get("parsed_props") or 0 for e in es),
          "named",sum(e.get("exported_named") or 0 for e in es),
          "comment",sum(e.get("exported_comment") or 0 for e in es),
          "lost",sum(e.get("lost_props") or 0 for e in es),
          "pictures",sum(e.get("pictures") or 0 for e in es))
    rk=[x for r in rows for x in r.get("ide_risks") or []]
    print("new21 ide risks",len(rk),dict(collections.Counter(x["kind"] for x in rk)))
if __name__=="__main__": main()
