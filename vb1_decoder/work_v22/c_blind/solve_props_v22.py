#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""對齊求解新盲測被未知 prop 阻擋的屬性串流（比照第十六輪
solve_props2 方法）：候選型別試走，評分=走完數+推進量+pid
遞增+值域合理性；唯一最佳且證據足夠才採用，單例不採用。
只靜態分析，不改主檔；產出 proposed_props.json。"""
import collections, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
import vb1_decoder as D  # noqa: E402
import vb1_gui as G  # noqa: E402
RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}
CAND_TYPES = ["u8", "bool", "u16", "i16", "i32", "color", "geom8",
              "geom16", "str", "font", "pic"]


def collect(s):
    exe = os.path.join(ROOT, s["exe_path"])
    rep = D.analyze(exe, os.path.join(ROOT, RT[s["vb_version"]]))
    streams = []
    orig = G._fp_parse_props

    def wrap(stream, cls, want_pos=False):
        streams.append((cls, bytes(stream).hex(), s["name"],
                        s["vb_version"]))
        return orig(stream, cls, want_pos)
    G._fp_parse_props = wrap
    try:
        G.form_preview_data(rep, exe)
    finally:
        G._fp_parse_props = orig
    # 去重（同一串流可能被解析多次）
    seen, out = set(), []
    for cls, hx, name, ver in streams:
        if (cls, hx) not in seen:
            seen.add((cls, hx))
            out.append((cls, hx, name, ver))
    return out


def parse(stream, cls):
    return G._fp_parse_props(stream, cls, want_pos=True)


def err_offset(err, stream):
    if not err:
        return len(stream)
    m = re.search(r"@(\d+)", err)
    return int(m.group(1)) if m else 0


def value_score(typ, val):
    if typ == "str":
        if not isinstance(val, str):
            return -5
        if val == "":
            return 1
        printable = sum(1 for ch in val if 32 <= ord(ch) < 127
                        or ord(ch) in (9, 10, 13))
        return 3 if printable == len(val) else -5
    if typ == "geom8" and isinstance(val, list):
        x, y, w, h = val
        return 3 if (0 <= w <= 30000 and 0 <= h <= 30000
                     and abs(x) <= 30000 and abs(y) <= 30000) else -5
    if typ == "geom16" and isinstance(val, list):
        return 2 if all(abs(v) <= 100000 for v in val) else -5
    if typ == "color" and isinstance(val, int):
        v = val & 0xFFFFFFFF
        return 2 if v <= 0xFFFFFF or 0x80000000 <= v <= 0x80000014 \
            else -3
    if typ == "bool":
        return 2 if val in (0, 255) else -3
    if typ == "font" and isinstance(val, tuple):
        name, size, _flag = val
        ok = name and all(32 <= ord(c) < 127 for c in name) \
            and 1 <= size <= 100
        return 3 if ok else -5
    if typ == "pic" and isinstance(val, tuple):
        return 2 if val[1] >= 0 else -5
    return 0


def evaluate(streams, cls, pid, typ):
    """streams: [(stream_bytes, sample, ver)] 被 (cls,pid) 阻擋者。"""
    G._FP_PROP_TYPES[(cls, pid)] = typ
    score, ok_count, progress = 0.0, 0, []
    try:
        for stream, _name, _ver in streams:
            props, ok, err, positions = parse(stream, cls)
            off = err_offset(err, stream)
            progress.append(off)
            score += (100 if ok else 0) + 10.0 * off / max(len(stream), 1)
            ok_count += 1 if ok else 0
            pids = [p for p in positions if isinstance(p, int)]
            if pids == sorted(pids):
                score += 1
            else:
                score -= 2
            if pid in props:
                score += value_score(typ, props[pid])
            # 下一個未知 pid 合理性：pid 不應倒退太多
            m = re.match(r"unknown .* prop (\d+) @", err or "")
            if m and int(m.group(1)) < pid:
                score -= 3
    finally:
        del G._FP_PROP_TYPES[(cls, pid)]
    return score, ok_count, progress


if __name__ == "__main__":
    src = json.load(open(os.path.join(HERE, "sources.json")))["selected"]
    import multiprocessing as mp
    with mp.Pool(4) as pool:
        all_streams = [row for rows in pool.map(collect, src)
                       for row in rows]
    print("streams", len(all_streams))
    adopted = []
    for round_no in range(80):
        blocked = collections.defaultdict(list)
        for cls, hx, name, ver in all_streams:
            stream = bytes.fromhex(hx)
            _props, ok, err, _pos = parse(stream, cls)
            m = re.match(r"unknown .* prop (\d+) @(\d+)", err or "")
            if not ok and m:
                blocked[(cls, int(m.group(1)))].append(
                    (stream, name, ver))
        if not blocked:
            print("no blocked streams")
            break
        print("round", round_no, "blocked groups", len(blocked),
              "streams", sum(len(v) for v in blocked.values()))
        best = None
        for (cls, pid), rows in sorted(blocked.items()):
            if len(rows) < 2:
                continue
            results = []
            for typ in CAND_TYPES:
                score, okc, prog = evaluate(rows, cls, pid, typ)
                results.append((score, typ, okc, prog))
            results.sort(reverse=True)
            (s1, t1, ok1, _p1), (s2, t2, _ok2, _p2) = results[0], \
                results[1]
            # 採用條件：唯一最佳（邊際 > 每串流 2 分）且至少
            # 一半串流走完或平均推進超過阻擋點
            margin = s1 - s2
            cand = (margin / len(rows), cls, pid, t1, len(rows), ok1,
                    s1, s2, t2,
                    sorted(set(r[1] for r in rows)),
                    sorted(set(r[2] for r in rows)))
            if best is None or cand[0] > best[0]:
                best = cand
        if best is None:
            print("only singleton blocked groups remain:",
                  {k: len(v) for k, v in blocked.items()})
            break
        margin_per, cls, pid, typ, n, okc, s1, s2, t2, samples, vers = \
            best
        print(" best", cls, pid, typ, "n", n, "ok", okc,
              "margin/stream %.2f" % margin_per, "vs", t2, samples)
        if margin_per <= 2.0:
            print(" margin too small, stop (not adopting)")
            # 記錄未採用候選後停止，避免硬套
            adopted.append({"class": cls, "pid": pid, "type": typ,
                            "n": n, "parse_ok": okc, "adopted": False,
                            "reason": "margin/stream %.2f <= 2 vs %s"
                                      % (margin_per, t2),
                            "samples": samples, "versions": vers})
            break
        G._FP_PROP_TYPES[(cls, pid)] = typ
        adopted.append({"class": cls, "pid": pid, "type": typ, "n": n,
                        "parse_ok": okc, "adopted": True,
                        "margin_per_stream": round(margin_per, 2),
                        "runner_up": t2, "samples": samples,
                        "versions": vers})
    # 最終阻擋盤點
    final_blocked = collections.Counter()
    total_ok = 0
    for cls, hx, name, ver in all_streams:
        stream = bytes.fromhex(hx)
        _p, ok, err, _pos = parse(stream, cls)
        if ok:
            total_ok += 1
        else:
            final_blocked[(cls, err)] += 1
    out = {"streams": len(all_streams), "parse_ok_after": total_ok,
           "adopted": adopted,
           "final_blocked": [{"class": k[0], "error": k[1], "n": v}
                             for k, v in final_blocked.most_common()]}
    json.dump(out, open(os.path.join(HERE, "proposed_props.json"), "w"),
              ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1)[:4000])
