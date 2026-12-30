#!/usr/bin/env python3
"""v30 sig34 程序參數存取上下文普查（靜態分析，不執行樣本）。
輸出 census_sig_ctx.json：每程序 signature/event/words/ncalls +
heap 模板 frame offset 存取形（mnemonic/next/shared）。"""
import collections, importlib.util, json, os, struct, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v25", "e_blind"))
import collect as C
from quant_v25 import plan206
DEC = None
def init():
    global DEC
    s = importlib.util.spec_from_file_location(
        "dec", os.path.join(HERE, "base_v29_decoder.py"))
    DEC = importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
def one(item):
    name, rel, ver, grp = item
    exe = os.path.join(ROOT, rel)
    try:
        r = DEC.analyze(exe, os.path.join(ROOT, C.RT[ver]))
        ne = DEC.NEFile(open(exe, "rb").read())
        forms, project, blob, skipped = DEC._vb23_parse_forms(ne, ver)
    except Exception as e:
        return dict(name=name, error=repr(e))
    tpls = DEC._vb28_heap_templates(blob)
    out = []
    for mod in r.get("modules", []):
        shared = collections.Counter()
        for pr in mod["procs"]:
            shared.update({i["operands"][0] for i in pr["instructions"]
                           if i["mnemonic"] and "LOCAL" in i["mnemonic"]
                           and i["operands"] and i["operands"][0] < 0x8000})
        for pr in mod["procs"]:
            sg = pr.get("signature") or {}
            words = (pr.get("descriptor") or {}).get("words")
            imgs = tpls.get(words[10], []) if words and len(words) > 10 else []
            by_frame = {}
            insns = pr["instructions"]
            for i, insn in enumerate(insns):
                m = insn.get("mnemonic") or ""
                ops = insn.get("operands") or []
                if ("LOCAL" not in m or not ops or ops[0] >= 0x8000
                        or m in ("LOCAL_CLEANUP", "LOAD_LOCAL_VARIANT_ADDR",
                                 "STORE_LOCAL_VARIANT")):
                    continue
                op = ops[0]
                frames = [struct.unpack_from("<h", img, op - 4)[0]
                          for img in imgs if 4 <= op <= len(img)]
                if not frames or len(set(frames)) != 1:
                    continue
                fr = frames[0]
                ent = by_frame.setdefault(
                    str(fr), {"mn": [], "nexts": [], "shared": shared[op]})
                if m not in ent["mn"]:
                    ent["mn"].append(m)
                if i + 1 < len(insns):
                    nx = insns[i + 1].get("mnemonic") or ""
                    if nx not in ent["nexts"]:
                        ent["nexts"].append(nx)
            out.append(dict(
                sample=name, ver=ver, mod=mod["name"], seg=mod["segment"],
                name=pr["name"], desc=pr.get("desc"),
                event=(pr.get("event") or {}).get("event"),
                is_array=(pr.get("event") or {}).get("is_array"),
                kind=sg.get("kind"), ret=sg.get("return_type"),
                nparam=sg.get("nparam"), kp=bool(sg.get("kind_proven")),
                np=bool(sg.get("nparam_proven")), tp=bool(sg.get("types_proven")),
                tile=bool(sg.get("param_desc_tile")),
                types=[p.get("type") for p in sg.get("params", [])],
                byref=[p.get("byref") for p in sg.get("params", [])],
                proven=[bool(p.get("proven")) for p in sg.get("params", [])],
                call_nargs=sg.get("call_nargs"),
                complete_inferred=bool(sg.get("complete_inferred")),
                complete_caller_inferred=bool(
                    sg.get("complete_caller_inferred")),
                types_caller_inferred=sg.get("types_caller_inferred"),
                words=words, by_frame=by_frame,
                ninsn=len(insns)))
    return dict(name=name, ver=ver, procs=out)
def main():
    items = [p for p in plan206()
             if p[3] in ("main31", "v22blind21") and p[2] in (2, 3)]
    print("items", len(items), flush=True)
    with Pool(4, initializer=init) as pool:
        rows = pool.map(one, items)
    json.dump(rows, open(os.path.join(HERE, "census_sig_ctx.json"), "w",
                         encoding="utf-8"), ensure_ascii=False)
    print("samples", len([r for r in rows if "error" not in r]),
          "errors", [r["name"] for r in rows if "error" in r],
          "procs", sum(len(r.get("procs", [])) for r in rows))
if __name__ == "__main__":
    main()
