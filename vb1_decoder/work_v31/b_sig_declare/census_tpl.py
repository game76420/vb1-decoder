#!/usr/bin/env python3
"""v31 B: heap模板參數描述子周邊word vs 已知型別普查(靜態,不執行樣本)。
用法 census_tpl.py <decoder> <out.json> [sample_rel:ver ...]"""
import collections, importlib.util, json, os, struct, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
RT = {2: "work_v6/runtime/VBRUN200.DLL", 3: "work_v6/runtime/VBRUN300.DLL"}
def load(p):
    s = importlib.util.spec_from_file_location("dec", p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
DEC = load(sys.argv[1])
SAMPLES = [x.rsplit(":", 1) for x in sys.argv[3:]] or [
    ("work_v22/c_blind/samples/GroceryManager202/extracted/GMW.EXE", "2"),
    ("work_v22/c_blind/samples/CardsMore25/extracted/CARDS.EXE", "3"),
    ("work_v22/c_blind/samples/GradeBook302/extracted/GRADEBK.EXE", "3"),
    ("work_v6/samples/vb3/bcryp/BCRYP.EXE", "3"),
    ("work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE", "3"),
    ("work_v22/c_blind/samples/FootSteps10/extracted/FOOTBALL.EXE", "2"),
]
rows, procs_out = [], []
for rel, ver in SAMPLES:
    ver = int(ver); exe = os.path.join(ROOT, rel)
    r = DEC.analyze(exe, os.path.join(ROOT, RT[ver]))
    data = open(exe, "rb").read()
    ne = DEC.NEFile(data, os.path.basename(exe))
    _f, _p, blob, _s = DEC._vb23_parse_forms(ne, ver)
    tpls = DEC._vb28_heap_templates(blob)
    for mod in r.get("modules", []):
        shared = collections.Counter()
        for pr in mod["procs"]:
            shared.update({i["operands"][0] for i in pr["instructions"]
                           if i.get("mnemonic") and "LOCAL" in i["mnemonic"]
                           and i.get("operands") and i["operands"][0] < 0x8000})
        for pr in mod["procs"]:
            sg = pr.get("signature") or {}
            words = (pr.get("descriptor") or {}).get("words") or []
            imgs = tpls.get(words[10], []) if len(words) > 10 else []
            by_frame = DEC._vb28_param_access(pr["instructions"], imgs, shared) if imgs else {}
            # operand per frame offset
            op_by_frame = {}
            for i in pr["instructions"]:
                m = i.get("mnemonic") or ""; ops = i.get("operands") or []
                if "LOCAL" not in m or not ops or ops[0] >= 0x8000 or shared.get(ops[0], 0) != 1:
                    continue
                if m in ("LOCAL_CLEANUP", "LOAD_LOCAL_VARIANT_ADDR", "STORE_LOCAL_VARIANT"):
                    continue
                op = ops[0]
                frames = [struct.unpack_from("<h", img, op - 4)[0] for img in imgs if 4 <= op <= len(img)]
                if frames and len(set(frames)) == 1 and 6 <= frames[0] <= 400 and frames[0] % 2 == 0:
                    op_by_frame.setdefault(frames[0], op)
            ev = (pr.get("event") or {}).get("event")
            params = sg.get("params", [])
            n = len(params)
            frame_bytes = (words[7] >> 8) * 2 if len(words) > 7 else None
            procs_out.append(dict(sample=os.path.basename(exe), seg=mod["segment"],
                name=pr["name"], event=ev, nparam=sg.get("nparam"), frame=frame_bytes,
                tile=bool(sg.get("param_desc_tile")), types_proven=bool(sg.get("types_proven")),
                types=[p.get("type") for p in params], proven=[bool(p.get("proven")) for p in params],
                byref=[p.get("byref") for p in params], w10=words[10] if len(words) > 10 else None,
                tpl_sizes=[len(x) for x in imgs], words=words, code_len=pr.get('code_len'), ops=sorted(op_by_frame.items()),
                all_local_ops=sorted({i["operands"][0] for i in pr["instructions"]
                    if i.get("mnemonic") and "LOCAL" in i["mnemonic"] and i.get("operands")
                    and i["operands"][0] < 0x8000 and shared.get(i["operands"][0], 0) == 1})))
            # ground truth rows: bound event or tile-proven param, accessed
            if not (ev or sg.get("param_desc_tile")):
                continue
            # slot widths from frame layout if tile/event: assume params in order,
            # frame offsets descending; accessed fr -> param index via sorted desc
            frs = sorted(op_by_frame, reverse=True)
            for fr, op in op_by_frame.items():
                # param index: position from end by slot? use tile params frame_offset if present
                idx = None
                for j, p in enumerate(params):
                    if p.get("frame_offset") == fr:
                        idx = j
                if idx is None and ev and frame_bytes == 4 * n:
                    idx = n - 1 - (fr - 6) // 4
                if idx is None or idx >= n or not params[idx].get("proven"):
                    continue
                img = imgs[0]
                around = {}
                for d in range(-16, 18, 2):
                    o = op + d
                    around[str(d)] = struct.unpack_from("<h", img, o)[0] if 0 <= o < len(img) - 1 else None
                rows.append(dict(sample=os.path.basename(exe), proc=pr["name"], event=ev,
                    idx=idx, type=params[idx]["type"], byref=params[idx].get("byref"),
                    fr=fr, op=op, mn=sorted(by_frame.get(fr, {}).get("mn", [])), nexts=sorted(by_frame.get(fr, {}).get("nexts", [])),
                    around=around, tpl_size=len(img)))
# purity of each relative word/byte vs (type,byref)
purity = {}
for d in [str(x) for x in range(-16, 18, 2)]:
    for part in ("w", "lo", "hi"):
        mp = collections.defaultdict(collections.Counter)
        for row in rows:
            v = row["around"][d]
            if v is None: continue
            key = v if part == "w" else (v & 0xFF if part == "lo" else (v >> 8) & 0xFF)
            mp[key][(row["type"], str(row["byref"]))] += 1
        tot = sum(sum(c.values()) for c in mp.values())
        pure = sum(max(c.values()) for c in mp.values())
        purity[f"{d}{part}"] = dict(keys=len(mp), tot=tot, pure=pure,
            top={str(k): {str(kk): vv for kk, vv in v.items()} for k, v in sorted(mp.items(), key=lambda kv: -sum(kv[1].values()))[:12]})
out = dict(rows=rows, purity=purity, procs=procs_out)
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
print("rows", len(rows), "procs", len(procs_out))
print("type/byref", collections.Counter((r["type"], str(r["byref"])) for r in rows))
for k, v in sorted(purity.items(), key=lambda kv: -(kv[1]["pure"] / max(1, kv[1]["tot"]))):
    print(k, v["pure"], "/", v["tot"], "keys", v["keys"])
