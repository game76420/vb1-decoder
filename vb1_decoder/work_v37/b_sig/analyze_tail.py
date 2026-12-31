#!/usr/bin/env python3
"""未綁定事件: 控制項串流尾段 ff<count> 與事件表 count 對照。"""
import collections, importlib.util, os, struct
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
spec = importlib.util.spec_from_file_location(
    "dec", os.path.join(HERE, "vb1_decoder.py"))
DEC = importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
SAMPLES = [
    ("FootBall10", "work_v22/c_blind/samples/FootSteps10/extracted/FOOTBALL.EXE", 2,
     {3856, 3912, 4024, 4080, 5144, 5592}),
    ("CardsMore25", "work_v22/c_blind/samples/CardsMore25/extracted/CARDS.EXE", 3,
     {2456, 3968, 4024, 6208, 11264}),
    ("AMAZONS.EXE", "work_v6/samples/vb3/game-of-the-amazons/AMAZONS.EXE", 3,
     {1048}),
    ("HANGEM.EXE", "work_v6/samples/vb2/hangem/HANGEM.EXE", 2, {1672}),
]
for name, rel, ver, targets in SAMPLES:
    data = open(os.path.join(ROOT, rel), "rb").read()
    ne = DEC.NEFile(data, os.path.basename(rel))
    forms, _p, _blob, _sk = DEC._vb23_parse_forms(ne, ver)
    seg3 = ne.segment_bytes(ne.segments[2])
    proc_recs, _ext = DEC._vb23_scan_seg3_records(seg3, ver)
    desc_owner = {o: None for o in proc_recs}
    print("\n===", name, "desc_owner", len(desc_owner),
          "targets in owner", {t: t in desc_owner for t in targets})
    magic3 = b"\xff\xcc\x2b" if ver == 2 else b"\xff\xcc\x2c"
    by_id = {f["rcdata_id"]: f for f in forms}
    for res in ne.resources:
        if res["type"] != "RCDATA":
            continue
        blob = ne.resource_bytes(res)
        if blob[:3] != magic3 or len(blob) <= 3 \
                or blob[3] not in (0x00, 0x80) \
                or res["id"] not in by_id:
            continue
        form = by_id[res["id"]]
        best, anoms, _s, _a, _e = DEC._fp_parse_vb23_record_list(blob)
        for rec in best:
            if rec["index"] is None:
                continue
            tail = DEC._vb23_tail_entries(rec["stream"])
            info = DEC._fp_parse_control_stream(rec["stream"], None)
            cls = ((info["class_name"] + "（推定）")
                   if info["class_name"]
                   else DEC._vb23_classify_control(rec["stream"]))
            vals = tail[1] if tail else []
            hit = [v - 1 for v in vals if v - 1 in targets]
            evlist = DEC._vb23_event_list(ver, cls, tail[0]) \
                if tail else None
            valid = all(v == 0 or v - 1 in desc_owner for v in vals)
            if hit or (tail and tail[0] and not valid) or \
                    (tail and tail[0] and evlist is None
                     and any(vals)):
                cname = (form["controls"][rec["index"] - 1]
                         if 1 <= rec["index"] <= len(form["controls"])
                         else None)
                print(" ", form["name"], rec["index"], cname, cls,
                      "tailcnt", tail[0] if tail else None,
                      "evlist", len(evlist) if evlist else None,
                      "valid", valid, "hit", hit,
                      "vals", [v - 1 if v else 0 for v in vals])
    # 全 blob 搜尋 target+1 u16 出現位置 (尾段外?)
    for t in sorted(targets):
        pat = struct.pack("<H", t + 1)
        locs = []
        for res in ne.resources:
            if res["type"] != "RCDATA":
                continue
            blob = ne.resource_bytes(res)
            start = 0
            while True:
                k = blob.find(pat, start)
                if k < 0:
                    break
                locs.append((res["id"], k))
                start = k + 1
        print("  target", t, "u16 locs in RCDATA", locs[:20],
              "count", len(locs))
