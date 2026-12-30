#!/usr/bin/env python3
"""v29 普查: sig34 ∪ declare99 聯合, 呼叫點 tracker (使用者程序+Declare)
+ 簽名/Declare/ext 全欄位 + 程序 local operand 存取形。
樣本只靜態分析不執行。輸出 census_calls.json"""
import collections, importlib.util, json, os, sys
from multiprocessing import Pool
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v22"))
sys.path.insert(0, os.path.join(ROOT, "work_v24"))
sys.path.insert(0, os.path.join(ROOT, "work_v25", "e_blind"))
import collect as C
from collect147 import plan147
from quant_v25 import plan206
DEC = None
def init():
    global DEC
    s = importlib.util.spec_from_file_location("dec", os.path.join(ROOT, "vb1_decoder.py"))
    DEC = importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
def one(item):
    name, rel, ver, grp, in_sig, in_decl = item
    exe = os.path.join(ROOT, rel)
    try:
        ne = DEC.NEFile(open(exe, "rb").read())
        forms, project, blob, skipped = DEC._vb23_parse_forms(ne, ver)
        seg3 = ne.segment_bytes(ne.segments[2]) if len(ne.segments) >= 3 else b""
        proc_recs, ext_recs = DEC._vb23_scan_seg3_records(seg3, ver)
        r = DEC.analyze(exe, os.path.join(ROOT, C.RT[ver]))
    except Exception as e:
        return dict(name=name, rel=rel, error=repr(e))
    targets = set(proc_recs) | set(ext_recs)
    direct = DEC.VB23_DIRECT_CALL_TOKENS[ver]
    indirect = DEC.VB23_INDIRECT_CALL_TOKEN[ver]
    procs, calls = [], []
    for mod in r.get("modules", []):
        shared = collections.Counter()
        for pr in mod["procs"]:
            ops = {i["operands"][0] for i in pr["instructions"]
                   if i["mnemonic"] and i["operands"] and i["operands"][0] < 0x8000}
            shared.update(ops)
        for pr in mod["procs"]:
            sg = pr.get("signature") or {}
            acc = collections.defaultdict(set)
            for i in pr["instructions"]:
                m = i["mnemonic"] or ""; ops = i["operands"] or []
                if ops and ops[0] < 0x8000 and ("LOAD" in m or "STORE" in m):
                    acc[ops[0]].add(m)
            procs.append(dict(
                mod=mod["name"], seg=mod["segment"], name=pr["name"],
                desc=pr.get("desc"),
                words=(pr.get("descriptor") or {}).get("words"),
                event=(pr.get("event") or {}).get("event"),
                kind=sg.get("kind"), ret=sg.get("return_type"),
                nparam=sg.get("nparam"),
                types=[p.get("type") for p in sg.get("params", [])],
                byref=[p.get("byref") for p in sg.get("params", [])],
                param_proven=[bool(p.get("proven")) for p in sg.get("params", [])],
                tile=bool(sg.get("param_desc_tile")),
                kp=bool(sg.get("kind_proven")), np=bool(sg.get("nparam_proven")),
                tp=bool(sg.get("types_proven")),
                complete_inferred=bool(sg.get("complete_inferred")),
                call_nargs=sg.get("call_nargs"),
                acc={str(op): sorted(mn) for op, mn in acc.items()},
                shared={str(op): shared[op] for op in acc}))
            for call in DEC._vb23_declare_track_proc(
                    pr["instructions"], targets, direct, indirect, {},
                    mod["segment"]):
                status, solved = DEC._vb23_declare_solve_call(call)
                calls.append(dict(caller_mod=mod["name"], caller=pr["name"],
                                  caller_seg=mod["segment"],
                                  desc=call["desc"], nargs=call["nargs"],
                                  frame=call["frame"], fixups=call["fixups"],
                                  popped=call["popped"], status=status,
                                  solved=solved,
                                  is_ext=call["desc"] in ext_recs))
    return dict(name=name, rel=rel, ver=ver, group=grp, in_sig=in_sig,
                in_decl=in_decl, procs=procs, calls=calls,
                declares=r.get("declares") or [],
                ext={str(k): v for k, v in ext_recs.items()},
                totals={k: v for k, v in (r.get("totals") or {}).items()
                        if isinstance(v, (int, float, str))})
def main():
    sig = {(p[1]): p for p in plan206()
           if p[3] in ("main31", "v22blind21") and p[2] in (2, 3)}
    decl = {(p[1]): p for p in plan147() if p[2] in (2, 3)}
    items = []
    for rel in sorted(set(sig) | set(decl)):
        p = sig.get(rel) or decl[rel]
        items.append((p[0], p[1], p[2], p[3], rel in sig, rel in decl))
    print("union", len(items), "sig", len(sig), "decl", len(decl), flush=True)
    with Pool(4, initializer=init) as pool:
        samples = pool.map(one, items)
    out = os.path.join(os.path.dirname(__file__), "census_calls.json")
    json.dump(samples, open(out, "w", encoding="utf-8"), ensure_ascii=False)
    ok = [s for s in samples if "error" not in s]
    print("samples", len(ok), "errors", [s["name"] for s in samples if "error" in s])
    print("calls", sum(len(s["calls"]) for s in ok))
if __name__ == "__main__":
    main()
