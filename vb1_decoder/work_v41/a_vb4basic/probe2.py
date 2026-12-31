#!/usr/bin/env python3
"""v41 A 探針2：thunk/wrapper 分開非證實 token、?stack、retained 分類（thunk）。"""
import collections, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vb1_decoder as D
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RT = os.path.join(ROOT, "work_v38/personal_src/runtime/VB40016.DLL")
from quantify import SAMPLES as OLD11
src = json.load(open(os.path.join(ROOT, "work_v40/f_blind/sources.json")))
BLIND6 = [(s["name"], s["exe_path"]) for s in src["selected"] if s["vb_version"] == 4]

renders = []  # (name, toks, items, lines)
orig_render = D._vb4_render_proc
orig_structure = D._vb4_structure
cur_items = []
def cap_structure(items):
    cur_items.append([dict(it) for it in items])
    return orig_structure(items)
def cap_render(name, proc, toks, ctx=None):
    before = len(cur_items)
    out = orig_render(name, proc, toks, ctx)
    items = cur_items[before] if len(cur_items) > before else []
    renders.append((name, toks, items, out[0]))
    return out
D._vb4_structure = cap_structure
D._vb4_render_proc = cap_render

def run(samples, tag):
    global renders, cur_items
    renders = []; cur_items = []
    for name, rel in samples:
        p = rel if os.path.isabs(rel) else os.path.join(ROOT, rel)
        D.analyze(p, RT)
    print(f"\n===== {tag} renders={len(renders)} =====")
    for wrap in (False, True):
        freq = collections.Counter(); sole = collections.Counter()
        qstack = 0; procs = 0
        for name, toks, items, lines in renders:
            if name.startswith("wrap_") != wrap: continue
            procs += 1
            if any("?stack" in l for l in lines): qstack += 1
            for t in toks: freq[t["token"]] += 1
            # BOS sole blocker
            segs, cur = [], []
            for t in toks:
                if t["token"] == 0x0F92: segs.append(cur); cur = [t]
                else: cur.append(t)
            segs.append(cur)
            for s in segs:
                real = [t for t in s if t["token"] != 0x0F92]
                bad = {t["token"] for t in real if not (t["proven"] and D._vb4_semantic(t["token"]) and D._vb4_semantic(t["token"])[2] == "證實")}
                if len(bad) == 1: sole[next(iter(bad))] += 1
        print(f"-- {'wrapper' if wrap else 'thunk'} procs={procs} ?stack_procs={qstack}")
        rows = []
        for tok, n in freq.items():
            sem = D._vb4_semantic(tok); grade = sem[2] if sem else "未知"
            if grade != "證實": rows.append((tok, n, grade, sem[0] if sem else "-", sole.get(tok, 0)))
        for tok, n, grade, kind, s in sorted(rows, key=lambda r: -r[1])[:45]:
            print(f"  0x{tok:04x} freq={n} {grade} {kind} sole={s}")
    # retained classification thunk only: replicate structure consumption approx
    # Count goto/if by pattern in thunk items
    gc = collections.Counter(); ic = collections.Counter()
    examples = {}
    for name, toks, items, lines in renders:
        if name.startswith("wrap_"): continue
        label_idx = {}; refs = collections.Counter()
        for i, it in enumerate(items):
            if it["kind"] == "label": label_idx[it["pos"]] = i
            if it.get("target") is not None and it["kind"] in ("goto", "if", "for_init", "for_next"):
                refs[it["target"]] += 1
        for i, it in enumerate(items):
            if it["kind"] not in ("goto", "if"): continue
            t = it.get("target"); j = label_idx.get(t)
            if j is None: cls = "no_label"
            elif j < i: cls = f"back_r{refs[t]}"
            elif j == i + 1: cls = "fwd_next"
            else: cls = f"fwd_r{refs[t]}_dist{j-i}"
            key = cls.split("_dist")[0]
            (gc if it["kind"] == "goto" else ic)[key] += 1
            examples.setdefault((it["kind"], key), (name, i, items[max(0,i-2):i+3]))
    print("thunk goto patterns", gc.most_common())
    print("thunk if patterns", ic.most_common())
    for (kind, key), (name, i, ctx) in sorted(examples.items()):
        if key in ("no_label",) or key.startswith("back"):
            print(f"  ex {kind} {key} {name}@{i}:", [(c['kind'], c['text'][:60]) for c in ctx])

run(OLD11, "old11")
run(BLIND6, "blind6")
