#!/usr/bin/env python3
import collections, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vb1_decoder as D
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RT = os.path.join(ROOT, "work_v38/personal_src/runtime/VB40016.DLL")
from quantify import SAMPLES as OLD11
src = json.load(open(os.path.join(ROOT, "work_v40/f_blind/sources.json")))
BLIND6 = [(s["name"], s["exe_path"]) for s in src["selected"] if s["vb_version"] == 4]
TARGETS = [int(x, 16) for x in sys.argv[1:]]
rt = D._Vb4RuntimeInfo(open(RT, "rb").read())
for tok in TARGETS:
    print(f"\n### 0x{tok:04x} sem={D._vb4_semantic(tok)} info={rt.token_info(tok)}")
    shown = 0; total = 0; prevc = collections.Counter(); nextc = collections.Counter()
    for name, rel in OLD11 + BLIND6:
        p = rel if os.path.isabs(rel) else os.path.join(ROOT, rel)
        data = open(p, "rb").read(); ne = D.NEFile(data, name)
        procs, unres, segs = D._vb4_find_procs(ne)
        for proc in procs:
            toks = D._vb4_decode_proc(segs[proc["segment"]], proc["start"], proc["end"], rt)
            if not toks: continue
            for i, t in enumerate(toks):
                if t["token"] != tok: continue
                total += 1
                if i: prevc[toks[i-1]["token"]] += 1
                if i+1 < len(toks): nextc[toks[i+1]["token"]] += 1
                if shown < 4:
                    shown += 1
                    lo = max(0, i-8); hi = min(len(toks), i+6)
                    seq = []
                    for u in toks[lo:hi]:
                        sem = D._vb4_semantic(u["token"])
                        mark = "*" if u is t else ""
                        seq.append(f"{mark}{u['token']:04x}({sem[0] if sem else '?'}{[hex(o) for o in u['operands']]})")
                    print(f"  {name} seg{proc['segment']}@{t['pos']:#x}: " + " ".join(seq))
    print(f"  total(thunk no-chains)={total} prev={[(hex(k),v) for k,v in prevc.most_common(6)]} next={[(hex(k),v) for k,v in nextc.most_common(6)]}")
