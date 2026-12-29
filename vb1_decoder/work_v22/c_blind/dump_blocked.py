#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""傾印被阻擋屬性串流（位元組判讀用，只靜態分析）。"""
import collections, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CODE = os.environ.get("CODE_DIR_OVERRIDE", ROOT)
sys.path.insert(0, CODE)
import vb1_decoder as D
import vb1_gui as G
RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}

def collect(s):
    exe = os.path.join(ROOT, s["exe_path"])
    rep = D.analyze(exe, os.path.join(ROOT, RT[s["vb_version"]]))
    streams = []
    orig = G._fp_parse_props
    def wrap(stream, cls, want_pos=False):
        streams.append((cls, bytes(stream)))
        return orig(stream, cls, want_pos)
    G._fp_parse_props = wrap
    try:
        G.form_preview_data(rep, exe)
    finally:
        G._fp_parse_props = orig
    seen, out = set(), []
    for cls, st in streams:
        if (cls, st) not in seen:
            seen.add((cls, st)); out.append((cls, st))
    return s["name"], out

if __name__ == "__main__":
    src = json.load(open(os.path.join(HERE, "sources.json")))["selected"]
    import multiprocessing as mp
    with mp.Pool(4) as pool:
        rows = pool.map(collect, src)
    groups = collections.defaultdict(list)
    for name, streams in rows:
        for cls, st in streams:
            props, ok, err, pos = G._fp_parse_props(st, cls, want_pos=True)
            if not ok:
                groups[(cls, err)].append((name, st.hex(), pos))
    for (cls, err), items in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        print("\n== %s | %s | n=%d samples=%s" % (cls, err, len(items),
              sorted(set(i[0] for i in items))))
        for name, hx, pos in items[:6]:
            print(" ", name, "len", len(hx)//2, "pos", pos)
            print("   ", hx)
