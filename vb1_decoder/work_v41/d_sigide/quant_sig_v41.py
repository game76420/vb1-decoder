#!/usr/bin/env python3
"""v30 B路同口徑量化: sig34(main31+v22blind21 VB2/VB3) + declare99(plan147 VB2/VB3)。
用法 quant_v30.py <decoder_path> <out.json>。樣本/runtime只靜態分析不執行。"""
import collections, hashlib, importlib.util, json, os, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v22"))
sys.path.insert(0, os.path.join(ROOT, "work_v25", "e_blind"))
import collect as C
from collect147 import plan147
from quant_v25 import plan206
DEC = None
def load(p):
    s = importlib.util.spec_from_file_location("dec_mod", p)
    if s is None or s.loader is None:
        raise SystemExit(f"decoder path not loadable as .py: {p}")
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def init(dec):
    global DEC; DEC = load(dec)
def one(item):
    name, rel, ver, grp, in_sig, in_decl = item
    exe = os.path.join(ROOT, rel)
    try:
        r = DEC.analyze(exe, os.path.join(ROOT, C.RT[ver]))
    except Exception as e:
        return dict(name=name, rel=rel, ver=ver, group=grp, error=repr(e))
    t = {k: v for k, v in (r.get("totals") or {}).items()
         if isinstance(v, (int, float))}
    inc, procs = [], 0
    for mod in r.get("modules", []):
        for pr in mod.get("procs", []):
            procs += 1
            sg = pr.get("signature") or {}
            full = bool(sg.get("kind_proven") and sg.get("nparam_proven")
                        and sg.get("types_proven")
                        and (sg.get("kind") == "Sub" or sg.get("return_type")))
            if not full:
                inc.append(dict(
                    mod=mod.get("name"), seg=mod.get("segment"),
                    name=pr.get("name"), desc=pr.get("desc"),
                    event=(pr.get("event") or {}).get("event"),
                    kind=sg.get("kind"), ret=sg.get("return_type"),
                    nparam=sg.get("nparam"), kp=bool(sg.get("kind_proven")),
                    np=bool(sg.get("nparam_proven")), tp=bool(sg.get("types_proven")),
                    tile=bool(sg.get("param_desc_tile")),
                    types=[p.get("type") for p in sg.get("params", [])],
                    byref=[p.get("byref") for p in sg.get("params", [])],
                    proven=[bool(p.get("proven")) for p in sg.get("params", [])],
                    call_nargs=sg.get("call_nargs"),
                    complete_inferred=bool(sg.get("complete_inferred")),
                    complete_caller_inferred=bool(sg.get("complete_caller_inferred")),
                    types_caller_inferred=sg.get("types_caller_inferred"),
                    complete_event_shape_inferred=bool(
                        sg.get("complete_event_shape_inferred")),
                    types_event_shape_inferred=sg.get(
                        "types_event_shape_inferred"),
                    types_inferred=sg.get("types_inferred"),
                    complete_combined_inferred=bool(
                        sg.get("complete_combined_inferred")),
                    complete_template_inferred=bool(
                        sg.get("complete_template_inferred")),
                    types_template_inferred=sg.get(
                        "types_template_inferred"),
                    types_combined_inferred=sg.get(
                        "types_combined_inferred"),
                    words=(pr.get("descriptor") or {}).get("words")))
    declares = r.get("declares") or []
    return dict(name=name, rel=rel, ver=ver, group=grp, in_sig=in_sig,
                in_decl=in_decl, totals=t, procs=procs, incomplete=inc,
                declares=declares)
