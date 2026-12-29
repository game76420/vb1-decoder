#!/usr/bin/env python3
"""v26A 簽名 call-site census：呼叫端 coercion/引數框 token vs 目標
程序（事件 ground truth 驗證映射，非事件看一致性）。"""
import collections, json, sys
q = json.load(open(sys.argv[1], encoding="utf-8"))
COERCE = ("COERCE", "_TO_INT", "_TO_LONG", "_TO_SINGLE", "_TO_DOUBLE",
          "_TO_CURRENCY", "_TO_STRING", "TAG_", "TYPE_DESC",
          "ARG_FRAME", "PUSH_TYPE")
rows = []
for s in q["samples"]:
    procs = {p["desc"]: p for p in s.get("proc_list") or []
             if p.get("desc") is not None}
    for c in s.get("calls") or []:
        tgt = procs.get(c["target"])
        if not tgt:
            continue
        prev = c["prev"]
        # 呼叫前 coercion/frame token 序列（順序即引數序推定）
        seq = [m for m in prev if m and any(k in m for k in COERCE)]
        rows.append(dict(sample=s["name"], ver=s["ver"], nargs=c["nargs"],
                         call_mn=c["call_mn"], seq=seq, prev=prev,
                         tgt=tgt))
print("resolved calls", len(rows))
print("call_mn", collections.Counter(r["call_mn"] for r in rows))
ev = [r for r in rows if r["tgt"]["event"] and r["tgt"]["nparam"]]
ne = [r for r in rows if not r["tgt"]["event"] and r["tgt"]["nparam"]]
print("to event n>0", len(ev), "to nonevent n>0", len(ne))
print("nargs vs nparam match (nonevent):",
      collections.Counter((r["nargs"] == r["tgt"]["nparam"],
                           r["nargs"] - (r["tgt"]["nparam"] or 0))
                          for r in ne).most_common(8))
print("nargs vs nparam match (event):",
      collections.Counter((r["nargs"] == r["tgt"]["nparam"],
                           r["nargs"] - (r["tgt"]["nparam"] or 0))
                          for r in ev).most_common(8))
# 事件 ground truth：coercion 序列長度 vs nparam、序列 vs types 是否函數
c = collections.Counter()
for r in ev:
    c[(len(r["seq"]), r["tgt"]["nparam"])] += 1
print("event (seq_len,nparam)", c.most_common(12))
m = {}
conflict = 0
for r in ev:
    key = tuple(r["seq"])
    val = tuple(r["tgt"]["types"])
    if key in m and m[key] != val:
        conflict += 1
    m[key] = val
print("event seq->types distinct seq", len(m), "conflicts", conflict)
# 非事件：同一目標多呼叫點 seq 一致性
bytgt = collections.defaultdict(list)
for r in ne:
    bytgt[(r["sample"], r["tgt"]["desc"])].append(r)
multi = {k: v for k, v in bytgt.items() if len(v) >= 2}
same = sum(1 for v in multi.values()
           if len({tuple(x["seq"]) for x in v}) == 1)
print("nonevent targets called>=2:", len(multi),
      "identical seq all sites:", same)
print("nonevent distinct targets n>0:", len(bytgt),
      "of nonevent procs n>0:",
      sum(1 for s in q["samples"] for p in s.get("proc_list") or []
          if not p["event"] and p["nparam"]))
# prev 尾 token 分布（引數框形狀）
print("prev tail", collections.Counter(
    r["prev"][-1] if r["prev"] else None for r in ne).most_common(15))
for r in ne[:8]:
    print(r["sample"], r["tgt"]["name"], "nparam", r["tgt"]["nparam"],
          "nargs", r["nargs"], "prev", r["prev"][-12:])
