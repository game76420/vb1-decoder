#!/usr/bin/env python3
"""v34 B 普查2: sig34 每程序 local operand 區間 + 模板 words +
mnemonic 序列（LONG 上下文/描述子掃描 GT 驗證用）。靜態不執行。
用法 census2_v34.py <decoder> <out.json>"""
import collections, importlib.util, json, os, struct, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v22"))
sys.path.insert(0, os.path.join(ROOT, "work_v25", "e_blind"))
import collect as C
from quant_v25 import plan206
DEC = None
def load(p):
    s = importlib.util.spec_from_file_location("dec_mod", p)
    if s is None or s.loader is None:
        raise SystemExit(f"decoder path not loadable: {p}")
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m
def init(dec):
    global DEC; DEC = load(dec)

def one(item):
    name, rel, ver, grp = item
    exe = os.path.join(ROOT, rel)
    try:
        r = DEC.analyze(exe, os.path.join(ROOT, C.RT[ver]))
    except Exception as e:
        return dict(name=name, error=repr(e))
    data = open(exe, "rb").read()
    ne = DEC.NEFile(data, os.path.basename(exe))
    try:
        _f, _p, blob, _s = DEC._vb23_parse_forms(ne, ver)
    except Exception:
        blob = b""
    tpls = DEC._vb28_heap_templates(blob)
    tpl_words = {}
    for k, imgs in tpls.items():
        img = imgs[0]
        tpl_words[str(k)] = [struct.unpack_from("<h", img, i)[0]
                             for i in range(0, len(img) - 1, 2)]
    out = []
    for mod in r.get("modules", []):
        shared = collections.Counter()
        for pr in mod.get("procs", []):
            shared.update({i["operands"][0]
                           for i in pr.get("instructions", [])
                           if i.get("mnemonic")
                           and "LOCAL" in i["mnemonic"]
                           and i.get("operands")
                           and i["operands"][0] < 0x8000})
        for pr in mod.get("procs", []):
            sg = pr.get("signature") or {}
            words = (pr.get("descriptor") or {}).get("words") or []
            ins = pr.get("instructions", [])
            ops_uniq = sorted({i["operands"][0] for i in ins
                               if i.get("mnemonic")
                               and "LOCAL" in i["mnemonic"]
                               and i.get("operands")
                               and i["operands"][0] < 0x8000
                               and shared.get(i["operands"][0], 0) == 1})
            ops_all = sorted({i["operands"][0] for i in ins
                              if i.get("mnemonic")
                              and "LOCAL" in i["mnemonic"]
                              and i.get("operands")
                              and i["operands"][0] < 0x8000})
            full = bool(sg.get("kind_proven")
                        and sg.get("nparam_proven")
                        and sg.get("types_proven")
                        and (sg.get("kind") == "Sub"
                             or sg.get("return_type")))
            out.append(dict(
                sample=name, ver=ver, mod=mod.get("name"),
                name=pr.get("name"), desc=pr.get("desc"),
                event=(pr.get("event") or {}).get("event"),
                full=full, kind=sg.get("kind"),
                ret=sg.get("return_type"), nparam=sg.get("nparam"),
                kp=bool(sg.get("kind_proven")),
                np=bool(sg.get("nparam_proven")),
                tp=bool(sg.get("types_proven")),
                tile=bool(sg.get("param_desc_tile")),
                frame=(words[7] >> 8) * 2 if len(words) > 7 else None,
                w10=words[10] if len(words) > 10 else None,
                types=[p.get("type") for p in sg.get("params", [])],
                byref=[p.get("byref") for p in sg.get("params", [])],
                proven=[bool(p.get("proven"))
                        for p in sg.get("params", [])],
                frame_offsets=[p.get("frame_offset")
                               for p in sg.get("params", [])],
                call_nargs=sg.get("call_nargs"),
                ci=bool(sg.get("complete_inferred")),
                cci=bool(sg.get("complete_caller_inferred")),
                cesi=bool(sg.get("complete_event_shape_inferred")),
                comb=bool(sg.get("complete_combined_inferred")),
                types_comb=sg.get("types_combined_inferred"),
                ops_uniq=ops_uniq, ops_all=ops_all,
                mn=[i.get("mnemonic") or "" for i in ins],
                operands=[i.get("operands") for i in ins],
                code_len=pr.get("code_len")))
    return dict(name=name, rel=rel, ver=ver, procs=out,
                tpl_words=tpl_words)

def main():
    dec = os.path.abspath(sys.argv[1]); out = sys.argv[2]
    if not os.path.isfile(dec) or not dec.endswith(".py"):
        raise SystemExit(f"decoder not a .py file: {dec}")
    load(dec)
    items = [p for p in plan206()
             if p[3] in ("main31", "v22blind21") and p[2] in (2, 3)]
    seen = {}
    for p in items:
        seen.setdefault(p[1], p)
    items = list(seen.values())
    print("samples", len(items), flush=True)
    with Pool(4, initializer=init, initargs=(dec,)) as pool:
        rows = pool.map(one, items)
    json.dump(rows, open(out, "w", encoding="utf-8"),
              ensure_ascii=False)
    procs = [p for r in rows if "procs" in r for p in r["procs"]]
    print("procs", len(procs), "inc",
          sum(1 for p in procs if not p["full"]),
          "errors", [r["name"] for r in rows if "error" in r])

if __name__ == "__main__":
    main()
