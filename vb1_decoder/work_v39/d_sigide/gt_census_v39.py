#!/usr/bin/env python3
"""v39-D GT 普查 (census_sig34.json, v37 debug dump; 靜態)。
A. 參數槽存取形 LOAD_DESC_CURRENCY_B (+next) vs 證實型別
B. caller 歧義位址標記 LOAD_LOCAL_ADDR_C/LOAD_GLOBAL_ADDR_C:
   caller local 其他存取形判別 vs callee 證實型別
C. 孤兒 (無事件綁定/無呼叫) descriptor words vs 綁定事件形狀
D. 參數轉傳 Declare: LOAD_LOCAL_LONG 參數槽 -> CALL_DESC 位置,
   證實參數型別 vs Declare 位置型別 (typed/transfer/Any)
E. 未證實槽存取上下文全表 (tile, nparam proven)"""
import collections, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(HERE, "..", "..", "work_v38", "b_sig",
                                   "census_sig34.json")))
out = {}

def slot_accesses(sample, proc):
    tpl = sample["debug"]["templates"].get(str(proc["w10"])) or []
    insns = proc["insns"]
    res = {}
    for j, p in enumerate(proc["params"]):
        fr = p.get("frame_offset")
        if fr is None:
            continue
        cand = set()
        for mn, ops, tok in insns:
            if ops and 4 <= ops[0] < 0x8000 and (ops[0] - 4) // 2 < len(tpl) \
                    and tpl[(ops[0] - 4) // 2] == fr:
                cand.add(ops[0])
        acc = []
        for i, (mn, ops, tok) in enumerate(insns):
            if ops and ops[0] in cand:
                nxt = [insns[k][0] if k < len(insns) else ""
                       for k in (i + 1, i + 2)]
                acc.append((mn, nxt[0], nxt[1], ops[0], len(cand)))
        res[j] = acc
    return res

# A
a_counter = collections.Counter(); a_unprov = []
for s in data:
    for proc in s["debug"]["procs"]:
        if not proc["sig"].get("param_desc_tile"):
            continue
        accs = slot_accesses(s, proc)
        for j, p in enumerate(proc["params"]):
            hits = [x for x in accs.get(j, [])
                    if x[0] == "LOAD_DESC_CURRENCY_B"]
            if not hits:
                continue
            if p.get("proven"):
                a_counter[(p.get("type"), p.get("byref"),
                           tuple(sorted({h[1] for h in hits})))] += 1
            else:
                a_unprov.append((s["name"], proc["label"], j + 1,
                                 [h[:3] for h in hits]))
print("A LOAD_DESC_CURRENCY_B proven:", dict(a_counter))
print("A unproven:", a_unprov)
out["A_proven"] = {str(k): v for k, v in a_counter.items()}
out["A_unproven"] = a_unprov

# E unproven slot contexts
e_ctx = collections.Counter(); e_slots = []
for s in data:
    for proc in s["debug"]["procs"]:
        if not proc["sig"].get("param_desc_tile"):
            continue
        accs = slot_accesses(s, proc)
        for j, p in enumerate(proc["params"]):
            if p.get("proven"):
                continue
            hits = accs.get(j, [])
            e_slots.append((s["name"], proc["label"], j + 1,
                            p.get("desc_tag"), [h[:3] for h in hits]))
            if not hits:
                e_ctx[("NO_ACCESS",)] += 1
            for h in hits:
                e_ctx[(h[0], h[1])] += 1
print("E unproven slots (census v37):", len(e_slots))
for x in e_slots:
    print("  ", x)
print("E ctx:", e_ctx.most_common(30))
out["E_slots"] = e_slots

# B caller addr markers
# marker segmentation replicate _vb32_caller_markers with positions
MARKERS = {"LOAD_LOCAL_VARIANT_ADDR", "DIM_LOCAL", "DIM_LOCAL_C",
           "SINGLE_ARG_FRAME", "SINGLE_ARG_FRAME_B", "DOUBLE_ARG_FRAME",
           "STORE_LOCAL_ADDR", "ARG_FRAME_STORE", "LOAD_DESC_FARREF",
           "ARG_FRAME_STORE_C", "LOAD_DESC_INIT", "ARG_FRAME_CALL_B",
           "VARIANT_DISPATCH", "DOUBLE_ARG_FRAME_B", "SINGLE_TO_STACK",
           "STRING_OP", "LOAD_GLOBAL_VALUE", "LOAD_DESC_C",
           "PUSH_LOCAL_ADDR", "LOAD_ADDR", "LOAD_DESC_ADDR",
           "LOAD_LOCAL_ADDR", "LOAD_GLOBAL_ADDR", "LOAD_DESC_REF",
           "ARG_FRAME_STORE_B"}
def marker_seq(insns, idx):
    seq = []
    for j in range(idx - 1, max(-1, idx - 80), -1):
        m = insns[j][0]
        if m.startswith("BOS"):
            break
        seq.append(j)
    seq.reverse()
    outm = []
    for j in seq:
        m = insns[j][0]
        if m in MARKERS or m.startswith("LOAD_LOCAL_ADDR") or \
                m.startswith("LOAD_GLOBAL_ADDR") or \
                m == "LOAD_ARRAY_ELEM_ADDR_B":
            outm.append(j)
    return outm

def local_class(mns):
    """caller local 存取形集合 -> 型別類"""
    s = set(mns)
    cls = set()
    if any("VARIANT" in m for m in s):
        cls.add("Variant")
    if any(m in ("LOAD_LOCAL_INT", "STORE_LOCAL_INT_C", "LOAD_LOCAL_WORD",
                 "STORE_LOCAL_WORD") or "LOCAL_INT" in m for m in s):
        cls.add("Integer")
    if any("SINGLE" in m for m in s):
        cls.add("Single")
    if any("DOUBLE" in m for m in s):
        cls.add("Double")
    if any("CURRENCY" in m for m in s):
        cls.add("Currency")
    if any("STRING" in m for m in s):
        cls.add("String")
    if any(m in ("STORE_LOCAL_DWORD_DESC", "LOAD_DESC_DWORD",
                 "LOAD_LOCAL_LONG", "LOAD_LOCAL_FAR_DWORD") for m in s):
        cls.add("LongDesc")
    return cls

b_counter = collections.Counter(); b_examples = collections.defaultdict(list)
for s in data:
    by_desc = {p["desc_off"]: p for p in s["debug"]["procs"]}
    indirect = {}
    for k, v in (s["debug"].get("indirect_map") or {}).items():
        indirect[k] = v
    for proc in s["debug"]["procs"]:
        insns = proc["insns"]
        # caller local operand -> mnemonics (whole proc)
        local_mn = collections.defaultdict(set)
        for mn, ops, tok in insns:
            if ops and "LOCAL" in mn or (ops and "DESC" in mn):
                if ops:
                    local_mn[ops[0]].add(mn)
        for i, (mn, ops, tok) in enumerate(insns):
            if mn not in ("CALL_PROC", "CALL_PROC_C", "CALL_DESC") \
                    or len(ops) < 2 or not ops[0]:
                continue
            tgt = by_desc.get(ops[1])
            if tgt is None:
                # indirect: key format unknown; try str forms
                for kk in (str((proc["seg"], ops[1])),
                           f"{proc['seg']},{ops[1]}"):
                    if kk in indirect:
                        tgt = by_desc.get(indirect[kk])
                        break
            if tgt is None or len(tgt["params"]) != ops[0]:
                continue
            mseq = marker_seq(insns, i)
            if len(mseq) != ops[0]:
                continue
            for pos, j in enumerate(mseq):
                mm, mops, _ = insns[j]
                if mm not in ("LOAD_LOCAL_ADDR_C", "LOAD_GLOBAL_ADDR_C",
                              "LOAD_LOCAL_ADDR_B", "LOAD_GLOBAL_ADDR_B"):
                    continue
                callee = tgt["params"][pos]
                if not callee.get("proven"):
                    key = (mm, "UNPROVEN", None, None)
                    b_counter[key] += 1
                    if len(b_examples[key]) < 8:
                        b_examples[key].append(
                            (s["name"], proc["label"], tgt["label"], pos + 1,
                             mops, sorted(local_mn.get(mops[0], []))
                             if mops else []))
                    continue
                cls = local_class(local_mn.get(mops[0], set())) if mops else set()
                key = (mm, callee.get("type"), callee.get("byref"),
                       tuple(sorted(cls)))
                b_counter[key] += 1
                if len(b_examples[key]) < 4:
                    b_examples[key].append(
                        (s["name"], proc["label"], tgt["label"], pos + 1,
                         mops, sorted(local_mn.get(mops[0], []))
                         if mops else []))
print("\nB caller addr markers:")
for k, v in sorted(b_counter.items(), key=lambda x: -x[1]):
    print(" ", k, v, b_examples[k][:2])
out["B"] = {str(k): v for k, v in b_counter.items()}
out["B_examples"] = {str(k): v for k, v in b_examples.items()}

# C orphan descriptor census
c_bound = collections.Counter(); c_orphan = []
for s in data:
    for proc in s["debug"]["procs"]:
        w = proc["words"]
        if len(w) < 8:
            continue
        frame = (w[7] >> 8) * 2
        if proc.get("event"):
            c_bound[(frame, len(proc["params"]),
                     tuple(p.get("type") for p in proc["params"]))] += 1
        elif not proc["sig"].get("call_nargs") and frame:
            c_orphan.append((s["name"], proc["label"], frame,
                             w[4], w[5], w[6], len(proc["insns"])))
print("\nC bound event frame/shapes:")
for k, v in sorted(c_bound.items()):
    print(" ", k, v)
print("C orphans (no event, no calls, frame>0):", len(c_orphan))
for x in c_orphan:
    print("  ", x)
out["C_bound"] = {str(k): v for k, v in c_bound.items()}
out["C_orphan"] = c_orphan

# D param forward to Declare
d_counter = collections.Counter(); d_ex = collections.defaultdict(list)
for s in data:
    decl_by_desc = {}
    for d in s["declares"]:
        for off in d.get("desc_offs") or [d.get("desc_off")]:
            decl_by_desc[off] = d
    for proc in s["debug"]["procs"]:
        if not proc["sig"].get("param_desc_tile"):
            continue
        accs = slot_accesses(s, proc)
        insns = proc["insns"]
        for j, p in enumerate(proc["params"]):
            # find LOAD_LOCAL_LONG of this slot followed within stmt by CALL_DESC
            tpl = s["debug"]["templates"].get(str(proc["w10"])) or []
            fr = p.get("frame_offset")
            cand = {ops[0] for mn, ops, tok in insns
                    if ops and 4 <= ops[0] < 0x8000
                    and (ops[0] - 4) // 2 < len(tpl)
                    and tpl[(ops[0] - 4) // 2] == fr}
            for i, (mn, ops, tok) in enumerate(insns):
                if mn != "LOAD_LOCAL_LONG" or not ops or ops[0] not in cand:
                    continue
                # scan forward to CALL_DESC in same stmt; count markers
                for k in range(i + 1, min(len(insns), i + 40)):
                    if insns[k][0].startswith("BOS"):
                        break
                    if insns[k][0] == "CALL_DESC" and len(insns[k][1]) >= 2:
                        decl = decl_by_desc.get(insns[k][1][1])
                        if decl is None:
                            continue
                        mseq = marker_seq(insns, k)
                        nargs = insns[k][1][0]
                        if len(mseq) != nargs or i not in mseq:
                            continue
                        pos = mseq.index(i)
                        ats = decl.get("arg_types") or []
                        at = ats[pos] if pos < len(ats) else {}
                        att = (decl.get("arg_types_transfer") or [])
                        att = att[pos] if pos < len(att) else {}
                        key = (p.get("type") if p.get("proven") else "UNPROVEN",
                               p.get("byref") if p.get("proven") else None,
                               at.get("type"), at.get("grade"),
                               att.get("type"))
                        d_counter[key] += 1
                        if len(d_ex[key]) < 4:
                            d_ex[key].append((s["name"], proc["label"], j + 1,
                                              decl.get("dll"), decl.get("name"),
                                              pos + 1))
                        break
print("\nD param LOAD_LOCAL_LONG -> Declare position:")
for k, v in sorted(d_counter.items(), key=lambda x: -x[1]):
    print(" ", k, v, d_ex[k][:2])
out["D"] = {str(k): v for k, v in d_counter.items()}
out["D_examples"] = {str(k): v for k, v in d_ex.items()}

json.dump(out, open(os.path.join(HERE, "gt_census_v39.json"), "w"),
          ensure_ascii=False, indent=1, default=str)
print("written gt_census_v39.json")
