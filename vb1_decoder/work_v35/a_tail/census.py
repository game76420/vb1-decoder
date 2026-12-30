#!/usr/bin/env python3
"""v35A 普查:395 支中有非 comment_only reason 者。只靜態分析。"""
import collections, importlib.util, json, os, sys
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b"))
import collect as C
DEC=None
def load():
    s=importlib.util.spec_from_file_location("cdec",os.path.join(HERE,"census_decoder.py"))
    m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def init():
    global DEC; DEC=load()
def one(s):
    DEC._CENSUS.clear(); DEC._CENSUS_VB1.clear()
    try:
        r=DEC.analyze(os.path.join(ROOT,s["rel"]),os.path.join(ROOT,C.RT[s["ver"]]))
        err=None
    except Exception as e:
        r=None; err=repr(e)
    t=r["totals"] if r else {}
    return dict(name=s["name"],ver=s["ver"],err=err,
        statements=t.get("pseudo_statements"),restored=t.get("pseudo_restored"),
        vb23=[dict(c,sample=s["name"]) for c in DEC._CENSUS],
        vb1=[dict(c,sample=s["name"]) for c in DEC._CENSUS_VB1])
def main():
    d=json.load(open(os.path.join(ROOT,"work_v34","quant_v34.json"),encoding="utf-8"))
    if len(sys.argv)>1 and sys.argv[1]:
        want=set(sys.argv[1].split(",")); sel=[s for s in d["samples"] if s["name"] in want]
    else:
        sel=[s for s in d["samples"] if {k:v for k,v in (s.get("reasons") or {}).items() if k!="comment_only"}]
    print("samples",len(sel),flush=True)
    outdir=os.path.join(HERE,"census_chunks"); os.makedirs(outdir,exist_ok=True)
    todo=[(i,s) for i,s in enumerate(sel) if not os.path.exists(os.path.join(outdir,f"{i:03d}.json"))]
    print("todo",len(todo),flush=True)
    with Pool(4,initializer=init) as pool:
        for (i,s),res in zip(todo,pool.imap(one,[s for _,s in todo])):
            json.dump(res,open(os.path.join(outdir,f"{i:03d}.json"),"w",encoding="utf-8"),ensure_ascii=False)
            print(i,s["name"],s["ver"],len(res["vb23"]),len(res["vb1"]),res["err"],flush=True)
    # merge
    vb23,vb1=[],[]
    for i,s in enumerate(sel):
        res=json.load(open(os.path.join(outdir,f"{i:03d}.json"),encoding="utf-8"))
        vb23+=res["vb23"]; vb1+=res["vb1"]
    json.dump(vb23,open(os.path.join(HERE,"census_vb23.json"),"w",encoding="utf-8"),ensure_ascii=False)
    json.dump(vb1,open(os.path.join(HERE,"census_vb1.json"),"w",encoding="utf-8"),ensure_ascii=False)
    cnt=collections.Counter()
    for c in vb23:
        for r in c["reasons"]: cnt[r]+=1
    print("VB23 census stmts",len(vb23),"reasons",cnt.most_common())
    cnt1=collections.Counter(c["text"][:80] for c in vb1)
    print("VB1 partial",sum(cnt1.values()),cnt1.most_common(40))
if __name__=="__main__": main()
