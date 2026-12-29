#!/usr/bin/env python3
"""探查 call_unresolved desc 在 seg3 記錄/模組表的位置（靜態）。"""
import collections, importlib.util, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v24"))
sys.path.insert(0, os.path.join(ROOT, "work_v25", "e_blind"))
import collect as C
from quant_v25 import plan206
s = importlib.util.spec_from_file_location(
    "dec", os.path.join(HERE, "vb1_decoder.py"))
DEC = importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
plan = {p[0]: p for p in plan206()}
for name in sys.argv[1:]:
    _n, rel, ver, grp = plan[name]
    r = DEC.analyze(os.path.join(ROOT, rel),
                    os.path.join(ROOT, C.RT[ver]))
    print("\n===", name, "VB", ver, r["totals"].get("pseudo_restored"),
          "/", r["totals"].get("pseudo_statements"))
    # call desc freq from instructions
    descs = collections.Counter()
    for mod in r.get("modules", []):
        for pr in mod.get("procs", []):
            for i in pr.get("instructions", []):
                if i["token"] in DEC.VB23_DIRECT_CALL_TOKENS[ver] \
                        and len(i["operands"]) >= 2:
                    descs[i["operands"][1]] += 1
    known = set()
    for mod in r.get("modules", []):
        for pr in mod.get("procs", []):
            if pr.get("desc") is not None:
                known.add(pr["desc"])
    print("call descs", len(descs), "known proc descs", len(known))
    print("unresolved descs", [(hex(d), c) for d, c in descs.most_common()
                               if d not in known][:20])
    print("modules", [(m.get("seg"), len(m.get("procs", [])),
                       [pr.get("desc") for pr in m.get("procs", [])][:3])
                      for m in r.get("modules", [])][:30])
    # seg3 raw scan
    data = open(os.path.join(ROOT, rel), "rb").read()
    ne = DEC.NEFile(data, name)
    seg3 = ne.segment_bytes(ne.segments[2]) if len(ne.segments) >= 3 else b""
    proc_recs, ext_recs = DEC._vb23_scan_seg3_records(seg3, ver)
    print("seg3 len", len(seg3), "proc_recs", len(proc_recs),
          "ext_recs", len(ext_recs))
    for d, c in descs.most_common():
        if d not in known:
            print(f" desc {d:#x} calls={c} in_proc_recs={d in proc_recs} "
                  f"in_ext={d in ext_recs} "
                  f"words={proc_recs.get(d) or ext_recs.get(d)}")
    # relocations to seg3: module tables
    if len(ne.segments) >= 3:
        rel = DEC._vb23_relocations(ne, ne.segments[2])
        print("seg3 relocs", [(x["target_seg"], x["off"] - 38)
                              for x in rel])
