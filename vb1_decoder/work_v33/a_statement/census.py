#!/usr/bin/env python3
"""v33A 普查：VB1 comment_only/partial 全 117 支 + VB2/VB3 有目標
reason 的樣本。用法 census.py [sample,csv]（預設全目標集）。
輸出 census_out.json（VB23）+ census_vb1.json。只靜態分析。"""
import collections, importlib.util, json, os, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
import collect as C
TARGET = {"expr_operand_lost", "underflow:array_idx", "unknown",
          "family", "call_indirect_unresolved", "comment_only",
          "bare_residual_unconsumed", "spurious_literal",
          "bare_var_ident", "bare_array_fragment", "exit_ambiguous",
          "underflow:mid", "underflow:binop"}
DEC = None

def load():
    s = importlib.util.spec_from_file_location(
        "cdec", os.path.join(HERE, "census_decoder.py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

def init():
    global DEC; DEC = load()

def one(s):
    DEC._CENSUS.clear(); DEC._CENSUS_VB1.clear()
    r = DEC.analyze(os.path.join(ROOT, s["rel"]),
                    os.path.join(ROOT, C.RT[s["ver"]]))
    t = r["totals"]
    vb23 = [dict(c, sample=s["name"]) for c in DEC._CENSUS]
    vb1 = [dict(c, sample=s["name"]) for c in DEC._CENSUS_VB1]
    return (s["name"], s["ver"], t.get("pseudo_statements"),
            t.get("pseudo_restored"), t.get("pseudo_comment_only"),
            vb23, vb1)

def main():
    d = json.load(open(os.path.join(ROOT, "work_v32", "quant_v32.json"),
                       encoding="utf-8"))
    if len(sys.argv) > 1:
        want = set(sys.argv[1].split(","))
        sel = [s for s in d["samples"] if s["name"] in want]
    else:
        sel = [s for s in d["samples"] if s["ver"] == 1 or
               TARGET & set(s.get("reasons") or {})]
    print("samples", len(sel), flush=True)
    with Pool(int(os.environ.get("CENSUS_POOL", "4")),
              initializer=init) as pool:
        res = pool.map(one, sel)
    vb23, vb1 = [], []
    for name, ver, st, rs, co, a, b in res:
        vb23 += a; vb1 += b
        print(name, ver, rs, "/", st, "comment_only", co,
              "census23", len(a), "censusvb1", len(b), flush=True)
    json.dump(vb23, open(os.path.join(HERE, "census_out.json"), "w",
                         encoding="utf-8"), ensure_ascii=False)
    json.dump(vb1, open(os.path.join(HERE, "census_vb1.json"), "w",
                        encoding="utf-8"), ensure_ascii=False)
    cnt = collections.Counter()
    for c in vb23:
        for r in c["reasons"]:
            cnt[r] += 1
    print("VB23 reasons", cnt.most_common())
    cnt1 = collections.Counter()
    for c in vb1:
        cnt1[(c["text"][:40], c["restored"])] += 1
    print("VB1 texts", cnt1.most_common(30))

if __name__ == "__main__":
    main()
