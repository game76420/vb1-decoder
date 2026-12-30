#!/usr/bin/env python3
"""v34 B 描述子掃描效果模擬: inc unique seq 的槽寬/存取分類分布。"""
import collections, json
rows = json.load(open("work_v34/b_sig_declare/census2_v34.json"))
c1 = json.load(open("work_v34/b_sig_declare/census_v34.json"))
by_frame_map = {}
for r in c1:
    for p in r.get("procs", []):
        by_frame_map[(p["sample"], p["mod"], p["name"])] = p["by_frame"]

def seq_at(words, start, frame):
    seq = []; i = start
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
    if start > 0:
        prev = words[start - 1]
        if prev > seq[0] and prev % 2 == 0 and \
                prev - seq[0] in (2, 4, 8, 16) and prev <= 400:
            return None
    return tuple(seq), tuple(pslots)

stats = collections.Counter(); ex = collections.defaultdict(list)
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
            if p["full"] or not p["frame"]:
                continue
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
                if all(0 <= wi - start < len(seq)
                       and seq[wi - start] == fr
                       for wi, fr in anchors):
                    cands.setdefault(seq, slots)
            if len(cands) != 1:
                stats[("not_unique", len(cands))] += 1
                continue
            seq, slots = next(iter(cands.items()))
            bf = by_frame_map.get((p["sample"], p["mod"], p["name"]), {})
            accessed = {int(k) for k in bf}
            unacc = [fr for fr in seq if fr not in accessed]
            unacc_slots = [slots[seq.index(fr)] for fr in unacc]
            stats[("unique", "np_unproven" if not p["np"] else "np_ok",
                   "comb" if p["comb"] else "nocomb")] += 1
            stats[("unacc_count", len(unacc))] += 1
            stats[("unacc_slots", tuple(unacc_slots))] += 1
            if not unacc:
                ex["all_accessed"].append(
                    (p["sample"], p["name"], seq, slots, p["tile"]))
            if unacc and all(s == 2 for s in unacc_slots):
                ex["unacc_all_slot2"].append(
                    (p["sample"], p["name"], seq, slots))
for k in sorted(stats, key=str):
    print(k, stats[k])
for k, v in ex.items():
    print(k, len(v), v[:8])
