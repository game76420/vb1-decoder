#!/usr/bin/env python3
"""v29 普查: 34 支 sig 樣本 local 描述子窗口字 + 事件型別對照。
樣本只靜態分析不執行。輸出 census_desc.json"""
import collections, importlib.util, json, os, struct, sys
from multiprocessing import Pool
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v24"))
sys.path.insert(0, os.path.join(ROOT, "work_v25", "e_blind"))
import collect as C
from quant_v25 import plan206
DEC = None
def init():
    global DEC
    s = importlib.util.spec_from_file_location("dec", os.path.join(ROOT, "vb1_decoder.py"))
    DEC = importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
def one(item):
    name, rel, ver, grp = item
    exe = os.path.join(ROOT, rel)
    try:
        ne = DEC.NEFile(open(exe, "rb").read())
        forms, project, blob, skipped = DEC._vb23_parse_forms(ne, ver)
        tpls = DEC._vb28_heap_templates(blob)
        r = DEC.analyze(exe, os.path.join(ROOT, C.RT[ver]))
    except Exception as e:
        return dict(name=name, error=repr(e))
    procs = []
    for mod in r.get("modules", []):
        shared = collections.Counter()
        for pr in mod["procs"]:
            ops = {i["operands"][0] for i in pr["instructions"]
                   if i["mnemonic"] and "LOCAL" in i["mnemonic"]
                   and i["operands"] and i["operands"][0] < 0x8000}
            shared.update(ops)
        for pr in mod["procs"]:
            sg = pr.get("signature") or {}
            words = (pr.get("descriptor") or {}).get("words") or []
            imgs = tpls.get(words[10], []) if len(words) > 10 else []
            acc = collections.defaultdict(set)
            nxt = collections.defaultdict(set)
            insns = pr["instructions"]
            for idx, i in enumerate(insns):
                m = i["mnemonic"] or ""; ops = i["operands"] or []
                if "LOCAL" in m and ops and ops[0] < 0x8000 and m not in (
                        "LOCAL_CLEANUP", "LOAD_LOCAL_VARIANT_ADDR",
                        "STORE_LOCAL_VARIANT"):
                    acc[ops[0]].add(m)
                    if idx + 1 < len(insns):
                        nxt[ops[0]].add(insns[idx+1]["mnemonic"] or "")
            entries = []
            for op in sorted(acc):
                windows = []
                for img in imgs:
                    if op - 24 >= 0 and op + 24 <= len(img):
                        windows.append(list(struct.unpack_from("<24h", img, op - 24)))
                    elif 4 <= op <= len(img):
                        windows.append(None)
                entries.append(dict(op=op, shared=shared[op],
                                    mn=sorted(acc[op]), nxt=sorted(nxt[op]),
                                    windows=windows))
            procs.append(dict(
                mod=mod["name"], seg=mod["segment"], name=pr["name"],
                desc=pr.get("desc"),
                event=(pr.get("event") or {}).get("event"),
                is_array=(pr.get("event") or {}).get("is_array"),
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
                w6=words[6] if len(words) > 6 else None,
                w7hi=(words[7] >> 8) if len(words) > 7 else None,
                w10=words[10] if len(words) > 10 else None,
                ntpl=len(imgs), tpl_sizes=[len(x) for x in imgs],
                acc=entries,
                insns=[[i["mnemonic"], i["operands"]] for i in insns]))
    return dict(name=name, ver=ver, group=grp, procs=procs,
                totals={k: v for k, v in (r.get("totals") or {}).items()
                        if isinstance(v, (int, float, str))})
def main():
    plan = [p for p in plan206() if p[3] in ("main31", "v22blind21") and p[2] in (2, 3)]
    with Pool(4, initializer=init) as pool:
        samples = pool.map(one, plan)
    out = os.path.join(os.path.dirname(__file__), "census_desc.json")
    json.dump(samples, open(out, "w", encoding="utf-8"), ensure_ascii=False)
    ok = [s for s in samples if "error" not in s]
    print("samples", len(ok), "errors", [s["name"] for s in samples if "error" in s])
    print("procs", sum(len(s["procs"]) for s in ok))
if __name__ == "__main__":
    main()
