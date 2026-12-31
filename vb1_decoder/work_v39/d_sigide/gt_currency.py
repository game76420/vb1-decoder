#!/usr/bin/env python3
import collections, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(HERE, "..", "..", "work_v38", "b_sig", "census_sig34.json")))

def slot_accesses(sample, proc):
    tpl = sample["debug"]["templates"].get(str(proc["w10"])) or []
    insns = proc["insns"]; res = {}
    for j, p in enumerate(proc["params"]):
        fr = p.get("frame_offset")
        if fr is None: continue
        cand = {ops[0] for mn, ops, tok in insns
                if ops and 4 <= ops[0] < 0x8000 and (ops[0]-4)//2 < len(tpl)
                and tpl[(ops[0]-4)//2] == fr}
        acc = []
        for i, (mn, ops, tok) in enumerate(insns):
            if ops and ops[0] in cand:
                nxt = [insns[k][0] if k < len(insns) else "" for k in (i+1, i+2)]
                acc.append((mn, nxt[0], nxt[1], ops[0], len(cand)))
        res[j] = acc
    return res

for typ in ("Currency", "Long", "Double", "Variant"):
    c = collections.Counter(); ex = []; n = 0
    for s in data:
        for proc in s["debug"]["procs"]:
            if not proc["sig"].get("param_desc_tile"): continue
            accs = slot_accesses(s, proc)
            for j, p in enumerate(proc["params"]):
                if p.get("proven") and p.get("type") == typ:
                    n += 1
                    for h in accs.get(j, []):
                        c[(p.get("byref"), p.get("slot"), h[0], h[1])] += 1
                    if accs.get(j) and len(ex) < 8:
                        ex.append((s["name"], proc["label"], j+1, p.get("byref"),
                                   p.get("slot"), p.get("desc_tag"),
                                   [h[:3] for h in accs[j]]))
    print(typ, "proven slots", n, c.most_common(20))
    for e in ex: print(" ", e)

# AMAZONS Variant ByRef desc_tag vs Spades Proc19 placeholder; Integer ByRef tags
for typ in ("Variant", "Integer"):
    c = collections.Counter()
    for s in data:
        for proc in s["debug"]["procs"]:
            for p in proc["params"]:
                if p.get("proven") and p.get("type") == typ:
                    c[(p.get("byref"), p.get("desc_tag"), p.get("slot"))] += 1
    print(typ, "tags", c.most_common(20))
