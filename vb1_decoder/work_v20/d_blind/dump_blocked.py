#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""印出被阻擋串流範例（位元組判讀用）。"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from solve_props_v20 import collect  # noqa: E402
import vb1_gui as G  # noqa: E402

if __name__ == "__main__":
    src = {s["name"]: s for s in
           json.load(open(os.path.join(HERE, "sources.json")))["selected"]}
    names = sys.argv[1:]
    import multiprocessing as mp
    with mp.Pool(4) as pool:
        results = pool.map(collect, [src[n] for n in names])
    for name, rows in zip(names, results):
        print("\n==", name)
        shown = set()
        for cls, hx, nm, ver in rows:
            b = bytes.fromhex(hx)
            _p, ok, err, _pos = G._fp_parse_props(b, cls, want_pos=True)
            if not ok and (cls, err) not in shown:
                shown.add((cls, err))
                print(cls, len(b), err)
                print(" ", b[:170].hex(" "))
                if len(b) > 170:
                    print("  mid", b[380:470].hex(" "))
                    print("  tail", b[-70:].hex(" "))
