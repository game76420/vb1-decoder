#!/usr/bin/env python3
"""v37 B GT 驗證 (census_v36.json, v35 簽名狀態 + quant_after v36 未完整):
1 陣列參數描述子 tag  2 LOAD_DESC_C 後繼擴充  3 LOAD_DESC_CURRENCY_B
4 呼叫端轉傳 LOAD_LOCAL_LONG  5 LOAD_DESC_REF 標記
6 標記嚴格升級 placeholder/無 tile 放寬 (以 GT 槽驗證)
靜態不執行。"""
import collections, importlib.util, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
spec = importlib.util.spec_from_file_location(
    "dec", os.path.join(HERE, "vb1_decoder.py"))
DEC = importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
rows = json.load(open(os.path.join(ROOT, "work_v36/b_sig/census_v36.json")))
q = json.load(open(os.path.join(ROOT, "work_v36/b_sig/quant_after.json")))
inc = {(i["sample"], i["name"]): i for i in q["incomplete"]}
procs = [(r, p) for r in rows if r.get("in_sig")
         for p in r.get("procs", [])]

def tpl(r, p):
    return r["tpl_words"].get(str(p["w10"])) or []

def frame_of(w, op):
    wi = (op - 4) // 2
    return w[wi] if 0 <= wi < len(w) else None

# --- 1 陣列參數描述子 ---
print("==1 array param desc tag (GT proven slot / INC slot)==")
gt = collections.Counter(); inc_c = collections.Counter()
typed = collections.defaultdict(collections.Counter)
for r, p in procs:
    if p["event"] or not p["frame_offsets"]:
        continue
    w = tpl(r, p)
    qi = inc.get((r["name"], p["name"]))
    for pos, fr in enumerate(p["frame_offsets"]):
        if fr is None:
            continue
        descs = {}
        for m, ops in zip(p["mn"], p["operands"]):
            if ops and len(ops) >= 2 and "ARRAY" in m and ops[1] >= 4:
                wi = (ops[1] - 4) // 2
                if wi + 2 < len(w) and w[wi] == fr \
                        and 0 <= w[wi + 1] <= 8 \
                        and (w[wi + 2] & 0xFF00) == 0xC500:
                    descs[ops[1]] = (w[wi + 1], w[wi + 2] & 0xFF)
                    typed[m][w[wi + 2] & 0xFF] += 1
        if len(descs) != 1:
            continue
        dims, low = next(iter(descs.values()))
        if p["proven"][pos]:
            gt[(low, p["types"][pos], p["byref"][pos])] += 1
        elif qi and not qi["proven"][pos]:
            inc_c[(low, dims)] += 1
print(" GT", dict(gt))
print(" INC slots by (taglow,dims)", dict(inc_c))
for m in sorted(typed):
    print("  typed", m, dict(typed[m]))

# --- 2/3 DESC 上下文 GT ---
print("==2 DESC access (mn,next) GT proven / INC unproven==")
for label, cond in [("GT", lambda p, pos: p["proven"][pos]),
                    ("INC", lambda p, pos: False)]:
    dist = collections.defaultdict(collections.Counter)
    for r, p in procs:
        if p["event"] or not p["frame_offsets"]:
            continue
        w = tpl(r, p)
        qi = inc.get((r["name"], p["name"]))
        for pos, fr in enumerate(p["frame_offsets"]):
            if fr is None:
                continue
            if label == "GT" and not p["proven"][pos]:
                continue
            if label == "INC" and not (qi and not qi["proven"][pos]):
                continue
            byop = collections.defaultdict(set)
            for i, (m, ops) in enumerate(zip(p["mn"], p["operands"])):
                if ops and ops[0] >= 4 and ops[0] < 0x8000 \
                        and "DESC" in m and frame_of(w, ops[0]) == fr:
                    nxt = p["mn"][i + 1] if i + 1 < len(p["mn"]) else ""
                    byop[ops[0]].add((m, nxt))
            if len(byop) != 1:
                continue
            for mn_nxt in next(iter(byop.values())):
                dist[mn_nxt][(p["types"][pos], p["byref"][pos])
                             if label == "GT" else "?"] += 1
    print(" ", label)
    for k, v in sorted(dist.items(), key=lambda kv: -sum(kv[1].values())):
        print("   ", sum(v.values()), k, dict(v))

