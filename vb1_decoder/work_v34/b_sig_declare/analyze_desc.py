#!/usr/bin/env python3
"""v34 B: 模板描述子掃描 GT 驗證 + 未完整解析率（離線，census2）。
參數描述子 word 在 operand-4；程序 operand 區間（同 w10 群、程序序）
夾住的模板 word 區間內，找 frame 總和吻合的參數 seq
（正偶數遞減至 6、槽寬 in {2,4,8,16}、含已存取 frame）。"""
import collections, json

rows = json.load(open("work_v34/b_sig_declare/census2_v34.json"))

def candidates(words, lo, hi, frame, accessed):
    """words[lo:hi] 內參數 seq 候選 [(start, seq, slots)]。"""
    out = []
    for end in range(lo, hi):
        if words[end] != 6:
            continue
        seq = [6]; j = end
        while j > lo:
            prev = words[j - 1]
            if prev > seq[0] and prev % 2 == 0 and \
                    prev - seq[0] in (2, 4, 8, 16) and prev <= 400:
                seq.insert(0, prev); j -= 1
            else:
                break
        # all suffixes of maximal seq are also candidates
        for s in range(len(seq)):
            sub = seq[s:]
            slot0 = frame - (sub[0] - 6)
            if slot0 not in (2, 4, 8, 16):
                continue
            slots = [slot0] + [sub[i] - sub[i + 1]
                               for i in range(len(sub) - 1)] + \
                    [sub[-1] - 6 + 4]  # last slot: frame6 -> width?
            # last slot width = frame - (sub[0]-6) - sum(mid) ... recompute:
            slots = [slot0] + [sub[i] - sub[i + 1]
                               for i in range(len(sub) - 1)]
            # slots list length = len(sub)-? ; last param slot:
            # total frame = slot0 + (sub[0]-6); last slot is part of
            # (sub[-2]-6) if len>1 else slot0. Represent slots per param:
            if len(sub) == 1:
                pslots = [frame]
            else:
                pslots = [slot0] + [sub[i] - sub[i + 1]
                                    for i in range(len(sub) - 2)] + \
                         [sub[-2] - 6]
            if any(x not in (2, 4, 8, 16) for x in pslots):
                continue
            if accessed and not set(accessed) <= set(sub):
                continue
            out.append((j + s, tuple(sub), tuple(pslots)))
    # dedupe by seq keeping first start
    seen = {}
    for st, seq, slots in out:
        seen.setdefault(seq, (st, seq, slots))
    return list(seen.values())

stats = collections.Counter()
examples = collections.defaultdict(list)
for r in rows:
    if "procs" not in r:
        continue
    groups = collections.OrderedDict()
    for p in r["procs"]:
        groups.setdefault(p["w10"], []).append(p)
    for w10, items in groups.items():
        words = r["tpl_words"].get(str(w10))
        if not words:
            continue
        # operand word index = (op-4)//2 ; interval per proc from
        # prev proc max op word to next proc min op word
        ranges = []
        for p in items:
            ops = [o for o in p["ops_uniq"] if o >= 4]
            ranges.append(((min(ops) - 4) // 2, (max(ops) - 4) // 2)
                          if ops else None)
        for i, p in enumerate(items):
            if not p["frame"]:
                continue
            lo = 0
            for k in range(i - 1, -1, -1):
                if ranges[k]:
                    lo = ranges[k][1] + 1; break
            hi = len(words)
            for k in range(i + 1, len(items)):
                if ranges[k]:
                    hi = ranges[k][0]; break
            if ranges[i]:
                lo = min(lo, ranges[i][0]); hi = max(hi, ranges[i][1] + 1)
            accessed = []
            for o in p["ops_uniq"]:
                if o >= 4 and (o - 4) // 2 < len(words):
                    fr = words[(o - 4) // 2]
                    if 6 <= fr <= 400 and fr % 2 == 0:
                        accessed.append(fr)
            accessed = sorted(set(accessed))
            cands = candidates(words, lo, hi, p["frame"], accessed)
            uniq_seqs = {c[1] for c in cands}
            cat = "full" if p["full"] else "inc"
            if len(uniq_seqs) == 1:
                seq = next(iter(uniq_seqs))
                if p["np"] and p["nparam"] is not None:
                    if len(seq) == p["nparam"]:
                        stats[(cat, "unique_ok")] += 1
                    else:
                        stats[(cat, "unique_bad")] += 1
                        examples[(cat, "unique_bad")].append(
                            (p["sample"], p["name"], p["frame"], seq,
                             p["nparam"], p["types"]))
                else:
                    stats[(cat, "unique_np_unproven")] += 1
                    examples[(cat, "unique_np_unproven")].append(
                        (p["sample"], p["name"], p["frame"], seq,
                         p["nparam"]))
            elif len(uniq_seqs) > 1:
                stats[(cat, "multi")] += 1
                if cat == "inc":
                    examples[(cat, "multi")].append(
                        (p["sample"], p["name"], p["frame"],
                         sorted(uniq_seqs)[:4], p["nparam"]))
            else:
                stats[(cat, "none")] += 1
                if cat == "inc":
                    examples[(cat, "none")].append(
                        (p["sample"], p["name"], p["frame"], accessed,
                         p["nparam"], p["tile"]))
for k in sorted(stats):
    print(k, stats[k])
for k in sorted(examples):
    print("\n", k)
    for e in examples[k][:12]:
        print("  ", e)
