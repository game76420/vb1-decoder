#!/usr/bin/env python3
"""v34A 普查：全 374 支有目標 reason 者 + VB1 partial 全支。
用法 census.py [sample,csv]。輸出 census_vb23.json + census_vb1.json。
樣本/runtime 只靜態分析不執行。"""
import collections, importlib.util, json, os, sys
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
    except Exception as e:
        return (s["name"], s["ver"], None, None, repr(e), [], [])
    t = r["totals"]
    vb23 = [dict(c, sample=s["name"]) for c in DEC._CENSUS]
    vb1 = [dict(c, sample=s["name"]) for c in DEC._CENSUS_VB1]
    return (s["name"], s["ver"], t.get("pseudo_statements"),
            t.get("pseudo_restored"), None, vb23, vb1)
def main():
    d = json.load(open(os.path.join(ROOT, "work_v33", "quant_v33.json"),
                       encoding="utf-8"))
    if len(sys.argv) > 1 and sys.argv[1]:
        want = set(sys.argv[1].split(","))
        sel = [s for s in d["samples"] if s["name"] in want]
    else:
        # VB2/VB3: 任一非 comment_only reason；VB1: partial>0
        sel = []
        for s in d["samples"]:
            rs = {k: v for k, v in (s.get("reasons") or {}).items()
                  if k != "comment_only"}
            if rs:
                sel.append(s)
    print("samples", len(sel), flush=True)
    with Pool(int(os.environ.get("CENSUS_POOL", "2")),
              initializer=init) as pool:
        res = pool.map(one, sel)
    vb23, vb1 = [], []
    for name, ver, st, rs, err, a, b in res:
        vb23 += a; vb1 += b
        if err:
            print("ERR", name, err, flush=True)
    json.dump(vb23, open(os.path.join(HERE, "census_vb23.json"), "w",
                         encoding="utf-8"), ensure_ascii=False)
    json.dump(vb1, open(os.path.join(HERE, "census_vb1.json"), "w",
                        encoding="utf-8"), ensure_ascii=False)
    cnt = collections.Counter()
    for c in vb23:
        for r in c["reasons"]:
            cnt[r] += 1
    print("VB23 census stmts", len(vb23), "reasons", cnt.most_common())
    cnt1 = collections.Counter()
    for c in vb1:
        if not c["restored"] and "comment_only" not in c["flags"]:
            cnt1[c["text"][:60]] += 1
    print("VB1 partial texts", sum(cnt1.values()), cnt1.most_common(40))
    cnt1b = collections.Counter()
    for c in vb1:
        if not c["restored"] and "comment_only" in c["flags"]:
            cnt1b[c["text"][:60]] += 1
    print("VB1 unrestored_comment", sum(cnt1b.values()), cnt1b.most_common(20))
if __name__ == "__main__":
    main()
