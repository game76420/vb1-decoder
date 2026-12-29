#!/usr/bin/env python3
"""v27A 量化：主31+盲21 VB2/VB3 完整簽名（證實/推定分開）+ desync。
用法 quant_v27a.py <decoder> <out.json>。樣本只靜態分析不執行。"""
import collections, hashlib, importlib.util, json, os, sys
from multiprocessing import Pool
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v24"))
sys.path.insert(0, os.path.join(ROOT, "work_v25", "e_blind"))
import collect as C
from quant_v25 import plan206
DEC = None
def init(p):
    global DEC
    s = importlib.util.spec_from_file_location("dec_mod", p)
    DEC = importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
def one(item):
    name, rel, ver, grp = item
    try:
        r = DEC.analyze(os.path.join(ROOT, rel),
                        os.path.join(ROOT, C.RT[ver]))
    except Exception as e:
        return dict(name=name, ver=ver, group=grp, error=repr(e))
    t = r["totals"]; procs = []
    for mod in r.get("modules", []):
        for pr in mod.get("procs", []):
            sg = pr.get("signature") or {}
            procs.append(dict(
                name=pr.get("name"), mod=mod.get("name"),
                event=(pr.get("event") or {}).get("event"),
                kind=sg.get("kind"), nparam=sg.get("nparam"),
                types=[p.get("type") for p in sg.get("params", [])],
                types_inferred=sg.get("types_inferred"),
                complete_inferred=bool(sg.get("complete_inferred")),
                kp=bool(sg.get("kind_proven")),
                np=bool(sg.get("nparam_proven")),
                tp=bool(sg.get("types_proven"))))
    return dict(name=name, ver=ver, group=grp,
                statements=t.get("pseudo_statements"),
                restored=t.get("pseudo_restored"),
                desyncs=t.get("desyncs"), procs=procs,
                sig_totals={k: t.get(k) for k in t
                            if k.startswith("sig_")})
def main():
    dec = os.path.abspath(sys.argv[1]); out = sys.argv[2]
    plan = [p for p in plan206()
            if p[3] in ("main31", "v22blind21") and p[2] in (2, 3)]
    with Pool(4, initializer=init, initargs=(dec,)) as pool:
        samples = pool.map(one, plan)
    ok = [s for s in samples if "error" not in s]
    procs = [p for s in ok for p in s["procs"]]
    complete = sum(1 for p in procs if p["kp"] and p["np"] and p["tp"])
    inferred = sum(1 for p in procs if p["complete_inferred"])
    agg = dict(
        samples=len(ok), errors=[s["name"] for s in samples
                                 if "error" in s],
        statements=sum(s["statements"] or 0 for s in ok),
        restored=sum(s["restored"] or 0 for s in ok),
        desyncs=sum(s["desyncs"] or 0 for s in ok),
        sig_procs=len(procs), sig_complete_proven=complete,
        sig_complete_proven_pct=round(100 * complete / len(procs), 2),
        sig_complete_inferred=inferred,
        sig_complete_with_inferred=complete + inferred,
        sig_complete_with_inferred_pct=round(
            100 * (complete + inferred) / len(procs), 2),
        inferred_type_dist=dict(collections.Counter(
            t for p in procs for t in (p["types_inferred"] or []))),
        event_idx=[(s["name"], p["name"], p["event"])
                   for s in ok for p in s["procs"]
                   if p["event"] and p["event"].startswith("event_idx")],
        incomplete_reasons=dict(collections.Counter(
            str(("event" if p["event"] else "nonevent",
                 p["nparam"], p["kp"], p["np"], p["tp"]))
            for p in procs
            if not (p["kp"] and p["np"] and p["tp"])).most_common(10)))
    meta = dict(decoder=dec, sha256=hashlib.sha256(
        open(dec, "rb").read()).hexdigest())
    json.dump(dict(meta=meta, agg=agg, samples=samples),
              open(out, "w", encoding="utf-8"),
              ensure_ascii=False, indent=1, default=str)
    print(json.dumps(agg, ensure_ascii=False, indent=1, default=str))
if __name__ == "__main__":
    main()
