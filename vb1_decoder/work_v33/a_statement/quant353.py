#!/usr/bin/env python3
"""v33A 全 353 支量化（沿用 work_v32/quant_v32.py plan353 同口徑，
另加雙口徑欄位：comment_only / statements_exec / restored_exec /
restored_strict / restored_strict_exec / partial）。
用法 quant353.py <decoder_path> <out.json>。樣本只靜態分析不執行。"""
import collections, hashlib, importlib.util, json, os, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v24"))
import collect as C
from collect185 import plan166
DEC = None

def load(p):
    s = importlib.util.spec_from_file_location("dec_mod", p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

def plan353():
    p = list(plan166())
    for v in (25, 26, 27, 28, 29, 30, 31):
        d = json.load(open(os.path.join(
            ROOT, f"work_v{v}", "e_blind", "sources.json"), encoding="utf-8"))
        p += [(s["name"], s["exe_path"], s["vb_version"], f"v{v}blind21")
              for s in d["selected"]]
    d = json.load(open(os.path.join(
        ROOT, "work_v32", "e_blind", "sources.json"), encoding="utf-8"))
    p += [(s["name"], s["exe_path"], s["vb_version"], "v32blind21")
          for s in d["selected"]]
    return p

def init(dec):
    global DEC; DEC = load(dec)

def one(item):
    name, rel, ver, grp = item
    exe = os.path.join(ROOT, rel); rt = os.path.join(ROOT, C.RT[ver])
    try:
        r = DEC.analyze(exe, rt)
    except Exception as e:
        return dict(name=name, rel=rel, ver=ver, group=grp, error=repr(e))
    t = r["totals"]; reasons = collections.Counter()
    for mod in r.get("modules", []):
        ps = (mod.get("stats") or {}).get("pseudo") or {}
        for k, v in ps.items():
            if k.startswith("reason_"):
                reasons[k[7:]] += v
    return dict(
        name=name, rel=rel, ver=ver, group=grp,
        statements=t.get("pseudo_statements"),
        restored=t.get("pseudo_restored"),
        partial=t.get("pseudo_partial"),
        comment_only=t.get("pseudo_comment_only"),
        statements_exec=t.get("pseudo_statements_exec"),
        restored_exec=t.get("pseudo_restored_exec"),
        restored_strict=t.get("pseudo_restored_strict"),
        restored_strict_exec=t.get("pseudo_restored_strict_exec"),
        desyncs=t.get("desyncs"), procs=t.get("procs"),
        reasons=dict(reasons))

def main():
    dec = os.path.abspath(sys.argv[1]); out = sys.argv[2]
    with Pool(4, initializer=init, initargs=(dec,)) as pool:
        samples = pool.map(one, plan353())
    agg = {}
    def add(key, ss):
        def S(f):
            vals = [s.get(f) for s in ss]
            return sum(v for v in vals if v is not None) \
                if any(v is not None for v in vals) else None
        a = dict(samples=len(ss), statements=S("statements"),
                 restored=S("restored"), partial=S("partial"),
                 comment_only=S("comment_only"),
                 statements_exec=S("statements_exec"),
                 restored_exec=S("restored_exec"),
                 restored_strict=S("restored_strict"),
                 restored_strict_exec=S("restored_strict_exec"),
                 desyncs=S("desyncs"), procs=S("procs"))
        a["pct"] = round(100 * a["restored"] / a["statements"], 2) \
            if a["statements"] else None
        a["pct_exec"] = round(100 * a["restored_exec"] / a["statements_exec"], 2) \
            if a.get("restored_exec") is not None and a.get("statements_exec") else None
        a["pct_strict_exec"] = round(
            100 * a["restored_strict_exec"] / a["statements_exec"], 2) \
            if a.get("restored_strict_exec") is not None and a.get("statements_exec") else None
        rc = collections.Counter()
        for s in ss:
            rc.update(s.get("reasons") or {})
        a["reasons"] = dict(rc.most_common()); agg[key] = a
    ok = [s for s in samples if "error" not in s]
    for ver in (1, 2, 3):
        add(f"all353_VB{ver}", [s for s in ok if s["ver"] == ver])
        add(f"all332_VB{ver}", [s for s in ok if s["ver"] == ver
                                and s["group"] != "v32blind21"])
    add("all332", [s for s in ok if s["group"] != "v32blind21"])
    add("blind32", [s for s in ok if s["group"] == "v32blind21"])
    add("all353", ok)
    meta = dict(decoder=dec,
                sha256=hashlib.sha256(open(dec, 'rb').read()).hexdigest(),
                n=len(samples),
                errors=[s["name"] for s in samples if "error" in s])
    json.dump(dict(meta=meta, agg=agg, samples=samples),
              open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for k, a in agg.items():
        print(k, a["samples"], f'{a["restored"]}/{a["statements"]}={a["pct"]}%',
              "exec", f'{a["restored_exec"]}/{a["statements_exec"]}={a["pct_exec"]}%',
              "strict_exec", f'{a["restored_strict_exec"]}={a["pct_strict_exec"]}%',
              "comment_only", a["comment_only"],
              "desync", a["desyncs"], list(a["reasons"].items())[:8])

if __name__ == "__main__":
    main()
