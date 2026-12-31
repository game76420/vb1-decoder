#!/usr/bin/env python3
"""v40-D GT 普查 (census_sig34.json v37 debug dump; 靜態, 不執行樣本)。
A 綁定事件 frame×形狀×事件名×w4/w5/w6hi
B 一般程序 tile 證實 (表單段 proxy) frame×形狀×w4, 分 nocall/call
C 孤兒目標本體 mnemonic 模板群 (同 seq 的綁定事件形狀分布)
D 描述子序字母序驗證 (已知名稱相鄰對)
E placeholder desc_tag 槽證實型別分布
F 孤兒形 (無事件/無呼叫/表單段/Sub) frame8/16/20 中 tile 已證實者形狀
   (模擬孤兒形狀推定規則在 GT 已知子集的假陽性)"""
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

def form_segs(s):
    return {p["seg"] for p in s["debug"]["procs"] if p.get("event")}

# A
a = collections.Counter(); a_ev = collections.Counter()
a_w4 = collections.Counter(); a_w6 = collections.Counter()
for s in data:
    for p in s["debug"]["procs"]:
        if not p.get("event"):
            continue
        fr = frame_of(p)
        if fr not in (4, 8, 12, 16, 20):
            continue
        a[(fr, shape_of(p))] += 1
        a_ev[(fr, p["event"], shape_of(p))] += 1
        a_w4[(fr, p["words"][4], shape_of(p))] += 1
        a_w6[(fr, p["words"][6] >> 8, shape_of(p))] += 1
print("A bound frame/shape:")
for k, v in sorted(a.items()):
    print(" ", k, v)
print("A bound frame/event/shape (frame>=8):")
for k, v in sorted(a_ev.items()):
    if k[0] >= 8:
        print(" ", k, v)
print("A bound frame/w4/shape:")
for k, v in sorted(a_w4.items()):
    print(" ", k, v)
out["A"] = {str(k): v for k, v in a.items()}
out["A_event"] = {str(k): v for k, v in a_ev.items()}
out["A_w4"] = {str(k): v for k, v in a_w4.items()}
out["A_w6hi"] = {str(k): v for k, v in a_w6.items()}

# B + F
b = collections.Counter(); f = collections.Counter(); f_ex = []
for s in data:
    fs = form_segs(s)
    for p in s["debug"]["procs"]:
        if p.get("event") or p["seg"] not in fs:
            continue
        fr = frame_of(p)
        if fr not in (4, 8, 16, 20):
            continue
        if not (p["sig"].get("param_desc_tile")
                and p["sig"].get("types_proven")):
            continue
        nocall = not p["sig"].get("call_nargs")
        b[(fr, p["words"][4], nocall, shape_of(p))] += 1
        if nocall and (p["words"][6] & 0xFF) == 1:
            f[(fr, p["words"][4], shape_of(p))] += 1
            if len(f_ex) < 40:
                f_ex.append((s["name"], p["label"], fr, p["words"][4],
                             shape_of(p)))
print("\nB general form-seg tile-proven frame/w4/nocall/shape:")
for k, v in sorted(b.items()):
    print(" ", k, v)
print("\nF orphan-like (nocall,Sub) tile-proven frame/w4/shape:")
for k, v in sorted(f.items()):
    print(" ", k, v)
print("F examples:", f_ex)
out["B"] = {str(k): v for k, v in b.items()}
out["F"] = {str(k): v for k, v in f.items()}
out["F_examples"] = f_ex

# C body template groups
groups = collections.defaultdict(list)
for s in data:
    for p in s["debug"]["procs"]:
        seq = tuple(mn for mn, ops, tok in p["insns"])
        h = hashlib.sha1("\n".join(seq).encode()).hexdigest()[:12]
        groups[h].append((s["name"], p))
targets = [("CardsMore25", "Bizcard_Proc61"),
           ("CardsMore25", "Bizcard_Proc138"),
           ("CardsMore25", "Editorform_Proc0"),
           ("FootBall10", "MainWindow_Proc15"),
           ("FootBall10", "MainWindow_Proc38"),
           ("FootBall10", "MainWindow_Proc46")]
c_out = {}
for sname, label in targets:
    s = [x for x in data if x["name"] == sname][0]
    p = [x for x in s["debug"]["procs"] if x["label"] == label][0]
    seq = tuple(mn for mn, ops, tok in p["insns"])
    h = hashlib.sha1("\n".join(seq).encode()).hexdigest()[:12]
    g = groups[h]
    ev = collections.Counter((q.get("event"), frame_of(q), shape_of(q))
                             for _, q in g if q.get("event"))
    allf = collections.Counter((frame_of(q), bool(q.get("event")))
                               for _, q in g)
    print(f"\nC {sname} {label} frame={frame_of(p)} insns={len(seq)} "
          f"template group n={len(g)}")
    print("  group frame/event:", dict(allf))
    print("  bound in group:", dict(ev))
    print("  members:", [(n, q["label"]) for n, q in g][:30])
    c_out[label] = dict(n=len(g), bound={str(k): v for k, v in ev.items()},
                        frame_event={str(k): v for k, v in allf.items()})
out["C"] = c_out

# D alphabetical order check: adjacent known-name pairs within seg
tot = ok = 0; bad = []
for s in data:
    by_seg = collections.defaultdict(list)
    for p in s["debug"]["procs"]:
        by_seg[p["seg"]].append(p)
    for seg, ps in by_seg.items():
        ps.sort(key=lambda q: q["idx"])
        prev = None
        for p in ps:
            name = p["label"]
            known = not name.rsplit("_Proc", 1)[-1].isdigit() \
                if "_Proc" in name else True
            if known and prev is not None:
                tot += 1
                if prev.lower() <= name.lower():
                    ok += 1
                elif len(bad) < 20:
                    bad.append((s["name"], seg, prev, name))
            if known:
                prev = name
print(f"\nD alphabetical adjacent known pairs: {ok}/{tot}")
print("  violations sample:", bad)
out["D"] = dict(ok=ok, total=tot, violations=bad)

# E placeholder slots
e = collections.Counter(); e_ex = []
for s in data:
    for p in s["debug"]["procs"]:
        for j, prm in enumerate(p["params"]):
            if prm.get("desc_tag") == "placeholder":
                e[(prm.get("type"), prm.get("byref"),
                   bool(prm.get("proven")))] += 1
                if len(e_ex) < 30:
                    e_ex.append((s["name"], p["label"], j + 1,
                                 prm.get("type"), prm.get("byref"),
                                 prm.get("proven")))
print("\nE placeholder slots (type,byref,proven):", dict(e))
print("E examples:", e_ex)
out["E"] = {str(k): v for k, v in e.items()}
out["E_examples"] = e_ex

json.dump(out, open(os.path.join(HERE, "gt_census_v40.json"), "w"),
          ensure_ascii=False, indent=1, default=str)
print("\nwritten gt_census_v40.json")
