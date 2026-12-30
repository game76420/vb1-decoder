#!/usr/bin/env python3
"""v29 donor 擴池普查: plan269 中 plan147 外樣本的 Declare 記錄。
樣本只靜態分析不執行。輸出 census_donors.json"""
import importlib.util, json, os, sys
from multiprocessing import Pool
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v22"))
sys.path.insert(0, os.path.join(ROOT, "work_v24"))
sys.path.insert(0, os.path.join(ROOT, "work_v28", "e_blind"))
import collect as C
from collect147 import plan147
from quant_v28 import plan269
DEC = None
def init():
    global DEC
    s = importlib.util.spec_from_file_location("dec", os.path.join(ROOT, "vb1_decoder.py"))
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
    base = {p[1] for p in plan147()}
    items = [p for p in plan269() if p[1] not in base]
    print("donor extra", len(items), flush=True)
    with Pool(4, initializer=init) as pool:
        rows = pool.map(one, items)
    out = os.path.join(os.path.dirname(__file__), "census_donors.json")
    json.dump(rows, open(out, "w", encoding="utf-8"), ensure_ascii=False)
    ok = [r for r in rows if "error" not in r]
    print("samples", len(ok), "errors", [r["name"] for r in rows if "error" in r])
    print("declares", sum(len(r["declares"]) for r in ok))
if __name__ == "__main__":
    main()
