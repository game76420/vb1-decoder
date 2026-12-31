#!/usr/bin/env python3
"""v40-D: 綁定事件 frame16/20 存取形判別 + 模板同一性規則 GT 模擬。
存取: 參數 frame offset 經 template word 對映 insns operand (同 v39 法)。
模板規則模擬: 對每個已知形狀程序 (綁定或 tile 證實), 以同樣本其他
綁定事件同 mnemonic seq+同 frame 形狀推定, 計對/錯 (leave-one-out)。"""
import collections, hashlib, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
data = json.load(open(os.path.join(ROOT, "work_v38", "b_sig",
                                   "census_sig34.json")))
out = {}

def frame_of(p):
    w = p["words"]
    return (w[7] >> 8) * 2 if len(w) > 7 else None

def shape_of(p):
    return tuple(x.get("type") for x in p["params"])

def accessed_args(s, p):
    """回傳有存取的參數位置集合 (0-based)。"""
    tpl = s["debug"]["templates"].get(str(p["w10"])) or []
    res = set()
    for j, prm in enumerate(p["params"]):
        fr = prm.get("frame_offset")
        if fr is None:
            # frame=4*nparam 時依序推 frame offset
            n = len(p["params"])
            if frame_of(p) == 4 * n and n:
                fr = 6 + 4 * (n - 1 - j)
            else:
                continue
        cand = {ops[0] for mn, ops, tok in p["insns"]
                if ops and 4 <= ops[0] < 0x8000
                and (ops[0] - 4) // 2 < len(tpl)
                and tpl[(ops[0] - 4) // 2] == fr}
        if any(ops and ops[0] in cand for mn, ops, tok in p["insns"]):
            res.add(j)
    return frozenset(res)

# A frame16/20 bound: w4 x accessed-pattern x shape
a = collections.Counter(); a_ex = collections.defaultdict(list)
for s in data:
    for p in s["debug"]["procs"]:
        if not p.get("event") or frame_of(p) not in (16, 20):
            continue
        acc = accessed_args(s, p)
        key = (frame_of(p), p["words"][4], tuple(sorted(acc)), shape_of(p))
        a[key] += 1
        if len(a_ex[key]) < 3:
            a_ex[key].append((s["name"], p["label"], p["event"]))
print("A bound frame/w4/accessed/shape:")
for k, v in sorted(a.items()):
    print(" ", k, v, a_ex[k])
out["A"] = {str(k): v for k, v in a.items()}

# A2 summary: no-access / arg1-only
for fr in (16, 20):
    for pat in (frozenset(), frozenset({0})):
        c = collections.Counter()
        for s in data:
            for p in s["debug"]["procs"]:
                if p.get("event") and frame_of(p) == fr \
                        and accessed_args(s, p) == pat:
                    c[(p["words"][4], shape_of(p))] += 1
        print(f"A2 frame{fr} accessed={sorted(pat)}:", dict(c))
        out[f"A2_{fr}_{sorted(pat)}"] = {str(k): v for k, v in c.items()}

# B template rule LOO simulation
# known-shape procs: bound event, or tile+types_proven general
sim = collections.Counter(); sim_wrong = []
for s in data:
    procs = s["debug"]["procs"]
    def tpl_key(p):
        seq = tuple(mn for mn, ops, tok in p["insns"])
        return (hashlib.sha1("\n".join(seq).encode()).hexdigest(),
                frame_of(p), len(seq))
    bound_by_key = collections.defaultdict(list)
    for p in procs:
        if p.get("event"):
            bound_by_key[tpl_key(p)].append(p)
    for p in procs:
        known = bool(p.get("event")) or (
            p["sig"].get("param_desc_tile")
            and p["sig"].get("types_proven") and p["params"])
        if not known or not p["params"]:
            continue
        if frame_of(p) != 4 * len(p["params"]):
            continue
        key = tpl_key(p)
        if key[2] < 6:
            continue
        others = [q for q in bound_by_key.get(key, []) if q is not p]
        shapes = {shape_of(q) for q in others}
        if len(others) >= 2 and len(shapes) == 1:
            pred = next(iter(shapes))
            if pred == shape_of(p):
                sim["correct"] += 1
            else:
                sim["wrong"] += 1
                if len(sim_wrong) < 20:
                    sim_wrong.append((s["name"], p["label"], p.get("event"),
                                      shape_of(p), pred, len(others)))
        elif others:
            sim["ambiguous_or_single"] += 1
        else:
            sim["no_template"] += 1
print("\nB template LOO sim (>=2 bound same template+frame, unique shape):",
      dict(sim))
print("B wrong:", sim_wrong)
out["B_sim"] = dict(sim); out["B_wrong"] = sim_wrong

# B2 threshold >=1
sim1 = collections.Counter()
for s in data:
    procs = s["debug"]["procs"]
    def tpl_key(p):
        seq = tuple(mn for mn, ops, tok in p["insns"])
        return (hashlib.sha1("\n".join(seq).encode()).hexdigest(),
                frame_of(p), len(seq))
    bound_by_key = collections.defaultdict(list)
    for p in procs:
        if p.get("event"):
            bound_by_key[tpl_key(p)].append(p)
    for p in procs:
        known = bool(p.get("event")) or (
            p["sig"].get("param_desc_tile")
            and p["sig"].get("types_proven") and p["params"])
        if not known or not p["params"] \
                or frame_of(p) != 4 * len(p["params"]):
            continue
        key = tpl_key(p)
        if key[2] < 6:
            continue
        others = [q for q in bound_by_key.get(key, []) if q is not p]
        shapes = {shape_of(q) for q in others}
        if others and len(shapes) == 1:
            sim1["correct" if next(iter(shapes)) == shape_of(p)
                 else "wrong"] += 1
print("B2 template LOO sim (>=1):", dict(sim1))
out["B2_sim"] = dict(sim1)

# C desc_tag distribution
c = collections.Counter()
for s in data:
    for p in s["debug"]["procs"]:
        for prm in p["params"]:
            if prm.get("desc_tag"):
                c[(prm["desc_tag"], prm.get("type"),
                   bool(prm.get("proven")))] += 1
print("\nC desc_tag/type/proven:", dict(c))
out["C_desc_tag"] = {str(k): v for k, v in c.items()}

json.dump(out, open(os.path.join(HERE, "gt_access_v40.json"), "w"),
          ensure_ascii=False, indent=1, default=str)
print("written gt_access_v40.json")
