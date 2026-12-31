#!/usr/bin/env python3
"""LOAD_LOCAL_ADDR_C + Single local 存取 -> Single ByVal GT 模擬:
proc 內版 vs segment 內版 (解碼器 caller markers 吃 segment insns)。"""
import collections, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(HERE, "..", "..", "work_v38", "b_sig", "census_sig34.json")))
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
        if insns[j][0].startswith("BOS"):
            break
        seq.append(j)
    seq.reverse()
    return [j for j in seq
            if insns[j][0] in MARKERS
            or insns[j][0].startswith("LOAD_LOCAL_ADDR")
            or insns[j][0].startswith("LOAD_GLOBAL_ADDR")
            or insns[j][0] == "LOAD_ARRAY_ELEM_ADDR_B"]

SINGLE_MN = {"LOAD_LOCAL_SINGLE", "LOAD_LOCAL_SINGLE_B",
             "STORE_LOCAL_SINGLE_C", "STORE_LOCAL_SINGLE"}
CONFLICT = ("VARIANT", "DOUBLE", "CURRENCY", "STRING", "LOCAL_INT",
            "LOCAL_LONG", "LOCAL_WORD", "DESC_DWORD", "DWORD_DESC")
def is_single_local(mns):
    if not (mns & SINGLE_MN):
        return False
    return not any(any(c in m for c in CONFLICT) for m in mns
                   if m not in ("LOAD_LOCAL_ADDR_C",))

for scope in ("proc", "segment"):
    counter = collections.Counter()
    for s in data:
        by_desc = {p["desc_off"]: p for p in s["debug"]["procs"]}
        seg_mn = collections.defaultdict(lambda: collections.defaultdict(set))
        for p in s["debug"]["procs"]:
            for mn, ops, tok in p["insns"]:
                if ops:
                    seg_mn[p["seg"]][ops[0]].add(mn)
        for proc in s["debug"]["procs"]:
            insns = proc["insns"]
            proc_mn = collections.defaultdict(set)
            for mn, ops, tok in insns:
                if ops:
                    proc_mn[ops[0]].add(mn)
            for i, (mn, ops, tok) in enumerate(insns):
                if mn not in ("CALL_PROC", "CALL_PROC_C") or len(ops) < 2 \
                        or not ops[0]:
                    continue
                tgt = by_desc.get(ops[1])
                if tgt is None or len(tgt["params"]) != ops[0]:
                    continue
                mseq = marker_seq(insns, i)
                if len(mseq) != ops[0]:
                    continue
                for pos, j in enumerate(mseq):
                    mm, mops, _ = insns[j]
                    if mm != "LOAD_LOCAL_ADDR_C" or not mops:
                        continue
                    mns = proc_mn.get(mops[0], set()) if scope == "proc" \
                        else seg_mn[proc["seg"]].get(mops[0], set())
                    if not is_single_local(mns):
                        continue
                    callee = tgt["params"][pos]
                    counter[(callee.get("type") if callee.get("proven")
                             else "UNPROVEN", callee.get("byref"))] += 1
    print(scope, dict(counter))
