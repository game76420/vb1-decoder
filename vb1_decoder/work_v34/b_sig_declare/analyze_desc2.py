#!/usr/bin/env python3
"""v34 B 描述子掃描 v2: 已存取 operand word index 錨定 seq 起點;
無存取者用區間+maximal run。GT 驗證。"""
import collections, json
rows = json.load(open("work_v34/b_sig_declare/census2_v34.json"))

def seq_at(words, start, frame):
    """words[start] 起參數 seq 是否成立 -> (seq, slots) 或 None。
    seq 正偶數遞減至 6, 槽寬 in {2,4,8,16}, 總和=frame,
    且 seq 後一 word 不是參數延續 (maximal 右界由 6 定義)。"""
    seq = []
    i = start
    while i < len(words):
        w = words[i]
        if w < 6 or w % 2 or w > 400:
            return None
        if seq and not (seq[-1] > w and seq[-1] - w in (2, 4, 8, 16)):
            return None
        seq.append(w); i += 1
        if w == 6:
            break
    else:
        return None
    if not seq or seq[-1] != 6:
        return None
    if len(seq) == 1:
        pslots = [frame]
    else:
        slot0 = frame - (seq[0] - 6)
        pslots = [slot0] + [seq[k] - seq[k + 1]
                            for k in range(len(seq) - 2)] + [seq[-2] - 6]
    if any(x not in (2, 4) for x in pslots):
        return None
    # maximal left: prev word must not extend seq
    if start > 0:
        prev = words[start - 1]
        if prev > seq[0] and prev % 2 == 0 and \
                prev - seq[0] in (2, 4, 8, 16) and prev <= 400:
            return None
    return tuple(seq), tuple(pslots)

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
        ranges = []
        for p in items:
            ops = [o for o in p["ops_uniq"] if o >= 4]
            ranges.append(((min(ops) - 4) // 2, (max(ops) - 4) // 2)
                          if ops else None)
        for i, p in enumerate(items):
            if not p["frame"]:
                continue
            # accessed param anchors: (word_idx, frame)
            anchors = []
            for o in p["ops_uniq"]:
                if o >= 4 and (o - 4) // 2 < len(words):
                    fr = words[(o - 4) // 2]
                    if 6 <= fr <= 400 and fr % 2 == 0:
                        anchors.append(((o - 4) // 2, fr))
            anchors = sorted(set(anchors))
            lo = 0
            for k in range(i - 1, -1, -1):
                if ranges[k]:
                    lo = ranges[k][1] + 1; break
            hi = len(words)
            for k in range(i + 1, len(items)):
                if ranges[k]:
                    hi = ranges[k][0]; break
            cands = {}
            for start in range(lo, hi):
                got = seq_at(words, start, p["frame"])
                if not got:
                    continue
                seq, slots = got
                # anchors must lie on seq positions
                ok = True
                for wi, fr in anchors:
                    pos = wi - start
                    if not (0 <= pos < len(seq)) or seq[pos] != fr:
                        ok = False; break
                if ok:
                    cands.setdefault(seq, (start, slots))
            cat = "full" if p["full"] else "inc"
            sub = "anchored" if anchors else "noaccess"
            if len(cands) == 1:
                seq = next(iter(cands))
                if p["np"] and p["nparam"] is not None:
                    key = (cat, sub, "unique_ok" if len(seq) == p["nparam"]
                           else "unique_bad")
                    stats[key] += 1
                    if key[2] == "unique_bad":
                        examples[key].append(
                            (p["sample"], p["name"], p["frame"], seq,
                             p["nparam"], p["types"], anchors))
                else:
                    stats[(cat, sub, "unique_np_unproven")] += 1
                    examples[(cat, sub, "unique_np_unproven")].append(
                        (p["sample"], p["name"], p["frame"], seq,
                         p["nparam"]))
            elif len(cands) > 1:
                stats[(cat, sub, "multi")] += 1
                if cat == "inc":
                    examples[(cat, sub, "multi")].append(
                        (p["sample"], p["name"], p["frame"],
                         sorted(cands)[:4], p["nparam"]))
            else:
                stats[(cat, sub, "none")] += 1
                if cat == "inc":
                    examples[(cat, sub, "none")].append(
                        (p["sample"], p["name"], p["frame"], anchors,
                         p["nparam"], p["tile"]))
for k in sorted(stats):
    print(k, stats[k])
for k in sorted(examples):
    print("\n", k, len(examples[k]))
    for e in examples[k][:10]:
        print("  ", e)