# --- 呼叫點收集 (直呼叫) ---
sites = []  # (r, caller, tgt, idx, nargs)
for r in rows:
    if not r.get("in_sig"):
        continue
    by_desc = {p["desc"]: p for p in r.get("procs", [])
               if p["desc"] is not None}
    for p in r.get("procs", []):
        for i, (m, ops) in enumerate(zip(p["mn"], p["operands"])):
            if m in ("CALL_PROC", "CALL_DESC", "CALL_PROC_C",
                     "CALL_PROC_B") and ops and len(ops) >= 2 \
                    and ops[0] > 0 and ops[1] in by_desc:
                sites.append((r, p, by_desc[ops[1]], i, ops[0]))

def seq_of(p, i):
    j = i - 1
    while j >= 0 and not p["mn"][j].startswith("BOS") and i - j < 80:
        j -= 1
    return list(zip(p["mn"][j + 1:i], p["operands"][j + 1:i]))

# --- 4 轉傳: 標記+LOAD_LOCAL_LONG(呼叫端參數) 分段=nargs ---
print("==4 forwarding LOAD_LOCAL_LONG arg segmentation==")
for label in ("GT", "INC"):
    dist = collections.Counter(); ex = collections.defaultdict(list)
    slots = set()
    for r, caller, tgt, i, nargs in sites:
        if tgt["event"] or tgt["nparam"] != nargs:
            continue
        qi = inc.get((r["name"], tgt["name"]))
        if label == "GT" and not tgt["full"]:
            continue
        if label == "INC" and not qi:
            continue
        ins = [{"mnemonic": m, "operands": o or []}
               for m, o in zip(caller["mn"], caller["operands"])]
        mk = DEC._vb32_caller_markers(ins, i)
        seq = seq_of(caller, i)
        fwd = [(m, o) for m, o in seq if m == "LOAD_LOCAL_LONG"]
        if len(mk) + len(fwd) != nargs or not fwd:
            continue
        # 位置: 依 seq 順序合併標記與轉傳 (標記序=引數序假設,
        # 轉傳在 seq 中的相對序插入) -- 以標記 mn 位置近似:
        # 簡化: 僅當 fwd 全在標記 mn 之前/之後或 mk 空時定位置
        mk_mns = [m for m, o in seq
                  if m in DEC._VB32_CALLER_MARKERS
                  or m.startswith(("LOAD_LOCAL_ADDR",
                                   "LOAD_GLOBAL_ADDR"))
                  or m == "LOAD_ARRAY_ELEM_ADDR_B"
                  or m == "ARG_FRAME_STORE_B"]
        # 用 seq 索引重建引數序
        args = []
        w = tpl(r, caller)
        for m, o in seq:
            if m == "LOAD_LOCAL_LONG" and o:
                fr = frame_of(w, o[0])
                cpos = None
                if caller["frame_offsets"] and fr in \
                        caller["frame_offsets"]:
                    cpos = caller["frame_offsets"].index(fr)
                args.append(("FWD", cpos, fr))
            elif m in DEC._VB32_CALLER_MARKERS or \
                    m.startswith(("LOAD_LOCAL_ADDR",
                                  "LOAD_GLOBAL_ADDR")) or \
                    m in ("LOAD_ARRAY_ELEM_ADDR_B",
                          "ARG_FRAME_STORE_B"):
                args.append(("MK", m, None))
        if len(args) != nargs:
            continue
        for pos, a in enumerate(args):
            if a[0] != "FWD":
                continue
            if label == "GT" and not tgt["proven"][pos]:
                continue
            if label == "INC" and qi["proven"][pos]:
                continue
            cpos = a[1]
            ctype = None
            if cpos is not None and caller["proven"][cpos]:
                ctype = (caller["types"][cpos],
                         caller["byref"][cpos])
            elif caller["event"]:
                ctype = ("<event-unproven>", None)
            key = (ctype, (tgt["types"][pos], tgt["byref"][pos])
                   if label == "GT" else "?")
            dist[key] += 1
            slots.add((r["name"], tgt["name"], pos))
            if len(ex[key]) < 2:
                ex[key].append((r["name"], caller["name"],
                                tgt["name"], pos))
    print(" ", label, "slots", len(slots))
    for k, v in dist.most_common():
        print("   ", v, k, ex[k])

