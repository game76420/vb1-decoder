#!/usr/bin/env python3
"""CALL_PROC_C 全 token 普查(單樣本或 ALL VB23 前 N 支)。"""
import collections, importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v30"))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v24"))
import collect as C
from quant_v30 import plan311
s = importlib.util.spec_from_file_location("dec", os.path.abspath(sys.argv[1]))
D = importlib.util.module_from_spec(s); s.loader.exec_module(D)
pat = sys.argv[2].lower()
for name, rel, ver, grp in plan311():
    if pat not in name.lower() or ver not in (2, 3):
        continue
    exe = os.path.join(ROOT, rel); rt = os.path.join(ROOT, C.RT[ver])
    data = open(exe, "rb").read()
    ne = D.NEFile(data, os.path.basename(exe))
    handlers, _ri, _rw = D._load_runtime(rt, ver)
    seg_data = []
    for seg in [x for x in ne.segments if x["index"] >= 4
                and not (x["flags"] & 0x0100)]:
        code = ne.segment_bytes(seg)
        insns, desync = D._vb23_decode_segment(code, handlers, ver)
        seg_data.append({"seg": seg, "code": code, "insns": insns,
                         "desync": desync,
                         "procs": D._vb23_split_procs(insns, len(code))})
    counts = {d["seg"]["index"]: len(d["procs"]) for d in seg_data}
    seg3info = D._vb23_parse_seg3(ne, ver, counts)
    tok = D.VB23_INDIRECT_CALL_TOKENS[ver]
    imap = D._vb23_id2_indirect_map(ne, seg3info, seg_data, tok)
    cnt = collections.Counter(); slots = collections.Counter()
    for d in seg_data:
        si = d["seg"]["index"]
        for insn in d["insns"]:
            if insn["mnemonic"] == "CALL_PROC_C":
                ops = insn["operands"]
                res = (si, ops[1]) in imap if len(ops) >= 2 else False
                cnt[(hex(insn["token"]), len(ops), res)] += 1
                if not res and len(ops) >= 2:
                    slots[(hex(insn["token"]), si, ops[0], ops[1])] += 1
    print(name, "VB", ver, dict(cnt))
    print(" unres slots", slots.most_common(40))
