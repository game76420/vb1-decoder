#!/usr/bin/env python3
"""v32 B 普查: sig34 未完整分類 + ground truth 存取上下文 + 呼叫端序列。
樣本/runtime 只靜態分析不執行。用法 census_v32.py <decoder> <out.json>"""
import collections, importlib.util, json, os, struct, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v22"))
sys.path.insert(0, os.path.join(ROOT, "work_v25", "e_blind"))
import collect as C
from quant_v25 import plan206
DEC = None
def load(p):
    s = importlib.util.spec_from_file_location("dec_mod", p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def init(dec):
    global DEC; DEC = load(dec)

def frame_of(imgs, op):
    frames = [struct.unpack_from("<h", img, op - 4)[0]
              for img in imgs if 4 <= op <= len(img)]
    if frames and len(set(frames)) == 1:
        return frames[0]
    return None

def one(item):
    name, rel, ver, grp = item
    exe = os.path.join(ROOT, rel)
    try:
        r = DEC.analyze(exe, os.path.join(ROOT, C.RT[ver]))
    except Exception as e:
        return dict(name=name, error=repr(e))
    data = open(exe, "rb").read()
    ne = DEC.NEFile(data, os.path.basename(exe))
    try:
        _f, _p, blob, _s = DEC._vb23_parse_forms(ne, ver)
    except Exception:
        blob = b""
    tpls = DEC._vb28_heap_templates(blob)
    # caller sequences: desc -> list of mnemonic seq since BOS (last 40)
    caller_seq = {}
    # need desc mapping: proc desc_off known; direct call operands[1]=desc_off
    for mod in r.get("modules", []):
        for pr in mod.get("procs", []):
            ins = pr.get("instructions", [])
            for i, insn in enumerate(ins):
                if insn.get("token") in DEC.VB23_DIRECT_CALL_TOKENS[ver] \
                        and len(insn.get("operands") or []) >= 2 \
                        and insn["operands"][0] > 0:
                    seq = []
                    for j in range(i - 1, max(-1, i - 80), -1):
                        m = ins[j].get("mnemonic") or ""
                        if m.startswith("BOS"):
                            break
                        seq.append(m)
                    seq.reverse()
                    caller_seq.setdefault(insn["operands"][1], []).append(
                        dict(nargs=insn["operands"][0], seq=seq,
                             caller=pr.get("name")))
    out = []
    for mod in r.get("modules", []):
        shared = collections.Counter()
        for pr in mod.get("procs", []):
            shared.update({i["operands"][0] for i in pr.get("instructions", [])
                           if i.get("mnemonic") and "LOCAL" in i["mnemonic"]
                           and i.get("operands") and i["operands"][0] < 0x8000})
        for pr in mod.get("procs", []):
            sg = pr.get("signature") or {}
            words = (pr.get("descriptor") or {}).get("words") or []
            imgs = tpls.get(words[10], []) if len(words) > 10 else []
            ins = pr.get("instructions", [])
            by_frame = DEC._vb28_param_access(ins, imgs, shared) if imgs else {}
            # all local accesses incl excluded/shared, mapped to frame
            all_acc = collections.defaultdict(list)
            for i, insn in enumerate(ins):
                m = insn.get("mnemonic") or ""
                ops = insn.get("operands") or []
                if "LOCAL" not in m or not ops or ops[0] >= 0x8000 or not imgs:
                    continue
                fr = frame_of(imgs, ops[0])
                if fr is None or not (6 <= fr <= 400 and fr % 2 == 0):
                    continue
                ctx = [ins[k].get("mnemonic") or "" if 0 <= k < len(ins) else ""
                       for k in range(i - 2, i + 5)]
                all_acc[fr].append(dict(mn=m, shared=shared.get(ops[0], 0),
                                        ctx=ctx,
                                        ops_next=[ins[k].get("operands")
                                                  for k in range(i + 1, min(len(ins), i + 4))]))
            ev = (pr.get("event") or {}).get("event")
            full = bool(sg.get("kind_proven") and sg.get("nparam_proven")
                        and sg.get("types_proven")
                        and (sg.get("kind") == "Sub" or sg.get("return_type")))
            desc = pr.get("desc")
            out.append(dict(
                sample=name, ver=ver, mod=mod.get("name"), name=pr.get("name"),
                event=ev, full=full, kind=sg.get("kind"), ret=sg.get("return_type"),
                nparam=sg.get("nparam"), kp=bool(sg.get("kind_proven")),
                np=bool(sg.get("nparam_proven")), tp=bool(sg.get("types_proven")),
                tile=bool(sg.get("param_desc_tile")),
                frame=(words[7] >> 8) * 2 if len(words) > 7 else None,
                words=words, tpl_n=len(imgs), tpl_sizes=[len(x) for x in imgs],
                types=[p.get("type") for p in sg.get("params", [])],
                byref=[p.get("byref") for p in sg.get("params", [])],
                proven=[bool(p.get("proven")) for p in sg.get("params", [])],
                frame_offsets=[p.get("frame_offset") for p in sg.get("params", [])],
                call_nargs=sg.get("call_nargs"),
                ci=bool(sg.get("complete_inferred")),
                cci=bool(sg.get("complete_caller_inferred")),
                cesi=bool(sg.get("complete_event_shape_inferred")),
                by_frame={str(fr): dict(mn=sorted(v["mn"]), nexts=sorted(v["nexts"]))
                          for fr, v in sorted(by_frame.items())},
                all_acc={str(fr): v for fr, v in sorted(all_acc.items())},
                caller_seq=caller_seq.get(desc, []) if desc else [],
                code_len=pr.get("code_len"), ntok=len(ins)))
    return dict(name=name, rel=rel, ver=ver, procs=out)

def main():
    dec = os.path.abspath(sys.argv[1]); out = sys.argv[2]
    items = [p for p in plan206() if p[3] in ("main31", "v22blind21") and p[2] in (2, 3)]
    # dedupe by rel keep first
    seen = {}
    for p in items:
        seen.setdefault(p[1], p)
    items = list(seen.values())
    print("samples", len(items), flush=True)
    with Pool(4, initializer=init, initargs=(dec,)) as pool:
        rows = pool.map(one, items)
    json.dump(rows, open(out, "w", encoding="utf-8"), ensure_ascii=False)
    procs = [p for r in rows if "procs" in r for p in r["procs"]]
    inc = [p for p in procs if not p["full"]]
    print("procs", len(procs), "inc", len(inc),
          "errors", [r["name"] for r in rows if "error" in r])
    # tile failure reasons for inc non-tile
    reasons = collections.Counter()
    for p in inc:
        if p["tile"]:
            reasons["tile_partial"] += 1; continue
        frs = sorted(int(x) for x in p["by_frame"])
        if not frs:
            reasons["no_access"] += 1
        elif frs[0] != 6:
            reasons[f"min_frame_{frs[0]}"] += 1
        else:
            reasons["slot_mismatch_or_gap"] += 1
    print("reasons", reasons.most_common())
    # unclassified mn sets in tile partial
    mnsets = collections.Counter()
    for p in inc:
        if not p["tile"]:
            continue
        for j, (t, prov) in enumerate(zip(p["types"], p["proven"])):
            if prov:
                continue
            fr = p["frame_offsets"][j]
            mnsets[tuple(p["by_frame"].get(str(fr), {}).get("mn", []))] += 1
    print("tile unclassified mn", mnsets.most_common(20))
if __name__ == "__main__":
    main()