# --- 5 LOAD_DESC_REF / LOAD_DESC_ADDR / LOAD_GLOBAL_ADDR_B 標記 ---
print("==5 desc-ref style arg markers (segmentation with markers)==")
for marker in ("LOAD_DESC_REF", "LOAD_DESC_ADDR", "LOAD_GLOBAL_ADDR_B",
               "LOAD_LOCAL_ADDR_C", "LOAD_DESC_FARREF",
               "LOAD_DESC_FARREF_C"):
    for label in ("GT", "INC"):
        dist = collections.Counter(); slots = set()
        for r, caller, tgt, i, nargs in sites:
            if tgt["event"] or tgt["nparam"] != nargs:
                continue
            qi = inc.get((r["name"], tgt["name"]))
            if label == "GT" and not tgt["full"]:
                continue
            if label == "INC" and not qi:
                continue
            seq = seq_of(caller, i)
            args = []
            for m, o in seq:
                if m == marker:
                    args.append(("X", o))
                elif m in DEC._VB32_CALLER_MARKERS or \
                        m.startswith(("LOAD_LOCAL_ADDR",
                                      "LOAD_GLOBAL_ADDR")) or \
                        m in ("LOAD_ARRAY_ELEM_ADDR_B",
                              "ARG_FRAME_STORE_B"):
                    if m == marker:
                        continue
                    args.append(("MK", m))
            if len(args) != nargs or not any(a[0] == "X"
                                             for a in args):
                continue
            w = tpl(r, caller)
            for pos, a in enumerate(args):
                if a[0] != "X":
                    continue
                if label == "GT" and not tgt["proven"][pos]:
                    continue
                if label == "INC" and qi["proven"][pos]:
                    continue
                o = a[1] or []
                trip = None
                if o and o[0] >= 4:
                    wi = (o[0] - 4) // 2
                    if 0 <= wi + 2 < len(w):
                        trip = (w[wi], w[wi + 1], w[wi + 2] & 0xFFFF)
                dist[((tgt["types"][pos], tgt["byref"][pos])
                      if label == "GT" else "?", trip)] += 1
                slots.add((r["name"], tgt["name"], pos))
        if dist:
            print(" ", marker, label, "slots", len(slots),
                  dict(dist.most_common(12)))

# --- 6 標記唯一 GT (不限 tile) ---
print("==6 caller marker unique vs GT type (all full, slot4)==")
dist = collections.Counter()
for r, caller, tgt, i, nargs in sites:
    if tgt["event"] or not tgt["full"] or tgt["nparam"] != nargs:
        continue
    ins = [{"mnemonic": m, "operands": o or []}
           for m, o in zip(caller["mn"], caller["operands"])]
    mk = DEC._vb32_caller_markers(ins, i)
    if len(mk) != nargs:
        continue
    for pos, (t, b) in enumerate(mk):
        if t and tgt["proven"][pos]:
            dist[((t, b), (tgt["types"][pos],
                           tgt["byref"][pos]))] += 1
for k, v in dist.most_common():
    print("  ", v, k)
