#!/usr/bin/env python3
"""v22 全語料 147 支同口徑量化：126 支 + C 盲測 21 支（平行）。
用法 collect166.py <decoder_path> <out.json>。樣本只靜態分析不執行。"""
import collections, hashlib, importlib.util, json, os, sys
from multiprocessing import Pool
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),".."))
sys.path.insert(0, os.path.join(ROOT,"work_v19","b"))
sys.path.insert(0, os.path.join(ROOT,"work_v21"))
import collect as C
from collect126 import plan126
DEC=None
def load(p):
    s=importlib.util.spec_from_file_location("dec_mod",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def plan166():
    p=list(plan126())
    d=json.load(open(os.path.join(ROOT,"work_v22/c_blind/sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v22blind21") for s in d["selected"]]
    d=json.load(open(os.path.join(ROOT,"work_v23/e_vb1_blind/sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v23blind19") for s in d["selected"]]
    d=json.load(open(os.path.join(ROOT,"work_v24/e_blind/sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v24blind19") for s in d["selected"]]
    return p
def init(dec):
    global DEC; DEC=load(dec)
def one(item):
    name,rel,ver,grp=item; exe=os.path.join(ROOT,rel); rt=os.path.join(ROOT,C.RT[ver])
    try: r=DEC.analyze(exe,rt)
    except Exception as e:
        return dict(name=name,rel=rel,ver=ver,group=grp,error=repr(e))
    t=r["totals"]; reasons=collections.Counter()
    for mod in r.get("modules",[]):
        ps=(mod.get("stats") or {}).get("pseudo") or {}
        for k,v in ps.items():
            if k.startswith("reason_"): reasons[k[7:]]+=v
    return dict(name=name,rel=rel,ver=ver,group=grp,
        statements=t.get("pseudo_statements"),restored=t.get("pseudo_restored"),
        partial=t.get("pseudo_partial"),desyncs=t.get("desyncs"),procs=t.get("procs"),
        reasons=dict(reasons))
def main():
    dec=os.path.abspath(sys.argv[1]); out=sys.argv[2]
    with Pool(4,initializer=init,initargs=(dec,)) as pool:
        samples=pool.map(one,plan166())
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
        add(f"all185_VB{ver}",[s for s in ok if s["ver"]==ver])
        add(f"all166_VB{ver}",[s for s in ok if s["ver"]==ver and s["group"]!="v24blind19"])
        add(f"blind19_VB{ver}",[s for s in ok if s["group"]=="v23blind19" and s["ver"]==ver])
    add("all92",[s for s in ok if s["group"] not in ("v20blind34","v22blind21","v23blind19","v24blind19")])
    add("all126",[s for s in ok if s["group"] not in ("v22blind21","v23blind19","v24blind19")])
    add("all147",[s for s in ok if s["group"] not in ("v23blind19","v24blind19")])
    add("blind19",[s for s in ok if s["group"]=="v23blind19"])
    add("all166",[s for s in ok if s["group"]!="v24blind19"])
    add("blind24",[s for s in ok if s["group"]=="v24blind19"])
    add("all185",ok)
    meta=dict(decoder=dec,sha256=hashlib.sha256(open(dec,'rb').read()).hexdigest(),n=len(samples),
              errors=[s["name"] for s in samples if "error" in s])
    json.dump(dict(meta=meta,agg=agg,samples=samples),open(out,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
    for k,a in agg.items(): print(k,a["samples"],f'{a["restored"]}/{a["statements"]}={a["pct"]}%',"desync",a["desyncs"],list(a["reasons"].items())[:6])
if __name__=="__main__": main()
