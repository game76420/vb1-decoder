#!/usr/bin/env python3
"""v21 全語料 126 支同口徑量化：92 支（collect.plan）+ D 盲測 34 支。
用法 collect126.py <decoder_path> <out.json>。樣本只靜態分析不執行。"""
import collections, hashlib, importlib.util, json, os, sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),".."))
sys.path.insert(0, os.path.join(ROOT,"work_v19","b"))
import collect as C
def load(p):
    s=importlib.util.spec_from_file_location("dec_mod",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def plan126():
    p=list(C.plan())
    d=json.load(open(os.path.join(ROOT,"work_v20/d_blind/sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v20blind34") for s in d["selected"]]
    return p
def main():
    dec=os.path.abspath(sys.argv[1]); out=sys.argv[2]; D=load(dec); samples=[]
    for name,rel,ver,grp in plan126():
        exe=os.path.join(ROOT,rel); rt=os.path.join(ROOT,C.RT[ver])
        try: r=D.analyze(exe,rt)
        except Exception as e:
            samples.append(dict(name=name,rel=rel,ver=ver,group=grp,error=repr(e))); print("ERR",name,e,flush=True); continue
        t=r["totals"]; reasons=collections.Counter()
        for mod in r.get("modules",[]):
            ps=(mod.get("stats") or {}).get("pseudo") or {}
            for k,v in ps.items():
                if k.startswith("reason_"): reasons[k[7:]]+=v
        samples.append(dict(name=name,rel=rel,ver=ver,group=grp,
            statements=t.get("pseudo_statements"),restored=t.get("pseudo_restored"),
            partial=t.get("pseudo_partial"),desyncs=t.get("desyncs"),procs=t.get("procs"),
            reasons=dict(reasons)))
        print(grp,ver,name,samples[-1]["restored"],"/",samples[-1]["statements"],"desync",samples[-1]["desyncs"],flush=True)
    agg={}
    def add(key,ss):
        a=dict(samples=len(ss),statements=sum(s["statements"] or 0 for s in ss),
               restored=sum(s["restored"] or 0 for s in ss),desyncs=sum(s["desyncs"] or 0 for s in ss),
               procs=sum(s["procs"] or 0 for s in ss))
        a["pct"]=round(100*a["restored"]/a["statements"],2) if a["statements"] else None
        rc=collections.Counter()
        for s in ss: rc.update(s.get("reasons") or {})
        a["reasons"]=dict(rc.most_common()); agg[key]=a
    ok=[s for s in samples if "error" not in s]
    for grp in sorted(set(s["group"] for s in ok)): add(grp,[s for s in ok if s["group"]==grp])
    for ver in (1,2,3):
        add(f"main31_VB{ver}",[s for s in ok if s["group"]=="main31" and s["ver"]==ver])
        add(f"all126_VB{ver}",[s for s in ok if s["ver"]==ver])
        add(f"blind34_VB{ver}",[s for s in ok if s["group"]=="v20blind34" and s["ver"]==ver])
    add("main31_VB23",[s for s in ok if s["group"]=="main31" and s["ver"] in (2,3)])
    add("blind8",[s for s in ok if s["group"] in ("blind_old","blind_new")])
    add("all92",[s for s in ok if s["group"]!="v20blind34"])
    add("blind34",[s for s in ok if s["group"]=="v20blind34"])
    add("all126",ok)
    meta=dict(decoder=dec,sha256=hashlib.sha256(open(dec,'rb').read()).hexdigest(),n=len(samples))
    json.dump(dict(meta=meta,agg=agg,samples=samples),open(out,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
    for k,a in agg.items(): print(k,a["samples"],f'{a["restored"]}/{a["statements"]}={a["pct"]}%',"desync",a["desyncs"],list(a["reasons"].items())[:6])
if __name__=="__main__": main()
