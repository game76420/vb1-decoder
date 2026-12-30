#!/usr/bin/env python3
"""v34 B 轉傳傳播分析: 未完整程序參數 LOAD_LOCAL_LONG 直接作
CALL_PROC 引數, 被呼叫端簽名型別 (desc 對應)。GT: full 程序同法驗證。"""
import collections, json
rows = json.load(open("work_v34/b_sig_declare/census2_v34.json"))
# desc -> proc (per sample)
stats = collections.Counter(); ex = collections.defaultdict(list)
for r in rows:
    if "procs" not in r:
        continue
    by_desc = {p["desc"]: p for p in r["procs"] if p["desc"] is not None}
    # template words per w10 for frame lookup
    for p in r["procs"]:
        if not p["frame"]:
            continue
        words = r["tpl_words"].get(str(p["w10"])) or []
        mn, ops = p["mn"], p["operands"]
        for i, m in enumerate(mn):
            if m != "LOAD_LOCAL_LONG" or not ops[i]:
                continue
            op = ops[i][0]
            if op < 4 or (op - 4) // 2 >= len(words):
                continue
            fr = words[(op - 4) // 2]
            if not (6 <= fr <= 400 and fr % 2 == 0):
                continue
            # param position from frame: need seq; use frame_offsets if
            # tile, else frame=4n assumption pos = n-1-(fr-6)//4
            if p["frame_offsets"] and fr in p["frame_offsets"]:
                pos = p["frame_offsets"].index(fr)
            elif p["frame"] and p["frame"] % 4 == 0:
                n = p["frame"] // 4
                pos = n - 1 - (fr - 6) // 4
                if not (0 <= pos < n):
                    continue
            else:
                continue
            # find consuming CALL_PROC within next 12 insns, count
            # arg-building loads between to estimate arg position:
            # simple: immediate next insn is CALL_PROC (single arg fwd)
            # or sequence of LOAD_LOCAL_LONG/LOAD_GLOBAL_ADDR then call
            j = i + 1; loads = 0
            while j < len(mn) and j <= i + 12 and mn[j] in (
                    "LOAD_LOCAL_LONG", "LOAD_GLOBAL_ADDR",
                    "LOAD_GLOBAL_ADDR_B", "LOAD_DESC_ADDR",
                    "PUSH_0B", "PUSH_1", "PUSH_2", "STORE_LOCAL_ADDR",
                    "LOAD_GLOBAL_INT_DEREF", "LOAD_LOCAL_INT_B",
                    "PUSH_IMM16", "TAG_INT", "ARG_FRAME_STORE_C"):
                if mn[j].startswith(("LOAD_LOCAL_LONG",
                                     "LOAD_GLOBAL_ADDR")):
                    loads += 1
                j += 1
            if j >= len(mn) or mn[j] not in ("CALL_PROC", "CALL_DESC",
                                             "CALL_PROC_C"):
                continue
            if not ops[j] or len(ops[j]) < 2:
                continue
            nargs, desc = ops[j][0], ops[j][1]
            callee = by_desc.get(desc)
            if callee is None:
                continue
            # arg position: loads after this one are later args;
            # total arg loads = loads+1 must equal nargs for position
            if loads + 1 != nargs:
                # arg position unknown unless nargs==1
                if nargs != 1:
                    continue
                argpos = 0
            else:
                argpos = nargs - 1 - loads
            if argpos >= len(callee["types"]):
                continue
            ctype = callee["types"][argpos]
            cprov = callee["proven"][argpos] if argpos < len(
                callee["proven"]) else False
            cat = "full" if p["full"] else "inc"
            mytype = p["types"][pos] if pos < len(p["types"]) else None
            myprov = p["proven"][pos] if pos < len(p["proven"]) else False
            stats[(cat, "callee_proven" if cprov else "callee_unprov",
                   ctype)] += 1
            if cat == "full" and myprov:
                stats[("GT", mytype, ctype,
                       "match" if mytype == ctype else "MISMATCH")] += 1
            if cat == "inc" and not myprov:
                ex[(ctype, cprov)].append(
                    (p["sample"], p["name"], pos, callee["name"],
                     argpos, nargs))
for k in sorted(stats, key=str):
    print(k, stats[k])
for k in sorted(ex, key=str):
    print(k, len(ex[k]), ex[k][:10])
