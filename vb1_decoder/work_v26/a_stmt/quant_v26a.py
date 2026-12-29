#!/usr/bin/env python3
"""v26A 量化：plan206 同口徑 + 簽名統計 + call-site 普查採集。
用法 quant_v26a.py <decoder> <scope:all206|main_blind> <out.json>"""
import collections, hashlib, importlib.util, json, os, sys
from multiprocessing import Pool
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v21"))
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
        return dict(name=name, rel=rel, ver=ver, group=grp, error=repr(e))
    t = r["totals"]; reasons = collections.Counter()
    for mod in r.get("modules", []):
        ps = (mod.get("stats") or {}).get("pseudo") or {}
        for k, v in ps.items():
            if k.startswith("reason_"):
                reasons[k[7:]] += v
    sig = {k: t.get(k) for k in t if k.startswith("sig_")}
    procs, calls = [], []
    if ver in (2, 3):
        for mod in r.get("modules", []):
            for pr in mod.get("procs", []):
                sg = pr.get("signature") or {}
                insns = pr.get("instructions", [])
                for idx, i in enumerate(insns):
                    m = i["mnemonic"] or ""
                    if m.startswith("CALL_PROC") and len(i["operands"]) >= 2:
                        prev = [x["mnemonic"] for x in
                                insns[max(0, idx - 30):idx]]
                        calls.append(dict(
                            caller=pr.get("desc"), call_mn=m,
                            nargs=i["operands"][0],
                            target=i["operands"][1], prev=prev))
                procs.append(dict(
                    name=pr.get("name"), desc=pr.get("desc"),
                    event=bool(pr.get("event")),
                    event_name=(pr.get("event") or {}).get("event"),
                    kind=sg.get("kind"), nparam=sg.get("nparam"),
                    types=[p.get("type") for p in sg.get("params", [])],
                    byref=[p.get("byref") for p in sg.get("params", [])],
                    types_proven=sg.get("types_proven"),
                    kind_proven=sg.get("kind_proven"),
                    nparam_proven=sg.get("nparam_proven"),
                    words=(pr.get("descriptor") or {}).get("words")))
    return dict(name=name, rel=rel, ver=ver, group=grp,
                statements=t.get("pseudo_statements"),
                restored=t.get("pseudo_restored"),
                partial=t.get("pseudo_partial"), desyncs=t.get("desyncs"),
                procs=t.get("procs"), reasons=dict(reasons), sig=sig,
                proc_list=procs, calls=calls)
def main():
    dec = os.path.abspath(sys.argv[1]); scope = sys.argv[2]; out = sys.argv[3]
    plan = plan206()
    if scope == "main_blind":
        plan = [p for p in plan if p[3] in ("main31", "v22blind21")]
    with Pool(4, initializer=init, initargs=(dec,)) as pool:
        samples = pool.map(one, plan)
    agg = {}
    def add(key, ss):
        a = dict(samples=len(ss),
                 statements=sum(s["statements"] or 0 for s in ss),
                 restored=sum(s["restored"] or 0 for s in ss),
                 desyncs=sum(s["desyncs"] or 0 for s in ss),
                 procs=sum(s["procs"] or 0 for s in ss))
        a["pct"] = round(100 * a["restored"] / a["statements"], 2) \
            if a["statements"] else None
        rc = collections.Counter()
        for s in ss:
            rc.update(s.get("reasons") or {})
        a["reasons"] = dict(rc.most_common())
        sg = collections.Counter()
        for s in ss:
            for k, v in (s.get("sig") or {}).items():
                if isinstance(v, int):
                    sg[k] += v
        a["sig"] = dict(sg)
        # 簽名完整：kind+nparam+types 全證實（v25 口徑）
        pl = [p for s in ss for p in s.get("proc_list") or []]
        a["sig_procs"] = len(pl)
        a["sig_complete"] = sum(1 for p in pl if p["kind_proven"]
                                and p["nparam_proven"] and p["types_proven"])
        a["sig_kind"] = sum(1 for p in pl if p["kind_proven"])
        a["sig_nparam"] = sum(1 for p in pl if p["nparam_proven"])
        a["sig_types"] = sum(1 for p in pl if p["types_proven"])
        agg[key] = a
    ok = [s for s in samples if "error" not in s]
    for grp in sorted(set(s["group"] for s in ok)):
        add(grp, [s for s in ok if s["group"] == grp])
    for ver in (1, 2, 3):
        add(f"all_VB{ver}", [s for s in ok if s["ver"] == ver])
    add("all", ok)
    add("main_blind", [s for s in ok if s["group"] in
                       ("main31", "v22blind21")])
    add("main_blind_vb23", [s for s in ok if s["ver"] in (2, 3) and
                            s["group"] in ("main31", "v22blind21")])
    meta = dict(decoder=dec, scope=scope,
                sha256=hashlib.sha256(open(dec, "rb").read()).hexdigest(),
                n=len(samples),
                errors=[s["name"] for s in samples if "error" in s])
    json.dump(dict(meta=meta, agg=agg, samples=samples),
              open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for k, a in agg.items():
        print(k, a["samples"], f'{a["restored"]}/{a["statements"]}={a["pct"]}%',
              "desync", a["desyncs"], "sig_complete",
              f'{a["sig_complete"]}/{a["sig_procs"]}',
              list(a["reasons"].items())[:6])
if __name__ == "__main__":
    main()
