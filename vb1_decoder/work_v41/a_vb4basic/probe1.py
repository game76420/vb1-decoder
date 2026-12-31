#!/usr/bin/env python3
"""v41 A 探針：非證實 token 頻率/BOS 阻擋/分支型態/屬性未命名（靜態分析）。"""
import collections, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vb1_decoder as D
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RT = os.path.join(ROOT, "work_v38/personal_src/runtime/VB40016.DLL")
from quantify import SAMPLES as OLD11
src = json.load(open(os.path.join(ROOT, "work_v40/f_blind/sources.json")))
BLIND6 = [(s["name"], s["exe_path"]) for s in src["selected"] if s["vb_version"] == 4]

captured = []  # items per proc render
orig_structure = D._vb4_structure
def cap_structure(items):
    captured.append([dict(it) for it in items])
    return orig_structure(items)
D._vb4_structure = cap_structure

def run(samples, tag):
    global captured
    tok_freq = collections.Counter(); tok_wrap = collections.Counter()
    sole = collections.Counter(); blocker = collections.Counter()
    seg_all_proven = seg_total = 0
    props_unnamed = collections.Counter(); props_named_c = collections.Counter()
    branch = collections.Counter(); item_kind = collections.Counter()
    goto_class = collections.Counter(); if_class = collections.Counter()
    for name, rel in samples:
        p = rel if os.path.isabs(rel) else os.path.join(ROOT, rel)
        captured = []
        rep = D.analyze(p, RT)
        # props
        for form in rep.get("forms", []):
            streams = [(form.get("appearance") or {}, "Form")] + [
                (c.get("appearance") or {}, c["class_guess"])
                for c in form["control_records"]]
            for app, cls in streams:
                for pid, val in (app.get("props") or {}).items():
                    if D._vb4_prop_name(cls, int(pid)):
                        props_named_c[(cls, int(pid))] += 1
                    else:
                        props_unnamed[(cls, int(pid))] += 1
        # items classification
        for items in captured:
            label_idx = {}; refs = collections.Counter()
            for i, it in enumerate(items):
                item_kind[it["kind"]] += 1
                if it["kind"] == "label":
                    label_idx[it["pos"]] = i
                if it.get("target") is not None and it["kind"] in ("goto", "if", "for_init", "for_next"):
                    refs[it["target"]] += 1
            for i, it in enumerate(items):
                if it["kind"] not in ("goto", "if"):
                    continue
                t = it.get("target"); j = label_idx.get(t)
                if j is None:
                    cls = "no_label"
                elif j < i:
                    cls = f"back_refs{refs[t]}"
                elif j == i + 1:
                    cls = "fwd_next"
                else:
                    cls = f"fwd_refs{refs[t]}"
                (goto_class if it["kind"] == "goto" else if_class)[cls] += 1
        # tokens via internal find (thunk+wrapper)
        data = open(p, "rb").read(); ne = D.NEFile(data, name)
        rt = D._Vb4RuntimeInfo(open(RT, "rb").read())
        # chains needed for wrapper parity: use analyze internals? find_procs without chains
        procs, unres, segs = D._vb4_find_procs(ne)
        for proc in procs:
            toks = D._vb4_decode_proc(segs[proc["segment"]], proc["start"], proc["end"], rt)
            if toks is None: continue
            for t in toks:
                tok_freq[t["token"]] += 1
            segs_list, cur = [], []
            for t in toks:
                if t["token"] == 0x0F92:
                    segs_list.append(cur); cur = [t]
                else:
                    cur.append(t)
            segs_list.append(cur)
            for s in segs_list:
                real = [t for t in s if t["token"] != 0x0F92]
                if not real: continue
                seg_total += 1
                bad = [t for t in real if not (t["proven"] and D._vb4_semantic(t["token"]) and D._vb4_semantic(t["token"])[2] == "證實")]
                if not bad:
                    seg_all_proven += 1
                else:
                    kinds = {t["token"] for t in bad}
                    for t in bad: blocker[t["token"]] += 1
                    if len(kinds) == 1: sole[next(iter(kinds))] += 1
    print(f"\n===== {tag} =====")
    print(f"BOS segs {seg_total} all_proven {seg_all_proven}")
    print("item_kind", item_kind.most_common())
    print("goto_class", goto_class.most_common())
    print("if_class", if_class.most_common())
    print("-- non-proven tokens (thunk, no-chains find) freq / sole-blocker segs --")
    rows = []
    for tok, n in tok_freq.most_common():
        sem = D._vb4_semantic(tok)
        grade = sem[2] if sem else "未知"
        if grade != "證實":
            rows.append((tok, n, grade, sem[0] if sem else "-", sole.get(tok, 0), blocker.get(tok, 0)))
    for tok, n, grade, kind, s, b in sorted(rows, key=lambda r: -r[1]):
        print(f"  0x{tok:04x} freq={n} {grade} {kind} sole={s} blocker={b}")
    print(f"-- props unnamed total {sum(props_unnamed.values())} distinct {len(props_unnamed)} --")
    for (cls, pid), n in props_unnamed.most_common(60):
        print(f"  {cls} pid={pid} (0x{pid:02x}) x{n}")
    return rows

run(OLD11, "old11")
run(BLIND6, "blind6")
