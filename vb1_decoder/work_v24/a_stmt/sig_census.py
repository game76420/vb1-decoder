#!/usr/bin/env python3
"""簽名普查：描述子 words vs nparam/型別；事件程序參數存取對照（ground truth）。"""
import collections, json, sys
q = json.load(open(sys.argv[1], encoding="utf-8"))
procs = []
for s in q["samples"]:
    for p in s.get("proc_list") or []:
        p["sample"] = s["name"]; p["ver"] = s["ver"]; procs.append(p)
print("procs", len(procs), "event", sum(p["event"] for p in procs),
      "nparam>0", sum(1 for p in procs if p["nparam"]))
print("kind_proven", sum(p["kind_proven"] for p in procs),
      "nparam_proven", sum(p["nparam_proven"] for p in procs),
      "types_proven", sum(p["types_proven"] for p in procs))
full = sum(1 for p in procs if p["kind_proven"] and p["nparam_proven"]
           and p["types_proven"])
print("full", full, round(100 * full / len(procs), 2))
# words correlation
for wi in range(28):
    vals = collections.Counter()
    for p in procs:
        if p["words"]:
            vals[(p["words"][wi], p["nparam"])] += 1
    # 只印小值域欄位
    distinct = sorted(set(p["words"][wi] for p in procs if p["words"]))
    if len(distinct) <= 12:
        print(f"w{wi} distinct={distinct}")
        for v in distinct:
            c = collections.Counter(p["nparam"] for p in procs
                                    if p["words"] and p["words"][wi] == v)
            print("  ", v, dict(sorted(c.items(), key=lambda x: str(x[0]))))
# 事件程序：存取 offset 排序 vs 參數型別
print("\n事件參數存取形狀（offset 升序前 nparam 個槽的 mnemonic）:")
shape = collections.Counter()
for p in procs:
    if not p["event"] or not p["nparam"]:
        continue
    slots = {}
    for k, c in p["access"].items():
        mn, off = k.rsplit("@", 1)
        slots.setdefault(int(off), []).append(mn)
    offs = sorted(slots)
    shape[(tuple(p["types"]), len(offs),
           tuple(tuple(sorted(slots[o])) for o in offs[:p["nparam"]]))] += 1
for k, v in shape.most_common(25):
    print(v, k)
# 非事件有參數：存取槽數 vs nparam
print("\n非事件 nparam vs 存取槽數:")
c = collections.Counter()
for p in procs:
    if p["event"] or not p["nparam"]:
        continue
    offs = set(int(k.rsplit("@", 1)[1]) for k in p["access"])
    c[(p["nparam"], len(offs))] += 1
for k in sorted(c):
    print(k, c[k])
