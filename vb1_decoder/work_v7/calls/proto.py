#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""VB 解碼器第七輪 B 線原型：VB2/VB3 呼叫對應與 Declare 記錄量化。

只研究、不改解碼器本體：唯讀 import vb1_decoder.py 的 NE 解析 / token 解碼 /
seg3 描述子分組函式。樣本與 runtime 只做靜態分析，絕不執行。

量化口徑：
  A. 第六輪原口徑重現（README 第六元件）：VB2 CALL_PROC 家族
     {55F6,55F9,55C0} operand[1] 對到 seg3 程序描述子者計分子；
     VB3 CALL_DESC4 家族 {00CC,006A,0609,050F,0481,024A,0425,007E}
     operand[1] 對到 seg3 程序描述子者計分子。
  B. 修正後真呼叫家族（runtime handler 反組譯證實）：
     VB2 {55F6 直 A, 55F9 直 B, 55C0 間接}；VB3 {62DD 直 A, 62E0 直 B,
     62A7 間接}。operand 皆 4 bytes [operand0][operand1]；直呼叫
     operand1 = seg3 描述子位址，間接 operand1 = 模組資料區 slot 偏移。
     直呼叫目標分三類：程序描述子 / 外部(Declare)描述子 / 其他。
  C. Declare：seg3 外部描述子掃描（w7 低 byte=0x0C、w27=0x0100、
     w6 in {1,0x102,0x202,0x402,0x602,0x702,0x801}）與 RCDATA id2
     字串池解析（[len u8][name][link u16][00] 串列，DLL 名以 '.' 結尾或
     含 .DLL 者為 DLL、其後函式名歸屬該 DLL，直到下一個 DLL）。
     池 link 與外部描述子 w23 對照量化。

