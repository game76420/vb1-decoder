#!/usr/bin/env python3
"""v32 全語料同口徑量化:332 支(v31 quant plan)+v32 新盲 21=353 支。
用法 quant_v31.py <decoder_path> <out.json>。樣本只靜態分析不執行。
agg 含 all185..all353/blind25..32 及各版別、main31。"""
import collections, hashlib, importlib.util, json, os, sys
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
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
    print("resume",len(done),"todo",len(todo),flush=True)
    with Pool(8,initializer=init,initargs=(dec,)) as pool:
        with open(ckpt,"a",encoding="utf-8") as fh:
            for s in pool.imap_unordered(one,todo,chunksize=1):
                fh.write(json.dumps(s,ensure_ascii=False)+"\n"); fh.flush()
                done[(s["name"],s["rel"],s["group"])]=s
                if len(done)%20==0: print("done",len(done),"/",len(plan),flush=True)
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
    for grp in sorted(set(s["group"] for s in ok)): add(grp,[s for s in ok if s["group"]==grp])
    for ver in (1,2,3):
        add(f"main31_VB{ver}",[s for s in ok if s["group"]=="main31" and s["ver"]==ver])
        add(f"all353_VB{ver}",[s for s in ok if s["ver"]==ver and s["group"]!="v33blind21"])
        add(f"all332_VB{ver}",[s for s in ok if s["ver"]==ver and s["group"]!="v32blind21"])
        add(f"all311_VB{ver}",[s for s in ok if s["ver"]==ver and s["group"] not in ("v31blind21","v32blind21")])
        add(f"all290_VB{ver}",[s for s in ok if s["ver"]==ver and s["group"] not in ("v30blind21","v31blind21","v32blind21")])
        add(f"all269_VB{ver}",[s for s in ok if s["ver"]==ver and s["group"] not in ("v29blind21","v30blind21","v31blind21","v32blind21")])
        add(f"all227_VB{ver}",[s for s in ok if s["ver"]==ver and s["group"] not in ("v27blind21","v28blind21","v29blind21","v30blind21","v31blind21","v32blind21")])
        add(f"all206_VB{ver}",[s for s in ok if s["ver"]==ver and s["group"] not in ("v26blind21","v27blind21","v28blind21","v29blind21","v30blind21","v31blind21","v32blind21")])
        add(f"all185_VB{ver}",[s for s in ok if s["ver"]==ver and s["group"] not in ("v25blind21","v26blind21","v27blind21","v28blind21","v29blind21","v30blind21","v31blind21","v32blind21")])
        add(f"blind25_VB{ver}",[s for s in ok if s["group"]=="v25blind21" and s["ver"]==ver])
        add(f"blind26_VB{ver}",[s for s in ok if s["group"]=="v26blind21" and s["ver"]==ver])
        add(f"blind27_VB{ver}",[s for s in ok if s["group"]=="v27blind21" and s["ver"]==ver])
        add(f"blind28_VB{ver}",[s for s in ok if s["group"]=="v28blind21" and s["ver"]==ver])
        add(f"blind29_VB{ver}",[s for s in ok if s["group"]=="v29blind21" and s["ver"]==ver])
        add(f"blind30_VB{ver}",[s for s in ok if s["group"]=="v30blind21" and s["ver"]==ver])
        add(f"blind31_VB{ver}",[s for s in ok if s["group"]=="v31blind21" and s["ver"]==ver])
        add(f"blind32_VB{ver}",[s for s in ok if s["group"]=="v32blind21" and s["ver"]==ver])
        add(f"all248_VB{ver}",[s for s in ok if s["ver"]==ver and s["group"] not in ("v28blind21","v29blind21","v30blind21","v31blind21","v32blind21")])
    add("all166",[s for s in ok if s["group"] not in ("v24blind19","v25blind21")])
    add("all185",[s for s in ok if s["group"] not in ("v25blind21","v26blind21","v27blind21","v28blind21","v29blind21","v30blind21","v31blind21","v32blind21")])
    add("blind25",[s for s in ok if s["group"]=="v25blind21"])
    add("blind26",[s for s in ok if s["group"]=="v26blind21"])
    add("all206",[s for s in ok if s["group"] not in ("v26blind21","v27blind21","v28blind21","v29blind21","v30blind21","v31blind21","v32blind21")])
    add("all227",[s for s in ok if s["group"] not in ("v27blind21","v28blind21","v29blind21","v30blind21","v31blind21","v32blind21")])
    add("blind27",[s for s in ok if s["group"]=="v27blind21"])
    add("all248",[s for s in ok if s["group"] not in ("v28blind21","v29blind21","v30blind21","v31blind21","v32blind21")])
    add("blind28",[s for s in ok if s["group"]=="v28blind21"])
    add("blind29",[s for s in ok if s["group"]=="v29blind21"])
    add("all269",[s for s in ok if s["group"] not in ("v29blind21","v30blind21","v31blind21","v32blind21")])
    add("all290",[s for s in ok if s["group"] not in ("v30blind21","v31blind21","v32blind21")])
    add("blind30",[s for s in ok if s["group"]=="v30blind21"])
    add("all311",[s for s in ok if s["group"] not in ("v31blind21","v32blind21")])
    add("blind31",[s for s in ok if s["group"]=="v31blind21"])
    add("all332",[s for s in ok if s["group"]!="v32blind21"])
    add("blind32",[s for s in ok if s["group"]=="v32blind21"])
    add("all353",[s for s in ok if s["group"]!="v33blind21"])
    add("blind33",[s for s in ok if s["group"]=="v33blind21"])
    for ver in (1,2,3):
        add(f"all374_VB{ver}",[s for s in ok if s["ver"]==ver and s["group"] not in ("v34blind21","v35blind21")])
        add(f"all395_VB{ver}",[s for s in ok if s["ver"]==ver and s["group"]!="v35blind21"])
        add(f"blind34_VB{ver}",[s for s in ok if s["group"]=="v34blind21" and s["ver"]==ver])
        add(f"blind33_VB{ver}",[s for s in ok if s["group"]=="v33blind21" and s["ver"]==ver])
    add("all374",[s for s in ok if s["group"] not in ("v34blind21","v35blind21")])
    add("blind34",[s for s in ok if s["group"]=="v34blind21"])
    add("all395",[s for s in ok if s["group"]!="v35blind21"])
    add("blind35",[s for s in ok if s["group"]=="v35blind21"])
    add("all416",[s for s in ok if s["group"] not in ("v36blind21","v37blind21","v38blind21")])
    add("blind36",[s for s in ok if s["group"]=="v36blind21"])
    add("all437",[s for s in ok if s["group"] not in ("v37blind21","v38blind21")])
    add("blind37",[s for s in ok if s["group"]=="v37blind21"])
    add("all458",[s for s in ok if s["group"]!="v38blind21"])
    add("blind38",[s for s in ok if s["group"]=="v38blind21"])
    add("all479",ok)
    for ver in (1,2,3):
        add(f"all437_VB{ver}",[s for s in ok if s["ver"]==ver and s["group"] not in ("v37blind21","v38blind21")])
        add(f"all458_VB{ver}",[s for s in ok if s["ver"]==ver and s["group"]!="v38blind21"])
        add(f"all479_VB{ver}",[s for s in ok if s["ver"]==ver])
        add(f"blind38_VB{ver}",[s for s in ok if s["group"]=="v38blind21" and s["ver"]==ver])
        add(f"blind36_VB{ver}",[s for s in ok if s["group"]=="v36blind21" and s["ver"]==ver])
        add(f"blind37_VB{ver}",[s for s in ok if s["group"]=="v37blind21" and s["ver"]==ver])
    for ver in (1,2,3):
        add(f"all416_VB{ver}",[s for s in ok if s["ver"]==ver and s["group"] not in ("v36blind21","v37blind21","v38blind21")])
        add(f"all395_VB{ver}b",[s for s in ok if s["ver"]==ver and s["group"]!="v35blind21"])
        add(f"blind35_VB{ver}",[s for s in ok if s["group"]=="v35blind21" and s["ver"]==ver])
    meta=dict(decoder=dec,sha256=hashlib.sha256(open(dec,'rb').read()).hexdigest(),n=len(samples),
              errors=[s["name"] for s in samples if "error" in s])
    json.dump(dict(meta=meta,agg=agg,samples=samples),open(out,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
    for k,a in agg.items(): print(k,a["samples"],f'{a["restored"]}/{a["statements"]}={a["pct"]}%',"desync",a["desyncs"],
                                  "forms",a["forms"],"ctrls",a["controls"],"perr",a["parse_error"],list(a["reasons"].items())[:6])
if __name__=="__main__": main()
