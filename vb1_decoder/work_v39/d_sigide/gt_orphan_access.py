#!/usr/bin/env python3
"""孤兒 30 支 (quant_before incomplete np=False) 本體參數存取:
假設 frame offset 6,10,14.. 模板 word 對應 operand 存取形。"""
import collections, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(HERE, "..", "..", "work_v38", "b_sig", "census_sig34.json")))
q = json.load(open(os.path.join(HERE, "quant_before.json")))
orphans = {(p["sample"], p["name"]) for p in q["incomplete"] if not p["np"]}
print("orphans", len(orphans))
for s in data:
    for proc in s["debug"]["procs"]:
        if (s["name"], proc["label"]) not in orphans:
            continue
        w = proc["words"]; frame = (w[7] >> 8) * 2; n = frame // 4
        tpl = s["debug"]["templates"].get(str(proc["w10"])) or []
        print(s["name"], proc["label"], "frame", frame, "insns", len(proc["insns"]),
              "w4/w5/w6", w[4], w[5], w[6])
        for j in range(n):
            fr = 6 + 4 * (n - 1 - j)
            cand = {ops[0] for mn, ops, tok in proc["insns"]
                    if ops and 4 <= ops[0] < 0x8000 and (ops[0]-4)//2 < len(tpl)
                    and tpl[(ops[0]-4)//2] == fr}
            acc = [(mn, proc["insns"][i+1][0] if i+1 < len(proc["insns"]) else "")
                   for i, (mn, ops, tok) in enumerate(proc["insns"])
                   if ops and ops[0] in cand]
            print("   arg", j+1, "fr", fr, "cand", sorted(cand), acc[:8])
        print("   mn", dict(collections.Counter(mn for mn, _, _ in proc["insns"])))
