#!/usr/bin/env python3
"""v32 B donor 擴池: plan332 中 plan269 外 63 支 Declare 記錄(靜態,不執行)。
用法 census_donors_v32.py <decoder> <out.json>"""
import importlib.util, json, os, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v24"))
sys.path.insert(0, os.path.join(ROOT, "work_v28", "e_blind"))
sys.path.insert(0, os.path.join(ROOT, "work_v31"))
import collect as C
from quant_v28 import plan269
from quant_v31 import plan332
DEC = None
def init(dec):
    global DEC
    s = importlib.util.spec_from_file_location("dec", dec)
    DEC = importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
def one(item):
    name, rel, ver, grp = item
    exe = os.path.join(ROOT, rel)
    try:
        r = DEC.analyze(exe, os.path.join(ROOT, C.RT[ver]))
    except Exception as e:
        return dict(name=name, rel=rel, ver=ver, group=grp, error=repr(e))
    if ver == 1:
        decls = []
        for m in r.get("modules", []):
            decls += m.get("declares") or []
    else:
        decls = r.get("declares") or []
    return dict(name=name, rel=rel, ver=ver, group=grp, declares=decls)
def main():
    dec = os.path.abspath(sys.argv[1]); out = sys.argv[2]
    base = {p[1] for p in plan269()}
    items = [p for p in plan332() if p[1] not in base]
    print("donor extra", len(items), flush=True)
    with Pool(4, initializer=init, initargs=(dec,)) as pool:
        rows = pool.map(one, items)
    json.dump(rows, open(out, "w", encoding="utf-8"), ensure_ascii=False)
    ok = [r for r in rows if "error" not in r]
    print("samples", len(ok), "errors", [r["name"] for r in rows if "error" in r])
    print("declares", sum(len(r["declares"]) for r in ok))
if __name__ == "__main__":
    main()
