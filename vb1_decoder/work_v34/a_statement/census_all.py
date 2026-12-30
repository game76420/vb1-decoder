#!/usr/bin/env python3
"""v34A 全 census 分塊（pool2 防 OOM，可續跑）。只靜態分析。"""
import importlib.util, json, os, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
import collect as C
DEC = None
def load():
    s = importlib.util.spec_from_file_location(
        "cdec", os.path.join(HERE, "census_decoder.py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def init():
    global DEC; DEC = load()
def one(s):
    DEC._CENSUS.clear(); DEC._CENSUS_VB1.clear()
    try:
        r = DEC.analyze(os.path.join(ROOT, s["rel"]),
                        os.path.join(ROOT, C.RT[s["ver"]]))
        err = None
    except Exception as e:
        err = repr(e)
    return dict(name=s["name"], ver=s["ver"], err=err,
                vb23=[dict(c, sample=s["name"]) for c in DEC._CENSUS],
                vb1=[dict(c, sample=s["name"]) for c in DEC._CENSUS_VB1])
def main():
    d = json.load(open(os.path.join(ROOT, "work_v33", "quant_v33.json"),
                       encoding="utf-8"))
    sel = [s for s in d["samples"]
           if {k: v for k, v in (s.get("reasons") or {}).items()
               if k != "comment_only"}]
    outdir = os.path.join(HERE, "census_chunks")
    os.makedirs(outdir, exist_ok=True)
    todo = []
    for i, s in enumerate(sel):
        p = os.path.join(outdir, f"{i:03d}.json")
        if not os.path.exists(p):
            todo.append((i, s))
    print("sel", len(sel), "todo", len(todo), flush=True)
    with Pool(2, initializer=init) as pool:
        for (i, s), res in zip(todo, pool.imap(one, [s for _, s in todo])):
            json.dump(res, open(os.path.join(outdir, f"{i:03d}.json"), "w",
                                encoding="utf-8"), ensure_ascii=False)
            print(i, s["name"], s["ver"], len(res["vb23"]),
                  len(res["vb1"]), res["err"], flush=True)
if __name__ == "__main__":
    main()
