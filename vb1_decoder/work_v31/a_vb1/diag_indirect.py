#!/usr/bin/env python3
"""indirect 未解診斷:diag_indirect.py <decoder> <name-substr>"""
import collections, importlib.util, os, struct, sys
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
    code_segs = [x for x in ne.segments if x["index"] >= 4
                 and not (x["flags"] & 0x0100)]
    seg_data = []
    for seg in code_segs:
        code = ne.segment_bytes(seg)
        insns, desync = D._vb23_decode_segment(code, handlers, ver)
        procs = D._vb23_split_procs(insns, len(code))
        seg_data.append({"seg": seg, "code": code, "insns": insns,
                         "desync": desync, "procs": procs})
    counts = {d["seg"]["index"]: len(d["procs"]) for d in seg_data}
    seg3info = D._vb23_parse_seg3(ne, ver, counts)
    tok = D.VB23_INDIRECT_CALL_TOKENS[ver]
    imap = D._vb23_id2_indirect_map(ne, seg3info, seg_data, tok)
    seg3 = ne.segment_bytes(ne.segments[2])
    chain, seen, md = [], set(), 72
    while md != 0xFFFF and md not in seen and md + 64 <= len(seg3):
        seen.add(md)
        w = list(struct.unpack_from("<32H", seg3, md))
        if w[0] != 22 or w[21] != 0xFFFD or w[29] != 256:
            break
        chain.append((md, w)); md = w[15]
    mods = [(m, w[13]) for m, w in chain if w[13] > 0]
    seg_md, mi = {}, 0
    remain = mods[0][1] if mods else 0
    for seg in sorted(counts):
        if mi >= len(mods):
            break
        seg_md[seg] = mods[mi][0]; remain -= counts[seg]
        if remain <= 0:
            mi += 1; remain = mods[mi][1] if mi < len(mods) else 0
    blob = None
    for res in ne.resources:
        if res["type"] == "RCDATA" and res["id"] == 2:
            blob = ne.resource_bytes(res)
    templates = collections.defaultdict(list)
    for m, _w in chain:
        patb = struct.pack("<H", m); start = 0
        while blob:
            o = blob.find(patb, start)
            if o < 0 or o + 8 > len(blob):
                break
            start = o + 1
            _m, size, c, d = struct.unpack_from("<4H", blob, o)
            if size and size % 2 == 0 and size <= 16384 and c == 0 \
                    and d == 30 and o + 4 + size <= len(blob):
                templates[m].append((size, o + 4))
    print(f"== {name} VB{ver} chain={[(m,w[13],hex(w[11])) for m,w in chain]}")
    print(" seg_md", seg_md, "templates", dict(templates))
    print(" seg3info keys", list(seg3info.keys()))
    for k, v in seg3info.items():
        if isinstance(v, dict):
            print("  ", k, len(v))
    unres = collections.Counter()
    for d in seg_data:
        si = d["seg"]["index"]
        for insn in d["insns"]:
            if insn["token"] == tok and len(insn["operands"]) >= 2:
                nargs, slot = insn["operands"][0], insn["operands"][1]
                if (si, slot) not in imap:
                    unres[(si, seg_md.get(si), slot, nargs)] += 1
    print(" unresolved", unres.most_common())
    print(" resolved", sorted(imap.items()))
    ext = seg3info.get("ext_records") or {}
    proc_recs = seg3info.get("proc_records") or {}
    by_md_ext = collections.defaultdict(list)
    for off, w in ext.items():
        by_md_ext[w[10]].append((off, w))
    for m, w in chain:
        print(f" md{m} words={[hex(x) for x in w]}")
        print(f"   ext(w10=md): {[(o, x[20], x[23], hex(x[6])) for o,x in sorted(by_md_ext.get(m,[]))]}")
    # proc records fields sample
    for off, w in list(sorted(proc_recs.items()))[:5]:
        print(" proc", off, [hex(x) for x in w])
    print(" id2 len", len(blob) if blob else None,
          "seg3 len", len(seg3))
