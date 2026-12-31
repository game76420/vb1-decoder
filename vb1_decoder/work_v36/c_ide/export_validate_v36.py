#!/usr/bin/env python3
"""匯出往返擴大驗證 export_validate_v29.py <decoder> <outdir> <out.json>
樣本: v24新盲19 + v23盲19 + v23-C 8支 + v26新盲21 = 67
（v28-C 擴大往返：更多樣本 + strict v27 更多欄位）。只靜態分析。"""
import collections, hashlib, importlib.util, json, os, shutil, sys
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
EBLIND=os.path.join(ROOT,"work_v24/e_blind")
sys.path.insert(0,HERE)
import strict_checker_v36 as strict_checker
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
DEC=None; OUT=None
def plan():
    p=[]
    for s in json.load(open(os.path.join(EBLIND,"sources.json")))["selected"]:
        p.append((s["name"],s["exe_path"],s["vb_version"],"v24blind19"))
    for s in json.load(open(os.path.join(ROOT,"work_v23/e_vb1_blind/sources.json")))["selected"]:
        p.append((s["name"],s["exe_path"],s["vb_version"],"v23blind19"))
    for s in json.load(open(os.path.join(ROOT,"work_v25/e_blind/sources.json")))["selected"]:
        p.append((s["name"],s["exe_path"],s["vb_version"],"v25blind21"))
    for s in json.load(open(os.path.join(ROOT,"work_v26/e_blind/sources.json")))["selected"]:
        p.append((s["name"],s["exe_path"],s["vb_version"],"v26blind21"))
    for s in json.load(open(os.path.join(ROOT,"work_v27/e_blind/sources.json")))["selected"]:
        p.append((s["name"],s["exe_path"],s["vb_version"],"v27blind21"))
    for s in json.load(open(os.path.join(ROOT,"work_v28/e_blind/sources.json")))["selected"]:
        p.append((s["name"],s["exe_path"],s["vb_version"],"v28blind21"))
    for s in json.load(open(os.path.join(ROOT,"work_v29/e_blind/sources.json")))["selected"]:
        p.append((s["name"],s["exe_path"],s["vb_version"],"v29blind21"))
    for s in json.load(open(os.path.join(ROOT,"work_v30/e_blind/sources.json")))["selected"]:
        p.append((s["name"],s["exe_path"],s["vb_version"],"v30blind21"))
    for s in json.load(open(os.path.join(ROOT,"work_v31/e_blind/sources.json")))["selected"]:
        p.append((s["name"],s["exe_path"],s["vb_version"],"v31blind21"))
    for s in json.load(open(os.path.join(ROOT,"work_v32/e_blind/sources.json")))["selected"]:
        p.append((s["name"],s["exe_path"],s["vb_version"],"v32blind21"))
    for s in json.load(open(os.path.join(ROOT,"work_v33/d_blind/sources.json")))["selected"]:
        p.append((s["name"],s["exe_path"],s["vb_version"],"v33blind21"))
    for s in json.load(open(os.path.join(ROOT,"work_v34/d_blind/sources.json")))["selected"]:
        p.append((s["name"],s["exe_path"],s["vb_version"],"v34blind21"))
    for s in json.load(open(os.path.join(ROOT,"work_v35/e_blind/sources.json")))["selected"]:
        p.append((s["name"],s["exe_path"],s["vb_version"],"v35blind21"))
    # v23-C 8支: 自 exports_v23 目錄名反查 collect166 plan
    sys.path.insert(0,os.path.join(ROOT,"work_v19/b")); sys.path.insert(0,os.path.join(ROOT,"work_v21"))
    from collect126 import plan126
    want={"rodent":"rodent","HANGEM.EXE":"Hangem","BOGLE.EXE":"Bogle","CodeBreaker":"CodeBreaker","Nails":"Nails","WordsearchMania":"WordsearchMania","PIM":"PIM","CalendarMaster":"CalendarMaster"}
    # plan126 names may differ; print candidates in main if missing
    found={}
    for item in plan126():
        if item[0] in want: found[want[item[0]]]=item
    for n in sorted(want.values()):
        if n in found:
            it=found[n]; p.append((n,it[1],it[2],"v23c8"))
        else:
            print("WARN c8 not in plan126:",n)
    return p
def init(dec,out):
    global DEC,OUT
    s=importlib.util.spec_from_file_location("dec_mod",dec); DEC=importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
    OUT=out
