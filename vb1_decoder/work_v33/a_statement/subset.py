#!/usr/bin/env python3
"""子集驗證：修改版 vs work_v32 quant_v32.json 逐支。"""
import importlib.util, json, os, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
import collect as C
DEC = None

def init(path):
    global DEC
    s = importlib.util.spec_from_file_location("dec", path)
    DEC = importlib.util.module_from_spec(s); s.loader.exec_module(DEC)

def one(smp):
    r = DEC.analyze(os.path.join(ROOT, smp["rel"]),
                    os.path.join(ROOT, C.RT[smp["ver"]]))
    t = r["totals"]
    import collections
    reasons = collections.Counter()
    for mod in r.get("modules", []):
        ps = (mod.get("stats") or {}).get("pseudo") or {}
        for k, v in ps.items():
            if k.startswith("reason_"):
                reasons[k[7:]] += v
    return (smp["name"], t.get("pseudo_restored"),
            t.get("pseudo_statements"), t.get("desyncs"),
            t.get("pseudo_marker_only"),
            t.get("pseudo_unrestored_comment"),
            t.get("pseudo_statements_exec"),
            t.get("pseudo_restored_exec"), dict(reasons))

if __name__ == "__main__":
    dec = os.path.abspath(sys.argv[1])
    names = sys.argv[2].split(",")
    d = json.load(open(os.path.join(ROOT, "work_v32", "quant_v32.json"),
                       encoding="utf-8"))
    sel = [s for s in d["samples"] if s["name"] in names]
    with Pool(2, initializer=init, initargs=(dec,)) as pool:
        res = pool.map(one, sel)
    base = {s["name"]: s for s in d["samples"]}
    for name, rs, st, ds, mk, uc, se, re_, reasons in res:
        b = base[name]
        print(f"{name}: {b['restored']}/{b['statements']} -> {rs}/{st} "
              f"({rs-b['restored']:+d}/{st-b['statements']:+d}) desync {ds} "
              f"marker {mk} unrestored_comment {uc} exec {re_}/{se}")
        keys = sorted(set(b["reasons"]) | set(reasons))
        diff = {k: (b["reasons"].get(k, 0), reasons.get(k, 0))
                for k in keys
                if b["reasons"].get(k, 0) != reasons.get(k, 0)}
        if diff:
            print("  reasons", diff)
