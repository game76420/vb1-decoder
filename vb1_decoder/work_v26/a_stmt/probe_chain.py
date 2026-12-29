#!/usr/bin/env python3
"""追 seg3 w13 chain 與模組表對照（靜態）。"""
import importlib.util, os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v24"))
sys.path.insert(0, os.path.join(ROOT, "work_v25", "e_blind"))
from quant_v25 import plan206
s = importlib.util.spec_from_file_location(
    "dec", os.path.join(HERE, "vb1_decoder.py"))
DEC = importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
plan = {p[0]: p for p in plan206()}
for name in sys.argv[1:]:
    _n, rel, ver, grp = plan[name]
    data = open(os.path.join(ROOT, rel), "rb").read()
    ne = DEC.NEFile(data, name)
    seg3 = ne.segment_bytes(ne.segments[2])
    proc_recs, ext_recs = DEC._vb23_scan_seg3_records(seg3, ver)
    rels = DEC._vb23_relocations(ne, ne.segments[2])
    tables = {x["target_seg"]: x["off"] - 38 for x in rels}
    print("\n===", name, "tables", tables)
    print("segments", [(x["index"], x["length"]) for x in ne.segments])
    allchain = set()
    for seg_idx, table in sorted(tables.items()):
        chain, cur, seen = [], table, set()
        while cur is not None and cur != 0xFFFF and cur not in seen \
                and cur + 56 <= len(seg3):
            if chain and cur in set(tables.values()):
                break
            seen.add(cur); chain.append(cur)
            cur = struct.unpack_from("<28H", seg3, cur)[13]
        cand = [c for c in chain if c not in ext_recs]
        allchain.update(cand)
        codes = [struct.unpack_from("<28H", seg3, c)[12] for c in cand]
        print(f"seg{seg_idx} table={table} chain={len(chain)} "
              f"cand={len(cand)} ext_in_chain={len(chain)-len(cand)} "
              f"code_off[:8]={codes[:8]} mono={codes == sorted(codes)} "
              f"first_desc={cand[:3]}")
    orphan = sorted(set(proc_recs) - allchain)
    print("proc_recs", len(proc_recs), "in chains", len(allchain),
          "orphan", len(orphan), [hex(x) for x in orphan[:20]])
    # orphan w10/w12 distribution
    import collections
    print("orphan w10", collections.Counter(
        proc_recs[d][10] for d in orphan).most_common(10))
    print("all w10", collections.Counter(
        w[10] for w in proc_recs.values()).most_common(10))