def one(item):
    name,rel,ver,grp=item; exe=os.path.join(ROOT,rel)
    out=os.path.join(OUT,f"{grp}_{name}")
    row=dict(name=name,group=grp,vb_version=ver,exe_path=rel)
    try:
        if os.path.isdir(out): shutil.rmtree(out)
        os.makedirs(out)
        r=DEC.analyze(exe,os.path.join(ROOT,RT[ver]))
        st=DEC.export_project(exe,r,out)
        row["export_stats"]={k:v for k,v in st.items() if isinstance(v,(int,float,str)) or v is None}
        row["export_stats_extra"]={k:v for k,v in st.items() if not isinstance(v,(int,float,str)) and v is not None}
        rt=DEC.parse_exported_project(out)
        row["roundtrip_consistency"]=rt["consistency"]; row["roundtrip_checks"]=rt["checks"]
        row["roundtrip_errors"]=rt["errors"]
        sc=strict_checker.check_project(out)
        row["strict_consistency"]=sc["consistency"]; row["strict_checks"]=sc["checks"]
        row["strict_errors"]=sc["errors"]
    except Exception as e:
        import traceback; row["error"]=repr(e); row["tb"]=traceback.format_exc()[-1500:]
    print(name,grp,ver,"rt",row.get("roundtrip_consistency"),"strict",row.get("strict_consistency"),
          row.get("error",""),flush=True)
    return row
def agg(rows,key):
    tot=collections.Counter(); okc=collections.Counter()
    for r in rows:
        for k,c in (r.get(key) or {}).items(): tot[k]+=c["total"]; okc[k]+=c["ok"]
    return {k:{"ok":okc[k],"total":tot[k]} for k in sorted(tot)}
def main():
    dec=os.path.abspath(sys.argv[1]); out=os.path.abspath(sys.argv[2]); outj=sys.argv[3]
    os.makedirs(out,exist_ok=True); p=plan(); print("plan",len(p))
    with Pool(4,initializer=init,initargs=(dec,out)) as pool:
        rows=pool.map(one,p)
    def summ(ss):
        es=[r.get("export_stats") or {} for r in ss]
        return dict(samples=len(ss),errors=[r["name"] for r in ss if "error" in r],
            parsed_props=sum(e.get("parsed_props") or 0 for e in es),
            exported_named=sum(e.get("exported_named") or 0 for e in es),
            exported_comment=sum(e.get("exported_comment") or 0 for e in es),
            lost_props=sum(e.get("lost_props") or 0 for e in es),
            name_known=sum(e.get("name_known") or 0 for e in es),
            pictures=sum(e.get("pictures") or 0 for e in es),
            frx_records=sum(e.get("frx_records") or 0 for e in es))
    summary={"all":summ(rows),
             "old256":summ([r for r in rows if r["group"]!="v35blind21"]),
             "v35blind21_subset":summ([r for r in rows if r["group"]=="v35blind21"])}
    for grp in sorted(set(r["group"] for r in rows)): summary[grp]=summ([r for r in rows if r["group"]==grp])
    for ver in (1,2,3): summary[f"VB{ver}"]=summ([r for r in rows if r["vb_version"]==ver])
    for s in summary.values():
        s["named_ratio"]=round(s["exported_named"]/s["parsed_props"],4) if s["parsed_props"] else None
        s["name_known_ratio"]=round(s["name_known"]/s["parsed_props"],4) if s["parsed_props"] else None
    data=dict(meta=dict(decoder=dec,sha256=hashlib.sha256(open(dec,'rb').read()).hexdigest(),n=len(rows)),
              summary=summary,roundtrip_checks_agg=agg(rows,"roundtrip_checks"),
              strict_checks_agg=agg(rows,"strict_checks"),samples=rows)
    json.dump(data,open(outj,"w",encoding="utf-8"),ensure_ascii=False,indent=1,default=str)
    _rk=[x for r in rows for x in ((r.get("export_stats_extra") or {}).get("ide_risks") or [])]
    import collections as _c
    print("IDE risks total",len(_rk),dict(_c.Counter(x["kind"] for x in _rk)),
          "forms",len({(r["name"],x["file"]) for r in rows for x in ((r.get("export_stats_extra") or {}).get("ide_risks") or [])}))
    print(json.dumps(summary,ensure_ascii=False))
    print("RT agg fails:",{k:v for k,v in data["roundtrip_checks_agg"].items() if v["ok"]<v["total"]})
    print("STRICT agg fails:",{k:v for k,v in data["strict_checks_agg"].items() if v["ok"]<v["total"]})
if __name__=="__main__": main()
