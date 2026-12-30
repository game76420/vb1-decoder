#!/usr/bin/env python3
"""call_indirect 診斷：chain/templates/votes 逐段印出。只靜態分析。"""
import collections, importlib.util, json, os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
import collect as C
s = importlib.util.spec_from_file_location(
    "dec", os.path.join(ROOT, "vb1_decoder.py"))
D = importlib.util.module_from_spec(s); s.loader.exec_module(D)

def diag(name, rel, ver):
    print(f"\n===== {name} VB{ver} {rel}")
    data = open(os.path.join(ROOT, rel), "rb").read()
    ne = D.NEFile(data)
    rt = open(os.path.join(ROOT, C.RT[ver]), "rb").read()
    handler = D.Vb23Handler(rt, ver)
    code_segs = [x for x in ne.segments if x["index"] >= 4
                 and not (x["flags"] & 0x0100)]
    seg_data = []
    for seg in code_segs:
        code = ne.segment_bytes(seg)
        insns, desync = D._vb23_decode_segment(code, handler, ver)
        procs = D._vb23_split_procs(insns, len(code))
        seg_data.append({"seg": seg, "code": code, "insns": insns,
                         "desync": desync, "procs": procs})
    counts = {d["seg"]["index"]: len(d["procs"]) for d in seg_data}
    seg3info = D._vb23_parse_seg3(ne, ver, counts)
    imap = D._vb23_id2_indirect_map(
        ne, seg3info, seg_data, D.VB23_INDIRECT_CALL_TOKENS[ver])
    print("segs", counts, "imap", imap)
    print("proc_recs", len(seg3info["proc_records"]),
          "ext_recs", len(seg3info["ext_records"]))
    # chain replicate
    blob = None
    for res in ne.resources:
        if res["type"] == "RCDATA" and res["id"] == 2:
            blob = ne.resource_bytes(res); break
    print("id2 blob", len(blob) if blob else None)
    seg3 = ne.segment_bytes(ne.segments[2])
    print("seg3 len", len(seg3), "nsegs", len(ne.segments),
          [(x["index"], x["length"], hex(x["flags"])) for x in ne.segments])
    md = 72
    if len(seg3) >= 200:
        gw = struct.unpack_from("<32H", seg3, 136)
        print("global desc w0,w13,w15,w21,w29", gw[0], gw[13], gw[15],
              gw[21], gw[29])
        if gw[0] == 22 and gw[15] not in (0, 0xFFFF) and gw[15] + 64 <= len(seg3):
            md = gw[15]
    chain, seen = [], set()
    while md != 0xFFFF and md not in seen and md + 64 <= len(seg3):
        seen.add(md)
        w = list(struct.unpack_from("<32H", seg3, md))
        print(f" md={md} w0={w[0]} w13={w[13]} w15={w[15]} w21={w[21]:#x} w29={w[29]}")
        if w[0] != 22 or w[21] != 0xFFFD or w[29] not in (256, 4352):
            print("  chain break"); break
        chain.append((md, w)); md = w[15]
    # templates per md (loose: any d)
    if blob:
        for m, w in chain:
            pat = struct.pack("<H", m); start = 0; cands = []
            while True:
                o = blob.find(pat, start)
                if o < 0 or o + 8 > len(blob): break
                start = o + 1
                _m, size, c, d = struct.unpack_from("<4H", blob, o)
                if size and size % 2 == 0 and size <= 16384 and c == 0 \
                        and o + 4 + size <= len(blob):
                    cands.append((o, size, d))
            print(f" templates md={m}: {cands[:20]} total {len(cands)}")
    # indirect call sites
    itoks = D.VB23_INDIRECT_CALL_TOKENS[ver]
    for d in seg_data:
        sites = collections.Counter()
        for insn in d["insns"]:
            if insn["token"] in itoks and len(insn["operands"]) >= 2:
                sites[tuple(insn["operands"])] += 1
        if sites:
            print(f" seg{d['seg']['index']} indirect sites {dict(sites)}")
    # for each unresolved slot, scan ALL templates (any md) values
    known = set(seg3info["proc_records"]) | set(seg3info["ext_records"])
    if blob:
        # all template-like records in blob
        recs = []
        for m, w in chain:
            pat = struct.pack("<H", m); start = 0
            while True:
                o = blob.find(pat, start)
                if o < 0 or o + 8 > len(blob): break
                start = o + 1
                _m, size, c, dd = struct.unpack_from("<4H", blob, o)
                if size and size % 2 == 0 and size <= 16384 and c == 0 \
                        and o + 4 + size <= len(blob):
                    recs.append((m, size, o + 4, dd))
        slots = set()
        for d in seg_data:
            for insn in d["insns"]:
                if insn["token"] in itoks and len(insn["operands"]) >= 2:
                    slots.add((d["seg"]["index"], insn["operands"][1]))
        for seg_idx, slot in sorted(slots):
            vals = []
            for m, size, doff, dd in recs:
                if slot + 2 <= size:
                    v = struct.unpack_from("<H", blob, doff + slot)[0]
                    vals.append((m, size, dd, v, (v & ~7) in known if v else False))
            print(f" slot seg{seg_idx}@{slot}: {vals}")

if __name__ == "__main__":
    q = json.load(open(os.path.join(ROOT, "work_v33", "quant_v33.json")))
    want = sys.argv[1].split(",")
    for s_ in q["samples"]:
        if s_["name"] in want:
            diag(s_["name"], s_["rel"], s_["ver"])