def main():
    dec = os.path.abspath(sys.argv[1]); out = sys.argv[2]
    # 守衛：路徑錯誤時 Pool initializer 會無限重生 worker 灌爆 log
    # （2026-12-30 quant_magic.log 72MB/123萬行即此因），先在主程序驗證。
    if not os.path.isfile(dec) or not dec.endswith(".py"):
        raise SystemExit(f"decoder not a .py file: {dec}")
    load(dec)  # 主程序先載入一次，失敗即停，不進 Pool
    sig = {p[1]: p for p in plan206()
           if p[3] in ("main31", "v22blind21") and p[2] in (2, 3)}
    decl = {p[1]: p for p in plan147() if p[2] in (2, 3)}
    items = []
    for rel in sorted(set(sig) | set(decl)):
        p = sig.get(rel) or decl[rel]
        items.append((p[0], p[1], p[2], p[3], rel in sig, rel in decl))
    with Pool(4, initializer=init, initargs=(dec,)) as pool:
        samples = pool.map(one, items)
    ok = [s for s in samples if "error" not in s]
    ss = [s for s in ok if s["in_sig"]]
    dd = [s for s in ok if s["in_decl"]]
    def T(sss, k): return sum((s["totals"].get(k) or 0) for s in sss)
    sig_agg = dict(
        samples=len(ss), errors=[s["name"] for s in samples if "error" in s],
        statements=T(ss, "pseudo_statements"), restored=T(ss, "pseudo_restored"),
        desyncs=T(ss, "desyncs"), sig_procs=T(ss, "sig_procs"),
        sig_full_proven=T(ss, "sig_full_proven"),
        sig_full_inferred=T(ss, "sig_full_inferred"),
        sig_full_caller_inferred=T(ss, "sig_full_caller_inferred"),
        sig_full_event_shape_inferred=T(
            ss, "sig_full_event_shape_inferred"),
        sig_full_combined_inferred=T(
            ss, "sig_full_combined_inferred"),
        sig_full_template_inferred=T(
            ss, "sig_full_template_inferred"),
        incomplete=sum(len(s["incomplete"]) for s in ss))
    # union of inferred layers (overlap not double counted)
    both = 0; either = 0; either3 = 0; either4 = 0; comb_new = 0; either5 = 0; tpl_new = 0
    for s in ss:
        for p in s["incomplete"]:
            a, b = p["complete_inferred"], p["complete_caller_inferred"]
            c = p.get("complete_event_shape_inferred")
            both += bool(a and b); either += bool(a or b)
            either3 += bool(a or b or c)
            d_ = p.get("complete_combined_inferred")
            either4 += bool(a or b or c or d_)
            comb_new += bool(d_ and not (a or b or c))
            e_ = p.get("complete_template_inferred")
            either5 += bool(a or b or c or d_ or e_)
            tpl_new += bool(e_ and not (a or b or c or d_))
    sig_agg["inferred_overlap"] = both
    sig_agg["inferred_either"] = either
    sig_agg["inferred_either3"] = either3
    sig_agg["inferred_either4"] = either4
    sig_agg["combined_new_vs_either3"] = comb_new
    sig_agg["inferred_either5"] = either5
    sig_agg["template_new_vs_either4"] = tpl_new
    sig_agg["sig_full_with_either5_inferred_pct"] = round(
        100 * (sig_agg["sig_full_proven"] + either5)
        / sig_agg["sig_procs"], 2)
    sig_agg["sig_full_with_either4_inferred_pct"] = round(
        100 * (sig_agg["sig_full_proven"] + either4)
        / sig_agg["sig_procs"], 2)
    sig_agg["sig_full_proven_pct"] = round(
        100 * sig_agg["sig_full_proven"] / sig_agg["sig_procs"], 2)
    sig_agg["sig_full_with_either_inferred_pct"] = round(
        100 * (sig_agg["sig_full_proven"] + either) / sig_agg["sig_procs"], 2)
    pool_decl = [d for s in dd for d in s["declares"]]
    rem = [dict(sample=s["name"], dll=d.get("dll"), name=d.get("name"),
                nargs=d.get("nargs"), frame=d.get("frame_bytes"),
                calls=d.get("call_sites"), ret=d.get("return_type"),
                arg_types=[(a.get("type"), a.get("byval"), a.get("grade"))
                           for a in d.get("arg_types", [])])
           for s in dd for d in s["declares"]
           if not d.get("signature_typed_complete")
           and not d.get("signature_typed_complete_transfer")]
    decl_agg = dict(
        samples=len(dd), pool=len(pool_decl),
        typed=sum(1 for d in pool_decl if d.get("signature_typed_complete")),
        strict=sum(1 for d in pool_decl
                   if d.get("signature_typed_complete_strict")),
        typed_zeroarg=sum(1 for d in pool_decl
                          if d.get("signature_typed_complete_zeroarg")),
        transfer=sum(1 for d in pool_decl
                     if d.get("signature_typed_complete_transfer")),
        transfer_by_source=dict(collections.Counter(
            d.get("transfer_source") for d in pool_decl
            if d.get("signature_typed_complete_transfer"))),
        nargs_inferred=sum(1 for d in pool_decl
                           if d.get("nargs_inferred_transfer") is not None),
        alias_inferred=sum(1 for d in pool_decl
                           if d.get("alias_inferred_vb_name")),
        arg_names_inferred=sum(1 for d in pool_decl
                               if d.get("arg_names_inferred")),
        positions=T(dd, "declare_arg_positions"),
        positions_typed=T(dd, "declare_arg_positions_typed"),
        byref_any=T(dd, "declare_arg_positions_byref_any"),
        calls=T(dd, "declare_call_sites_tracked"),
        unique=T(dd, "declare_call_sites_solved_unique"),
        multi=T(dd, "declare_call_sites_solved_multi"),
        none=T(dd, "declare_call_sites_solved_none"),
        remaining=len(rem))
    decl_agg["with_transfer"] = decl_agg["typed"] + decl_agg["transfer"]
    decl_agg["typed_pct"] = round(100 * decl_agg["typed"] / decl_agg["pool"], 2)
    decl_agg["with_transfer_pct"] = round(
        100 * decl_agg["with_transfer"] / decl_agg["pool"], 2)
    meta = dict(decoder=dec,
                sha256=hashlib.sha256(open(dec, "rb").read()).hexdigest())
    json.dump(dict(meta=meta, sig=sig_agg, declare=decl_agg,
                   remaining_declares=rem,
                   incomplete=[dict(sample=s["name"], **p)
                               for s in ss for p in s["incomplete"]],
                   samples=[{k: v for k, v in s.items()
                             if k not in ("declares", "incomplete")}
                            for s in samples]),
              open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("sig", sig_agg)
    print("declare", decl_agg)
if __name__ == "__main__":
    main()