輸出 output.json（完整）與 output.txt（摘要表），同目錄。
"""
import collections
import json
import os
import struct
import sys

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, BASE)
import vb1_decoder as D  # noqa: E402  唯讀使用，不修改

VB2_SAMPLES = [
    ("hangem", "HANGEM.EXE"), ("ball-climber", "BALLCLIM.EXE"),
    ("four-seasons", "FS.EXE"), ("double-match", "DBLMATCH.EXE"),
    ("neural-ned", "NEDWORLD.EXE"), ("zanti", "ZANTI05.EXE"),
    ("kings-corners", "KINGCORN.EXE"), ("icicle-solitaire", "ICICLE.EXE"),
]
VB3_SAMPLES = [
    ("cyberspace-crossword", "3DXWD.EXE"), ("bogle", "BOGLE.EXE"),
    ("noisy-video-poker", "NOISY.EXE"), ("game-of-the-amazons", "AMAZONS.EXE"),
    ("accordion-solitaire", "ACCORD.EXE"), ("swatm", "SWATM.EXE"),
    ("wintriv", "WINTRIV.EXE"), ("bcryp", "BCRYP.EXE"),
]

# 第六輪原口徑
OLD_CALL = {
    2: {0x55F6, 0x55F9, 0x55C0},
    3: {0x00CC, 0x006A, 0x0609, 0x050F, 0x0481, 0x024A, 0x0425, 0x007E},
}
# handler 證實的真呼叫家族
DIRECT_A = {2: 0x55F6, 3: 0x62DD}
DIRECT_B = {2: 0x55F9, 3: 0x62E0}
INDIRECT = {2: 0x55C0, 3: 0x62A7}
# VB3 第六輪 CALL_DESC4 家族（實為陣列元素存取）+ 同家族 00E0
ARRAY_FAMILY_VB3 = [0x00CC, 0x006A, 0x0609, 0x050F, 0x0481, 0x024A,
                    0x0425, 0x007E, 0x00E0]
EXT_W6 = {1, 0x102, 0x202, 0x402, 0x602, 0x702, 0x801}


def words(seg3, off):
    return struct.unpack_from("<28H", seg3, off)


def scan_proc_records(seg3, ver):
    """seg3 程序描述子全掃描：56B 記錄、w11=self+1、w7 低 byte=0x34、
    w20=0x0FFD(VB2)/0x0FFE(VB3)。回傳 {off: words}。"""
    want20 = 0x0FFD if ver == 2 else 0x0FFE
    out = {}
    for off in range(0, len(seg3) - 55, 2):
        w = words(seg3, off)
        if w[11] == off + 1 and (w[7] & 0xFF) == 0x34 and w[20] == want20:
            out[off] = w
    return out


def scan_ext_records(seg3):
    """seg3 外部(Declare)描述子掃描：w7 低 byte=0x0C、w27=0x0100、
    w6 屬已知集合、w11==w10（模組基底）。回傳 {off: words}。"""
    out = {}
    for off in range(0, len(seg3) - 55, 2):
        w = words(seg3, off)
        if (w[7] & 0xFF) == 0x0C and w[27] == 0x0100 and w[6] in EXT_W6 \
                and w[11] == w[10]:
            out[off] = w
    return out


def module_record_offsets(ne, seg3, seg_data, ver):
    """每 code segment 的程序描述子 offset 集合（同/跨模組判定，推定）。
    VB2 用解碼器分組；VB3 用 reloc 表起點-36 起算 proc_count 筆
    （第六輪表起點比真記錄起點晚 36 bytes）。"""
    result = {}
    if ver == 2:
        groups = D._vb23_seg3_vb2(seg3, [len(p) for _, _, p in seg_data])
        for (seg, _, _), g in zip(seg_data, groups):
            result[seg["index"]] = {d["desc_off"] for d in g}
    else:
        desc_by = D._vb23_seg3_vb3(ne)
        for seg, _, procs in seg_data:
            ds = desc_by.get(seg["index"], [])
            if ds:
                start = ds[0]["desc_off"] - 36
                result[seg["index"]] = {start + 56 * i
                                        for i in range(len(procs))}
            else:
                result[seg["index"]] = set()
    return result


def parse_declare_pool(blob):
    """解析 id2 Declare 字串池：尋找 [len u8][name][link u16][00] 串列。
    DLL 名判定：以 '.' 結尾或含 '.dll'（不分大小寫）。回傳
    {pool_start, records:[{off,name,link,is_dll}], dlls, functions}。
    找不到合法串列回傳 None。"""
    best = None
    for start in range(0, len(blob) - 8):
        recs = []
        pos = start
        while pos + 1 <= len(blob):
            ln = blob[pos]
            if ln < 2 or ln > 40 or pos + 1 + ln + 3 > len(blob):
                break
            name_b = blob[pos + 1:pos + 1 + ln]
            if not all(32 <= b < 127 for b in name_b):
                break
            name = name_b.decode("latin1")
            if not all(c.isalnum() or c in "._" for c in name):
                break
            link = struct.unpack_from("<H", blob, pos + 1 + ln)[0]
            is_dll = name.endswith(".") or ".dll" in name.lower()
            recs.append({"off": pos, "name": name, "link": link,
                         "is_dll": is_dll})
            pos += 1 + ln + 3
            if link == 0x48:  # 池尾哨兵 link（觀測值）
                break
        # 合法池：至少 1 DLL + 1 函式，且首筆為 DLL
        if len(recs) >= 2 and recs[0]["is_dll"] and \
                any(not r["is_dll"] for r in recs):
            if best is None or len(recs) > len(best["records"]):
                best = {"pool_start": start, "records": recs}
    if best is None:
        return None
    dlls, funcs, cur = [], [], None
    for r in best["records"]:
        if r["is_dll"]:
            cur = r["name"]
            dlls.append(r["name"])
        else:
            funcs.append({"dll": cur, "name": r["name"],
                          "off": r["off"], "link": r["link"]})
    best["dlls"] = dlls
    best["functions"] = funcs
    return best


def analyze(ver, name, exe, handler):
    path = os.path.join(BASE, "work_v6", "samples", f"vb{ver}", name, exe)
    data = open(path, "rb").read()
    ne = D.NEFile(data, exe)
    seg3 = ne.segment_bytes(ne.segments[2])
    seg_data = []
    for seg in [s for s in ne.segments if s["index"] >= 4]:
        code = ne.segment_bytes(seg)
        ins, _des = D._vb23_decode_segment(code, handler, ver)
        procs = D._vb23_split_procs(ins, len(code))
        seg_data.append((seg, ins, procs))

    proc_recs = scan_proc_records(seg3, ver)
    ext_recs = scan_ext_records(seg3)
    mod_recs = module_record_offsets(ne, seg3, seg_data, ver)
    # 第六輪 desc_off 集合（VB3 比真記錄起點晚 36 bytes），舊口徑重現用
    if ver == 2:
        old_desc = set().union(*mod_recs.values()) if mod_recs else set()
    else:
        old_desc = {d["desc_off"] for ds in D._vb23_seg3_vb3(ne).values()
                    for d in ds}

    old_total = old_match = 0
    direct = collections.Counter()       # proc_same/proc_cross/ext/other
    direct_by_token = {}
    indirect_slots = collections.Counter()  # (seg, slot) -> n
    indirect_op0 = collections.Counter()
    array_counts = collections.Counter()
    array_op0 = collections.Counter()
    op0_vs_w7hi = collections.Counter()  # 直呼叫程序目標 op0 與 w7 高 byte
    ext_direct_targets = collections.Counter()

    for seg, ins, _procs in seg_data:
        for i in ins:
            tok, ops = i["token"], i["operands"]
            if tok in OLD_CALL[ver]:
                old_total += 1
                if len(ops) >= 2 and ops[1] in old_desc:
                    old_match += 1
            if ver == 3 and tok in ARRAY_FAMILY_VB3:
                array_counts[tok] += 1
                if ops:
                    array_op0[ops[0]] += 1
            if tok in (DIRECT_A[ver], DIRECT_B[ver]):
                key = "A" if tok == DIRECT_A[ver] else "B"
                bt = direct_by_token.setdefault(key, collections.Counter())
                target = ops[1] if len(ops) >= 2 else None
                if target in proc_recs:
                    same = target in mod_recs.get(seg["index"], set())
                    cat = "proc_same" if same else "proc_cross"
                    w7hi = proc_recs[target][7] >> 8
                    op0_vs_w7hi[(ops[0], w7hi)] += 1
                elif target in ext_recs:
                    cat = "ext"
                    ext_direct_targets[target] += 1
                else:
                    cat = "other"
                direct[cat] += 1
                bt[cat] += 1
                bt["total"] += 1
            elif tok == INDIRECT[ver]:
                indirect_slots[(seg["index"], ops[1])] += 1
                indirect_op0[ops[0]] += 1

    id2 = [r for r in ne.resources
           if r["type"] == "RCDATA" and r["id"] == 2]
    pool = parse_declare_pool(ne.resource_bytes(id2[0])) if id2 else None

    # 池 link 與 ext w23 對照
    ext_w23 = {w[23] for w in ext_recs.values()}
    link_match = link_nonzero = 0
    if pool:
        for r in pool["records"]:
            if r["link"] not in (0, 0x48):
                link_nonzero += 1
                if r["link"] in ext_w23:
                    link_match += 1

    return {
        "ver": ver, "name": name, "exe": exe,
        "procs": sum(len(p) for _, _, p in seg_data),
        "proc_records_scan": len(proc_recs),
        "ext_records": len(ext_recs),
        "ext_offsets": sorted(ext_recs),
        "ext_w6": {hex(k): v for k, v in collections.Counter(
            w[6] for w in ext_recs.values()).items()},
        "ext_w7hi": {str(k): v for k, v in collections.Counter(
            w[7] >> 8 for w in ext_recs.values()).items()},
        "old_denominator": old_total, "old_matched": old_match,
        "direct": dict(direct),
        "direct_by_token": {k: dict(v) for k, v in direct_by_token.items()},
        "direct_total": sum(direct.values()),
        "indirect_total": sum(indirect_slots.values()),
        "indirect_distinct_slots": len(indirect_slots),
        "indirect_slots": {f"seg{s}:{slot}": n for (s, slot), n
                           in sorted(indirect_slots.items())},
        "ext_direct_targets": {str(k): v for k, v in
                               sorted(ext_direct_targets.items())},
        "array_family": {hex(k): v for k, v in sorted(array_counts.items())},
        "array_op0": {str(k): v for k, v in sorted(array_op0.items())},
        "op0_eq_w7hi_half": sum(n for (op0, hi), n in op0_vs_w7hi.items()
                                if hi == 2 * op0),
        "op0_w7hi_total": sum(op0_vs_w7hi.values()),
        "declare_pool": None if pool is None else {
            "pool_start": pool["pool_start"],
            "dlls": pool["dlls"],
            "functions": pool["functions"],
            "records": pool["records"],
        },
        "link_nonzero": link_nonzero, "link_match_ext_w23": link_match,
    }


def main():
    results = []
    for ver, samples in [(2, VB2_SAMPLES), (3, VB3_SAMPLES)]:
        rt = open(os.path.join(BASE, "work_v6", "runtime",
                               f"VBRUN{ver}00.DLL"), "rb").read()
        handler = D.Vb23Handler(rt, ver)
        for name, exe in samples:
            results.append(analyze(ver, name, exe, handler))

    out_dir = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(out_dir, "output.json"), "w",
              encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=1)

    lines = []
    for ver in (2, 3):
        rs = [r for r in results if r["ver"] == ver]
        lines.append(f"\n=== VB{ver}（{len(rs)} 支） ===")
        lines.append(f"{'sample':26s} {'procs':>5} {'old分母':>7} {'old分子':>7} "
                     f"{'直A':>4} {'直B':>4} {'程序同':>6} {'程序跨':>6} "
                     f"{'外部':>4} {'其他':>4} {'間接':>4} {'ext記錄':>7} "
                     f"{'Declare函式':>11}")
        for r in rs:
            d = r["direct"]
            lines.append(
                f"{r['name']:26s} {r['procs']:5d} {r['old_denominator']:7d} "
                f"{r['old_matched']:7d} "
                f"{r['direct_by_token'].get('A', {}).get('total', 0):4d} "
                f"{r['direct_by_token'].get('B', {}).get('total', 0):4d} "
                f"{d.get('proc_same', 0):6d} {d.get('proc_cross', 0):6d} "
                f"{d.get('ext', 0):4d} {d.get('other', 0):4d} "
                f"{r['indirect_total']:4d} {r['ext_records']:7d} "
                f"{len(r['declare_pool']['functions']) if r['declare_pool'] else 0:11d}")
        tot = lambda k: sum(r[k] for r in rs)  # noqa: E731
        dtot = collections.Counter()
        for r in rs:
            dtot.update(r["direct"])
        lines.append(
            f"合計: procs={tot('procs')} 程序記錄掃描={tot('proc_records_scan')} "
            f"舊口徑 {tot('old_matched')}/{tot('old_denominator')} "
            f"直呼叫={tot('direct_total')}（程序同模組={dtot['proc_same']} "
            f"跨模組={dtot['proc_cross']} 外部={dtot['ext']} 其他={dtot['other']}） "
            f"間接={tot('indirect_total')}（相異slot={tot('indirect_distinct_slots')}） "
            f"ext記錄={tot('ext_records')} "
            f"Declare函式={sum(len(r['declare_pool']['functions']) if r['declare_pool'] else 0 for r in rs)} "
            f"link非零={tot('link_nonzero')} link=w23={tot('link_match_ext_w23')} "
            f"op0=w7hi/2 {tot('op0_eq_w7hi_half')}/{tot('op0_w7hi_total')}")
        if ver == 3:
            arr = collections.Counter()
            aop0 = collections.Counter()
            for r in rs:
                arr.update({int(k, 16): v for k, v in r["array_family"].items()})
                aop0.update({int(k): v for k, v in r["array_op0"].items()})
            lines.append("VB3 陣列家族 token 次數: " +
                         ", ".join(f"{k:04X}={v}" for k, v in sorted(arr.items())) +
                         f"；operand0 分佈: {dict(sorted(aop0.items()))}")
    text = "\n".join(lines) + "\n"
    with open(os.path.join(out_dir, "output.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
