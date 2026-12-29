#!/usr/bin/env python3
"""VB1 真名 census + 匯出真名 census（同 v22 export 口徑擴大）。
用法 census.py <decoder> <out.json> [--export8|--export-all]
樣本只靜態分析。"""
import collections, hashlib, importlib.util, json, os, re, sys, tempfile
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b")); sys.path.insert(0,os.path.join(ROOT,"work_v22"))
import collect as C
from collect147 import plan147
DEC=None
def load(p):
    s=importlib.util.spec_from_file_location("dec_mod",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def init(p):
    global DEC; DEC=load(p)
EXPORT8=[("rodent","work_v3/orig/rodent.exe",1),("HANGEM.EXE","work_v6/samples/vb2/hangem/HANGEM.EXE",2),
 ("BOGLE.EXE","work_v6/samples/vb3/bogle/BOGLE.EXE",3)]
def one(item):
    name,rel,ver,grp=item; exe=os.path.join(ROOT,rel); rt=os.path.join(ROOT,C.RT[ver])
    try: r=DEC.analyze(exe,rt)
    except Exception as e: return dict(name=name,rel=rel,ver=ver,group=grp,error=repr(e))
    out=dict(name=name,rel=rel,ver=ver,group=grp,totals=r["totals"])
    if ver==1:
        procs=[]; params=collections.Counter(); decl=collections.Counter(); scal=collections.Counter()
        slotocc=collections.Counter(); src=collections.Counter()
        for m in r["modules"]:
            sn={int(k,0):v for k,v in (m.get("slot_names") or {}).items()}
            for p in m["procs"]:
                if p["is_init"]: continue
                procs.append(p); src[p.get("name_source") or "(unnamed)"]+=1
                for prm in (p.get("entry") or {}).get("params",[]):
                    params["total"]+=1; params["named" if prm["slot"] in sn else "unnamed"]+=1
            for d in m.get("declares") or []:
                decl["total"]+=1; decl["named" if d.get("name") else "unnamed"]+=1
                for a in d.get("args",[]):
                    decl["args"]+=1; decl["args_named" if a.get("name") else "args_unnamed"]+=1
            for s in m.get("scalar_assignments") or []:
                scal["total"]+=1; scal["named" if s.get("name") else "unnamed"]+=1
            pb=m.get("pseudo_basic") or ""; txt=pb if isinstance(pb,str) else "\n".join(pb)
            slotocc["slot_occ"]+=len(re.findall(r'\bslot_[0-9a-f]+\b',txt))
            slotocc["proc_occ"]+=len(re.findall(r'\bproc_\d+\b',txt))
            slotocc["desc_occ"]+=len(re.findall(r'\bdesc_\d+\b',txt))
            slotocc["prop_occ"]+=len(re.findall(r'\bprop_\d+\b',txt))
            slotocc["field_occ"]+=len(re.findall(r'\bfield_\d+\b',txt))
        out["vb1_names"]=dict(procs=len(procs),procs_named=sum(bool(p.get("name")) for p in procs),
            name_sources=dict(src),params=dict(params),declares=dict(decl),scalars=dict(scal),
            pseudo_unnamed_occ=dict(slotocc),
            unnamed_procs=[dict(module=None,desc=p["desc"]) for p in procs if not p.get("name")][:20])
    if EXPORT_MODE and (EXPORT_MODE=="all" or (name,rel,ver) in EXPORT8 or grp in ("blind_new","blind_old")):
        # v22 8 支 = main31 各1 + blind_new/old 中 5 支（CodeBreaker/Nails/WordsearchMania/PIM/CalendarMaster）
        try:
            with tempfile.TemporaryDirectory() as td:
                st=DEC.export_project(exe,r,td)
            out["export"]=st
        except Exception as e: out["export_error"]=repr(e)
    return out
EXPORT_MODE=None
def main():
    global EXPORT_MODE
    dec=os.path.abspath(sys.argv[1]); outp=sys.argv[2]
    EXPORT_MODE="all" if "--export-all" in sys.argv else ("8" if "--export8" in sys.argv else None)
    plan=plan147()
    if EXPORT_MODE=="8":
        keep={"rodent","HANGEM.EXE","BOGLE.EXE","CodeBreaker","Nails","WordsearchMania","PIM","CalendarMaster"}
        # names in plan may differ; filter by rel fragments too
        frag=("rodent.exe","HANGEM","BOGLE","CODEBR","NAILS","WORD","PIM.EXE","CALMAST")
        plan=[x for x in plan if x[0] in keep or any(f.lower() in x[1].lower() for f in frag)]
    with Pool(4,initializer=init,initargs=(dec,)) as pool:
        # EXPORT_MODE not inherited on fork? linux fork yes
        samples=pool.map(one,plan)
    agg={}
    ok=[s for s in samples if "error" not in s]
    vb1=[s for s in ok if s["ver"]==1]
    def ssum(ss,path):
        t=0
        for s in ss:
            cur=s
            for k in path: cur=(cur or {}).get(k) if isinstance(cur,dict) else None
            t+=cur or 0
        return t
    agg["vb1"]=dict(samples=len(vb1),procs=ssum(vb1,["vb1_names","procs"]),
        procs_named=ssum(vb1,["vb1_names","procs_named"]),
        params_total=ssum(vb1,["vb1_names","params","total"]),params_named=ssum(vb1,["vb1_names","params","named"]),
        declares=ssum(vb1,["vb1_names","declares","total"]),declares_named=ssum(vb1,["vb1_names","declares","named"]),
        declare_args=ssum(vb1,["vb1_names","declares","args"]),declare_args_named=ssum(vb1,["vb1_names","declares","args_named"]),
        scalars=ssum(vb1,["vb1_names","scalars","total"]),scalars_named=ssum(vb1,["vb1_names","scalars","named"]),
        slot_occ=ssum(vb1,["vb1_names","pseudo_unnamed_occ","slot_occ"]),
        proc_occ=ssum(vb1,["vb1_names","pseudo_unnamed_occ","proc_occ"]),
        desc_occ=ssum(vb1,["vb1_names","pseudo_unnamed_occ","desc_occ"]),
        prop_occ=ssum(vb1,["vb1_names","pseudo_unnamed_occ","prop_occ"]),
        field_occ=ssum(vb1,["vb1_names","pseudo_unnamed_occ","field_occ"]),
        slot_ops=ssum(vb1,["totals","slot_ops"]),slot_named=ssum(vb1,["totals","slot_named"]),
        calls=ssum(vb1,["totals","calls"]),calls_named=ssum(vb1,["totals","calls_named"]),
        statements=ssum(vb1,["totals","pseudo_statements"]),restored=ssum(vb1,["totals","pseudo_restored"]),
        desyncs=ssum(vb1,["totals","desyncs"]))
    src=collections.Counter()
    for s in vb1: src.update(s["vb1_names"]["name_sources"])
    agg["vb1"]["name_sources"]=dict(src)
    ex=[s for s in ok if s.get("export")]
    for key,ss in [("export_all",ex)]+[(f"export_VB{v}",[s for s in ex if s["ver"]==v]) for v in (1,2,3)]:
        agg[key]=dict(samples=len(ss),parsed_props=ssum(ss,["export","parsed_props"]),
            exported_named=ssum(ss,["export","exported_named"]),
            exported_comment=ssum(ss,["export","exported_comment"]),
            lost=ssum(ss,["export","lost_props"]),name_known=ssum(ss,["export","name_known"]),inferred_prop_names=ssum(ss,["export","inferred_prop_names"]),
            controls=ssum(ss,["export","controls"]),controls_generated=ssum(ss,["export","controls_generated_name"]),
            forms=ssum(ss,["export","forms"]),procs=ssum(ss,["export","procs"]),
            procs_exported=ssum(ss,["export","procs_exported"]),pictures=ssum(ss,["export","pictures"]))
        a=agg[key]
        a["named_pct"]=round(100*a["exported_named"]/a["parsed_props"],2) if a["parsed_props"] else None
        a["strict_pct"]=round(100*(a["exported_named"]-a["inferred_prop_names"])/a["parsed_props"],2) if a["parsed_props"] else None
    meta=dict(decoder=dec,sha256=hashlib.sha256(open(dec,"rb").read()).hexdigest(),n=len(samples),
              errors=[s["name"] for s in samples if "error" in s],
              export_errors=[(s["name"],s.get("export_error")) for s in samples if s.get("export_error")])
    json.dump(dict(meta=meta,agg=agg,samples=samples),open(outp,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
    print(json.dumps(agg,ensure_ascii=False,indent=1)); print(meta)
if __name__=="__main__": main()
