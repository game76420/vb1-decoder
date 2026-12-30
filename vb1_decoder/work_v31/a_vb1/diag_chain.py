#!/usr/bin/env python3
"""模組鏈斷點診斷:diag_chain.py <name>..."""
import importlib.util, os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v30"))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v24"))
import collect as C
from quant_v30 import plan311
s = importlib.util.spec_from_file_location(
    "dec", os.path.join(HERE, "pkg_after_decoder.py"))
D = importlib.util.module_from_spec(s); s.loader.exec_module(D)
pats = [x.lower() for x in sys.argv[1:]]
for name, rel, ver, grp in plan311():
    if ver not in (2, 3) or not any(p in name.lower() for p in pats):
        continue
    data = open(os.path.join(ROOT, rel), "rb").read()
    ne = D.NEFile(data, os.path.basename(rel))
    handlers, _, _ = D._load_runtime(os.path.join(ROOT, C.RT[ver]), ver)
    counts = {}
    for seg in ne.segments:
        if seg["index"] >= 4 and not (seg["flags"] & 0x0100):
            code = ne.segment_bytes(seg)
            insns, _ = D._vb23_decode_segment(code, handlers, ver)
            counts[seg["index"]] = len(D._vb23_split_procs(insns, len(code)))
    seg3 = ne.segment_bytes(ne.segments[2]) if len(ne.segments) >= 3 else b""
    chain, seen, md = [], set(), 72
    while md != 0xFFFF and md not in seen and md + 64 <= len(seg3):
        seen.add(md)
        w = list(struct.unpack_from("<32H", seg3, md))
        chain.append((md, w))
        if w[0] != 22 or w[21] != 0xFFFD or w[29] != 256:
            break
        md = w[15]
    print(name, "VB", ver, "seg procs", counts)
    print(" chain", [(m, w[13], w[15], w[29]) for m, w in chain])
    extra = []
    for off in range(0, len(seg3) - 64, 2):
        w = struct.unpack_from("<32H", seg3, off)
        if w[0] == 22 and w[21] == 0xFFFD and off not in seen:
            extra.append((off, w[13], w[15], w[29]))
    print(" extra w0/w21 module-like", extra[:20])
