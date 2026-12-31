#!/usr/bin/env python3
"""v32 全語料同口徑量化:332 支(v31 quant plan)+v32 新盲 21=353 支。
用法 quant_v31.py <decoder_path> <out.json>。樣本只靜態分析不執行。
agg 含 all185..all353/blind25..32 及各版別、main31。"""
import collections, hashlib, importlib.util, json, os, sys
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b"))
sys.path.insert(0,os.path.join(ROOT,"work_v24"))
import collect as C
from collect185 import plan166  # 實為 185 支(檔名沿革)
DEC=None
def load(p):
    s=importlib.util.spec_from_file_location("dec_mod",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def plan353():
    p=list(plan166())
    d=json.load(open(os.path.join(ROOT,"work_v25","e_blind","sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v25blind21") for s in d["selected"]]
    d=json.load(open(os.path.join(ROOT,"work_v26","e_blind","sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v26blind21") for s in d["selected"]]
    d=json.load(open(os.path.join(ROOT,"work_v27","e_blind","sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v27blind21") for s in d["selected"]]
    d=json.load(open(os.path.join(ROOT,"work_v28","e_blind","sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v28blind21") for s in d["selected"]]
    d=json.load(open(os.path.join(ROOT,"work_v29","e_blind","sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v29blind21") for s in d["selected"]]
    d=json.load(open(os.path.join(ROOT,"work_v30","e_blind","sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v30blind21") for s in d["selected"]]
    d=json.load(open(os.path.join(ROOT,"work_v31","e_blind","sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v31blind21") for s in d["selected"]]
    d=json.load(open(os.path.join(ROOT,"work_v32","e_blind","sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v32blind21") for s in d["selected"]]
    d=json.load(open(os.path.join(ROOT,"work_v33","d_blind","sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v33blind21") for s in d["selected"]]
    d=json.load(open(os.path.join(ROOT,"work_v34","d_blind","sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v34blind21") for s in d["selected"]]
    d=json.load(open(os.path.join(ROOT,"work_v35","e_blind","sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v35blind21") for s in d["selected"]]
    d=json.load(open(os.path.join(ROOT,"work_v36","e_blind","sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v36blind21") for s in d["selected"]]
    d=json.load(open(os.path.join(ROOT,"work_v37","e_blind","sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v37blind21") for s in d["selected"]]
    d=json.load(open(os.path.join(ROOT,"work_v38","e_blind","sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v38blind21") for s in d["selected"]]
    d=json.load(open(os.path.join(ROOT,"work_v39","f_blind","sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v39blind15") for s in d["selected"] if s["vb_version"]<4]
    d=json.load(open(os.path.join(ROOT,"work_v40","f_blind","sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v40blind15") for s in d["selected"] if s["vb_version"]<4]
    d=json.load(open(os.path.join(ROOT,"work_v41","f_blind","sources.json"),encoding="utf-8"))
    p+=[(s["name"],s["exe_path"],s["vb_version"],"v41blind15") for s in d["selected"] if s["vb_version"]<4]
    return p
def init(dec):
    global DEC; DEC=load(dec)
def one(item):
    name,rel,ver,grp=item; exe=os.path.join(ROOT,rel); rt=os.path.join(ROOT,C.RT[ver])
    try: r=DEC.analyze(exe,rt)
    except Exception as e:
        return dict(name=name,rel=rel,ver=ver,group=grp,error=repr(e))
    t=r.get("totals") or {}; reasons=collections.Counter()
    for mod in r.get("modules",[]):
        ps=(mod.get("stats") or {}).get("pseudo") or {}
        for k,v in ps.items():
            if k.startswith("reason_"): reasons[k[7:]]+=v
    forms=r.get("forms") or []
    if isinstance(forms,dict): forms=list(forms.values())
    ctrls=[c for f in forms if isinstance(f,dict) and isinstance(f.get("controls"),list)
           for c in f["controls"] if isinstance(c,dict)]
    return dict(name=name,rel=rel,ver=ver,group=grp,
        statements=t.get("pseudo_statements"),restored=t.get("pseudo_restored"),
        partial=t.get("pseudo_partial"),desyncs=t.get("desyncs"),procs=t.get("procs"),
        forms=len(forms),controls=t.get("controls_total") or t.get("control_records") or len(ctrls),
        parse_error=sum(1 for c in ctrls if (c.get("appearance") or {}).get("parse_error")),
        reasons=dict(reasons))
def main():
    dec=os.path.abspath(sys.argv[1]); out=sys.argv[2]
    plan=plan353(); ckpt=out+".jsonl"; done={}
    if os.path.exists(ckpt):
        for line in open(ckpt,encoding="utf-8"):
            try:
                s=json.loads(line); done[(s["name"],s["rel"],s["group"])]=s
            except Exception: pass
    todo=[it for it in plan if (it[0],it[1],it[3]) not in done]
    print("plan",len(plan),"resume",len(done),"todo",len(todo),flush=True)
    with Pool(4,initializer=init,initargs=(dec,)) as pool:
        with open(ckpt,"a",encoding="utf-8") as fh:
            for s in pool.imap_unordered(one,todo,chunksize=1):
                fh.write(json.dumps(s,ensure_ascii=False)+"\n"); fh.flush()
                done[(s["name"],s["rel"],s["group"])]=s
                if len(done)%50==0: print("done",len(done),"/",len(plan),flush=True)
    samples=[done[(it[0],it[1],it[3])] for it in plan]
    agg={}
    def add(key,ss):
        a=dict(samples=len(ss),statements=sum(s["statements"] or 0 for s in ss),
               restored=sum(s["restored"] or 0 for s in ss),desyncs=sum(s["desyncs"] or 0 for s in ss),
               procs=sum(s["procs"] or 0 for s in ss),forms=sum(s.get("forms") or 0 for s in ss),
               controls=sum(s.get("controls") or 0 for s in ss),
               parse_error=sum(s.get("parse_error") or 0 for s in ss))
        a["pct"]=round(100*a["restored"]/a["statements"],2) if a["statements"] else None
        rc=collections.Counter()
        for s in ss: rc.update(s.get("reasons") or {})
        a["reasons"]=dict(rc.most_common()); agg[key]=a
    ok=[s for s in samples if "error" not in s]
    add("all479",[s for s in ok if s["group"] not in ("v39blind15","v40blind15","v41blind15")])
    add("all494",[s for s in ok if s["group"] not in ("v40blind15","v41blind15")])
    add("all509",[s for s in ok if s["group"]!="v41blind15"])
    add("all524",ok)
    add("blind41",[s for s in ok if s["group"]=="v41blind15"])
    add("blind40",[s for s in ok if s["group"]=="v40blind15"])
    add("blind39",[s for s in ok if s["group"]=="v39blind15"])
    add("blind38",[s for s in ok if s["group"]=="v38blind21"])
    add("main31",[s for s in ok if s["group"]=="main31"])
    for ver in (1,2,3):
        add(f"all494_VB{ver}",[s for s in ok if s["ver"]==ver and s["group"] not in ("v40blind15","v41blind15")])
        add(f"all509_VB{ver}",[s for s in ok if s["ver"]==ver and s["group"]!="v41blind15"])
        add(f"all524_VB{ver}",[s for s in ok if s["ver"]==ver])
        add(f"blind41_VB{ver}",[s for s in ok if s["group"]=="v41blind15" and s["ver"]==ver])
        add(f"all479_VB{ver}",[s for s in ok if s["ver"]==ver and s["group"] not in ("v39blind15","v40blind15","v41blind15")])
        add(f"blind40_VB{ver}",[s for s in ok if s["group"]=="v40blind15" and s["ver"]==ver])
        add(f"main31_VB{ver}",[s for s in ok if s["group"]=="main31" and s["ver"]==ver])
        add(f"blind39_VB{ver}",[s for s in ok if s["group"]=="v39blind15" and s["ver"]==ver])
    json.dump(dict(agg=agg,samples=samples,errors=[s for s in samples if "error" in s]),
              open(out,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
    for k in ("all479","all494","all509","all524","blind41","blind40","blind39","main31","main31_VB2","main31_VB3","all524_VB1","all524_VB2","all524_VB3"):
        a=agg[k]; print(k,a["samples"],f'{a["restored"]}/{a["statements"]}={a["pct"]}%',"desync",a["desyncs"],"parse_error",a["parse_error"])
    print("errors",len(samples)-len(ok))
if __name__=="__main__": main()
