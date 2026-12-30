#!/usr/bin/env python3
"""v34 B Declare 普查: declare99 每支 nargs/typed/transfer/ext w12。
靜態不執行。用法 declare_census.py <decoder> <out.json>"""
import importlib.util, json, os, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v22"))
sys.path.insert(0, os.path.join(ROOT, "work_v25", "e_blind"))
import collect as C
from collect147 import plan147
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
    ext = {e["desc_off"]: e for e in r.get("ext_descriptors", [])}
    decls = []
    for d in r.get("declares", []):
        e = ext.get(d.get("desc_off")) or {}
        decls.append(dict(
            name=d.get("name"), dll=d.get("dll"),
            nargs=d.get("nargs"), nargs_source=d.get("nargs_source"),
            frame=d.get("frame_bytes"), calls=d.get("call_sites"),
            ret=d.get("return_type"), is_function=d.get("is_function"),
            typed=bool(d.get("signature_typed_complete")),
            strict=bool(d.get("signature_typed_complete_strict")),
            transfer=bool(d.get("signature_typed_complete_transfer")),
            transfer_source=d.get("transfer_source"),
            nargs_inferred=d.get("nargs_inferred_transfer"),
            arg_types=[dict(type=a.get("type"), byval=a.get("byval"),
                            grade=a.get("grade"), width=a.get("width"),
                            kinds=a.get("kinds"),
                            string_actual=a.get("string_actual"))
                       for a in d.get("arg_types", [])],
            transfer_types=[a.get("type")
                            for a in d.get("arg_types_transfer", [])],
            desc_off=d.get("desc_off"), desc_offs=d.get("desc_offs"),
            w10=e.get("w10_module_base"), w12=e.get("w12"),
            w12_guess=e.get("w12_nargs_guess")))
    return dict(name=name, rel=rel, ver=ver, declares=decls,
                ext=[dict(desc_off=e["desc_off"], w10=e["w10_module_base"],
                          w12=e["w12"], nargs=e["nargs"],
                          calls=e["call_sites"],
                          w12_guess=e["w12_nargs_guess"])
                     for e in r.get("ext_descriptors", [])])

def main():
    dec = os.path.abspath(sys.argv[1]); out = sys.argv[2]
    if not os.path.isfile(dec) or not dec.endswith(".py"):
        raise SystemExit(f"decoder not a .py file: {dec}")
    load(dec)
    items = [p for p in plan147() if p[2] in (2, 3)]
    seen = {}
    for p in items:
        seen.setdefault(p[1], p)
    items = list(seen.values())
    print("samples", len(items), flush=True)
    with Pool(4, initializer=init, initargs=(dec,)) as pool:
        rows = pool.map(one, items)
    json.dump(rows, open(out, "w", encoding="utf-8"),
              ensure_ascii=False)
    decls = [d for r in rows if "declares" in r for d in r["declares"]]
    print("declares", len(decls),
          "typed", sum(d["typed"] for d in decls),
          "errors", [r["name"] for r in rows if "error" in r])

if __name__ == "__main__":
    main()
