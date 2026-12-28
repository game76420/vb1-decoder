#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""VB2/VB3 描述子對應與表單屬性格式原型（第七輪 A 線，只研究）。

只靜態分析，絕不執行樣本/runtime。唯讀重用上層 vb1_decoder.py 的
NE 解析、token 解碼與語意表；不修改解碼器本體。

核心發現（證據見 report.md）：
1. seg3 = 8B header + 64B 全域/模組描述子 + 每模組 56B 程序描述子表。
   NE 重定位 offset = 程序表首筆 + 38（w19，code segment selector 欄）。
   模組描述子在程序表前 64B（多數模組；少數有額外描述子插入）。
2. LOAD/STORE/PROP operand 分類：
   - <0x8000：模組 descriptor heap 內 byte offset（DS 相對），
     身分 = (segment, offset, token 種類/型別)；原變數名不在 exe。
   - 0x8000+index：表單物件索引（0=表單本身推定，1..=控制項清單序），
     可對到控制項真名（模組↔表單由事件參照投票證實）。
   - 0xC000+id：通用屬性/方法 ID（跨樣本重現 0..46 為主），
     get/set 由 token 區分；ID→屬性名未定案，只給身分不冒充真名。
   - 小整數 PROP operand（1..6）：方法 ID（推定）。
   - 0xFFxx：特殊 operand（如 STORE_LOCAL_ADDR 的 0xFFFE）。
3. 表單定義：header 15B + 表單屬性串流 + 控制項記錄鏈
   [01|03][len][00 00 00][index][00][屬性串流]，記錄總長 len+1。
   事件處理器參照 = 串流中 ff<event_index> <proc_desc_off+1 u16>；
   選單事件為 ff01 同格式。由此組出「控制項_事件」推定名，
   並證實模組↔表單對應。
"""
import collections
import glob
import json
import os
import re
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DECODER_DIR = os.path.abspath(os.path.join(HERE, "..", ".."))
BASE = os.path.join(DECODER_DIR, "work_v6")
sys.path.insert(0, DECODER_DIR)
import vb1_decoder as D  # noqa: E402

SAMPLES = []
for _ver in (2, 3):
    for _d in sorted(glob.glob(os.path.join(BASE, "samples", f"vb{_ver}", "*"))):
        _exes = [p for p in glob.glob(os.path.join(_d, "*.EXE"))
                 if os.path.basename(p).upper() not in
                 ("SETUP.EXE", "INSTY.EXE", "ZANTI!05.EXE")]
        if _exes:
            SAMPLES.append((_ver, os.path.basename(_d), sorted(_exes)[0]))

HANDLERS = {}


def handler(ver):
    if ver not in HANDLERS:
        with open(os.path.join(BASE, "runtime", f"VBRUN{ver}00.DLL"),
                  "rb") as f:
            HANDLERS[ver] = D.Vb23Handler(f.read(), ver)
    return HANDLERS[ver]


# ---------------------------------------------------------------- seg3
def parse_seg3(ne, proc_counts):
    """回傳 modules: {seg: {table, module_desc_off, module_words, procs[]}}
    procs[i] = {desc_off, words, code_off, next_code_off}
    以及 seg3 帳目統計。"""
    seg3 = ne.segment_bytes(ne.segments[2]) if len(ne.segments) >= 3 else b""
    rel = {r["target_seg"]: r["off"] - 38
           for r in D._vb23_relocations(ne, ne.segments[2])}
    modules = {}
    desc_owner = {}          # desc_off -> (seg, proc_index)
    for seg_idx, table in sorted(rel.items()):
        cnt = proc_counts.get(seg_idx, 0)
        procs = []
        for i in range(cnt):
            off = table + i * 56
            if off + 56 > len(seg3):
                break
            w = struct.unpack_from("<28H", seg3, off)
            procs.append({"desc_off": off, "words": list(w),
                          "code_off": w[12], "next_code_off": w[18]})
            desc_owner[off] = (seg_idx, i)
        mod_off = table - 64
        mod_words = (list(struct.unpack_from("<32H", seg3, mod_off))
                     if mod_off >= 0 and mod_off + 64 <= len(seg3) else None)
        # 模組描述子有效性：w0=0x16 且 w13=程序數（多數）或 w11 flags 型式
        mod_ok = bool(mod_words) and mod_words[0] == 0x16 and (
            mod_words[13] == cnt or (mod_words[11] & 0x80) != 0)
        modules[seg_idx] = {"table": table, "module_desc_off": mod_off,
                            "module_words": mod_words, "module_ok": mod_ok,
                            "procs": procs}
    # 帳目：header 8 + 全域/額外描述子區 + Σ(64 + procs*56) vs seg3 長
    accounted = 8
    prev_end = 8
    gaps = []
    for seg_idx in sorted(modules, key=lambda s: modules[s]["table"]):
        m = modules[seg_idx]
        gap = (m["table"] - 64) - prev_end
        gaps.append(gap)
        accounted += gap + 64 + len(m["procs"]) * 56
        prev_end = m["table"] + len(m["procs"]) * 56
    tail = len(seg3) - prev_end
    accounted += tail
    return {"seg3_len": len(seg3), "modules": modules,
            "desc_owner": desc_owner, "gaps": gaps, "tail": tail,
            "accounted": accounted}


# ------------------------------------------------------------- 表單解析
def _header_at(blob, i, count, actual):
    return (i + 7 <= actual and blob[i] in (1, 3)
            and blob[i + 2:i + 5] == b"\0\0\0" and blob[i + 6] == 0
            and 0 < blob[i + 5] <= count and blob[i + 1] >= 8)


def parse_control_records(blob, count, actual):
    """控制項記錄鏈 [01|03][len][000000][index][00][stream]，總長 len+1。
    取能鏈出最多記錄的起點（避開圖片資料中的假 header）。"""
    best = []
    starts = [i for i in range(15, max(15, actual - 7))
              if _header_at(blob, i, count, actual)]
    for s in starts[:300]:
        recs, i = [], s
        while i < actual - 7:
            if _header_at(blob, i, count, actual):
                ln = blob[i + 1]
                recs.append({"off": i, "mark": blob[i], "len": ln,
                             "index": blob[i + 5],
                             "stream": blob[i + 7:i + ln + 1]})
                i += ln + 1
            else:
                j = i + 1
                while j < actual - 7 and not _header_at(blob, j, count,
                                                         actual):
                    j += 1
                if j >= actual - 7:
                    break
                i = j
        if len(recs) > len(best):
            best = recs
    return best


def _strings_in(stream):
    out = []
    i = 0
    while i < len(stream) - 2:
        if stream[i] == 0xFF and stream[i + 1] in (0, 3, 4, 9):
            ln = stream[i + 2]
            txt = stream[i + 3:i + 3 + ln]
            if ln and len(txt) == ln and all(32 <= c < 127 for c in txt):
                out.append((i, stream[i + 1], txt.decode("ascii")))
                i += 3 + ln
                continue
        i += 1
    return out


def _geometry(stream):
    """幾何值型式：[04|05|08 ff04|00 ff05] 後接 4×u16 twips（推定
    Left/Top/Width/Height）。回傳第一組合理值或 None。"""
    for i in range(len(stream) - 9):
        if stream[i] in (4, 5) and i + 9 <= len(stream):
            vals = struct.unpack_from("<4H", stream, i + 1)
            if all(0 <= v <= 30000 for v in vals) and vals[2] > 0 \
                    and vals[3] > 0 and sum(1 for v in vals if v) >= 3:
                # 避免把 caption 文字誤認：前一 byte 不應是文字
                if i == 0 or stream[i - 1] < 0x20 or stream[i - 1] == 0:
                    return list(vals)
    return None


def classify_control(stream, event_ff):
    """依串流型式推定控制項類別（推定，明標）。"""
    strs = _strings_in(stream)
    if strs and strs[0][1] == 9:
        return "VBX:" + strs[0][2]
    if strs and strs[0][1] == 4 and strs[0][0] <= 2:
        return "VBX:" + strs[0][2]
    if stream[:2] == b"\x04\xff" and 0x11 in stream:
        return "CommandButton（推定）"
    if stream[:2] == b"\x06\xff":
        return "OptionButton（推定）"
    if stream[:2] == b"\x01\xff":
        return "Label（推定）"
    if stream[:2] == b"\x0b\xff":
        return "Timer（推定）"
    if stream[:2] == b"\x00\xff":
        return "PictureBox（推定）"
    if stream[:2] == b"\x08\xff":
        return "ListBox（推定）"
    return "未知類別"


def event_name(ver, cls, ff_byte, is_menu=False):
    """事件名推定：Command/Option/Menu 的主事件為 Click、Timer 為 Timer
    （有 caption/行為證據）；其餘只報 ff 索引不冒充。"""
    if is_menu:
        return "Click（推定）"
    if cls.startswith("Timer"):
        return "Timer（推定）"
    if cls.startswith(("CommandButton", "OptionButton")):
        return "Click（推定）"
    return f"event_ff{ff_byte:02x}（未定案）"


def parse_forms(ne, ver, desc_owner):
    forms, _proj, _glob, _skip = D._vb23_parse_forms(ne, ver)
    magic = b"\xff\xcc\x2b\x00" if ver == 2 else b"\xff\xcc\x2c\x00"
    out = []
    for res in ne.resources:
        if res["type"] != "RCDATA":
            continue
        blob = ne.resource_bytes(res)
        if blob[:4] != magic:
            continue
        form = next((f for f in forms if f["rcdata_id"] == res["id"]), None)
        if form is None:
            continue
        count = blob[4]
        actual = struct.unpack_from("<I", blob, 5)[0] + 5
        actual = min(actual, len(blob))
        field9 = struct.unpack_from("<H", blob, 9)[0]
        # 表單 caption：表單串流第一個 ff00 字串
        head = blob[15:actual]
        cap = None
        for _i, kind, txt in _strings_in(head[:400]):
            if kind == 0:
                cap = txt
                break
        # 表單幾何：caption 後 05 + 4×u32
        form_geom = None
        m = re.search(rb"\x05(.{16})", head[:300], re.S)
        if m:
            vals = struct.unpack("<4I", m.group(1))
            if all(v <= 60000 for v in vals) and vals[2] > 0:
                form_geom = list(vals)
        recs = parse_control_records(blob, count, actual)
        controls = []
        events = []
        for r in recs:
            idx = r["index"]
            name = (form["controls"][idx - 1]
                    if 1 <= idx <= len(form["controls"]) else None)
            strs = _strings_in(r["stream"])
            caption = next((t for _i, k, t in strs if k == 0), None)
            font = None
            for _m in re.finditer(rb"\x0c(.)([ -~]{3,40})\x00",
                                  r["stream"], re.S):
                if _m.group(1)[0] == len(_m.group(2)):
                    font = _m.group(2).decode("ascii")
                    break
            cls = classify_control(r["stream"], None)
            controls.append({"index": idx, "name": name, "caption": caption,
                             "class_guess": cls,
                             "geometry": _geometry(r["stream"]),
                             "font": font, "record_off": r["off"]})
            for i in range(len(r["stream"]) - 3):
                if r["stream"][i] == 0xFF:
                    v = struct.unpack_from("<H", r["stream"], i + 2)[0]
                    if v - 1 in desc_owner:
                        seg_idx, proc_idx = desc_owner[v - 1]
                        events.append({
                            "form": form["name"], "control_index": idx,
                            "control": name, "class_guess": cls,
                            "ff": r["stream"][i + 1],
                            "event": event_name(ver, cls,
                                                r["stream"][i + 1]),
                            "desc_off": v - 1, "seg": seg_idx,
                            "proc_index": proc_idx, "menu": False})
        # 選單事件：ff01 <desc+1>，鄰近 caption 與 index 標記
        menu_events = []
        for i in range(15, actual - 3):
            if blob[i] == 0xFF and blob[i + 1] == 1:
                v = struct.unpack_from("<H", blob, i + 2)[0]
                if v - 1 in desc_owner and not any(
                        e["desc_off"] == v - 1 and not e["menu"]
                        for e in events):
                    seg_idx, proc_idx = desc_owner[v - 1]
                    # 向前找最近 caption（13 ff03 len text）
                    capm = None
                    for j in range(max(15, i - 40), i):
                        if blob[j] == 0x13 and blob[j + 1] == 0xFF \
                                and blob[j + 2] == 3:
                            ln = blob[j + 3]
                            txt = blob[j + 4:j + 4 + ln]
                            if len(txt) == ln and all(
                                    32 <= c < 127 for c in txt):
                                capm = txt.decode("ascii")
                    if capm is None:
                        continue
                    menu_events.append({
                        "form": form["name"], "control_index": None,
                        "control": None, "caption": capm,
                        "class_guess": "Menu（推定）", "ff": 1,
                        "event": "Click（推定）", "desc_off": v - 1,
                        "seg": seg_idx, "proc_index": proc_idx,
                        "menu": True})
        out.append({"name": form["name"], "rcdata_id": res["id"],
                    "count": count, "actual_len": actual,
                    "field9": field9, "caption": cap,
                    "geometry": form_geom,
                    "controls_named": sum(1 for c in form["controls"] if c),
                    "controls_total": len(form["controls"]),
                    "records": controls, "events": events + menu_events})
    return out


# ---------------------------------------------------------- operand 分類
def descriptor_operand(insn):
    """回傳描述子 operand 值（依 mnemonic 取正確位置），無則 None。"""
    m = insn["mnemonic"] or ""
    ops = insn["operands"]
    if not ops:
        return None
    if m.startswith(("LOAD_ARRAY", "STORE_ARRAY", "GET_PROP_IDX",
                     "SET_PROP_IDX")) and len(ops) >= 2:
        return ops[1]
    return ops[0]


def classify_operand(mnemonic, value):
    if value >= 0xF000:
        return "special_ff"
    if 0xC000 <= value < 0xD000:
        return "prop_id"
    if 0x8000 <= value < 0x9000:
        return "control_index"
    if value < 0x8000:
        if mnemonic in ("PROP_DISPATCH_C", "PROP_DISPATCH_8",
                        "STORE_DESC", "STORE_DESC_B") and value < 0x100:
            return "method_id_small"
        return "heap_offset"
    return "other_tag"


def analyze_sample(ver, name, path):
    with open(path, "rb") as f:
        data = f.read()
    ne = D.NEFile(data, os.path.basename(path))
    h = handler(ver)
    seg_data = {}
    proc_counts = {}
    for seg in ne.segments:
        if seg["index"] < 4:
            continue
        code = ne.segment_bytes(seg)
        insns, desync = D._vb23_decode_segment(code, h, ver)
        procs = D._vb23_split_procs(insns, len(code))
        seg_data[seg["index"]] = {"insns": insns, "procs": procs,
                                  "desync": desync}
        proc_counts[seg["index"]] = len(procs)
    seg3info = parse_seg3(ne, proc_counts)
    forms = parse_forms(ne, ver, seg3info["desc_owner"])

    # 模組↔表單：事件參照投票（證實級），無票者依順序推定
    votes = collections.defaultdict(collections.Counter)
    for form in forms:
        for e in form["events"]:
            votes[e["seg"]][form["name"]] += 1
    seg_form = {}
    for seg_idx, counter in votes.items():
        seg_form[seg_idx] = {"form": counter.most_common(1)[0][0],
                             "votes": dict(counter), "source": "事件參照投票"}
    form_by_name = {f["name"]: f for f in forms}
    # 控制項名清單（由解碼器表單解析）
    forms_raw, _p, _g, _s = D._vb23_parse_forms(ne, ver)
    ctl_names = {f["name"]: f["controls"] for f in forms_raw}

    # operand 量化（分母同 README 第五元件）
    denom = 0
    by_class = collections.Counter()
    true_named = 0          # control_index 對到控制項/表單真名
    identity = 0            # 分類出身分（heap/prop/control/method）
    heap_ids = set()
    prop_ids = collections.Counter()
    ctl_hits = []
    for seg_idx, sd in seg_data.items():
        form_info = seg_form.get(seg_idx)
        controls = (ctl_names.get(form_info["form"], [])
                    if form_info else [])
        for pi, proc in enumerate(sd["procs"]):
            for insn in proc["insns"]:
                if not D._vb23_is_descriptor_op(insn):
                    continue
                denom += 1
                val = descriptor_operand(insn)
                cls = classify_operand(insn["mnemonic"] or "", val)
                by_class[cls] += 1
                if cls == "heap_offset":
                    identity += 1
                    heap_ids.add((seg_idx, val))
                elif cls == "prop_id":
                    identity += 1
                    prop_ids[val - 0xC000] += 1
                elif cls == "method_id_small":
                    identity += 1
                elif cls == "control_index":
                    identity += 1
                    idx = val - 0x8000
                    nm = None
                    if idx == 0 and form_info:
                        nm = form_info["form"]
                    elif 1 <= idx <= len(controls) and controls[idx - 1]:
                        nm = controls[idx - 1]
                    if nm:
                        true_named += 1
                        if len(ctl_hits) < 8:
                            ctl_hits.append({"seg": seg_idx, "index": idx,
                                             "name": nm,
                                             "mnemonic": insn["mnemonic"]})
    events = [e for f in forms for e in f["events"]]
    # 事件命名：控制項真名 + 事件推定名
    event_named = [e for e in events if e["control"]]
    proc_total = sum(proc_counts.values())
    return {
        "sample": name, "version": ver, "exe": os.path.basename(path),
        "seg3_len": seg3info["seg3_len"], "seg3_accounted":
        seg3info["accounted"], "seg3_gaps": seg3info["gaps"],
        "seg3_tail": seg3info["tail"],
        "modules": {str(k): {"table": v["table"],
                             "module_desc_off": v["module_desc_off"],
                             "module_ok": v["module_ok"],
                             "module_w2": (v["module_words"][2]
                                           if v["module_words"] else None),
                             "module_w5_heap_size":
                             (v["module_words"][5]
                              if v["module_words"] else None),
                             "module_w11": (v["module_words"][11]
                                            if v["module_words"] else None),
                             "module_w13_procs":
                             (v["module_words"][13]
                              if v["module_words"] else None),
                             "procs": len(v["procs"])}
                    for k, v in sorted(seg3info["modules"].items())},
        "proc_total": proc_total,
        "descriptor_denom": denom, "by_class": dict(by_class),
        "true_named": true_named, "identity_mapped": identity,
        "heap_distinct": len(heap_ids),
        "prop_ids": {str(k): v for k, v in sorted(prop_ids.items())},
        "control_hits_sample": ctl_hits,
        "seg_form": {str(k): v for k, v in sorted(seg_form.items())},
        "forms": [{k: v for k, v in f.items() if k != "records"} |
                  {"records_parsed": len(f["records"]),
                   "records_caption": sum(1 for r in f["records"]
                                          if r["caption"]),
                   "records_geometry": sum(1 for r in f["records"]
                                           if r["geometry"]),
                   "records_font": sum(1 for r in f["records"]
                                       if r["font"])}
                  for f in forms],
        "events_total": len(events),
        "events_named_control": len(event_named),
        "events_distinct_procs": len({e["desc_off"] for e in events}),
        "events_sample": events[:12],
    }


def main():
    results = [analyze_sample(ver, name, path)
               for ver, name, path in SAMPLES]
    tot = collections.Counter()
    for r in results:
        tot["denom"] += r["descriptor_denom"]
        tot["true_named"] += r["true_named"]
        tot["identity"] += r["identity_mapped"]
        tot["procs"] += r["proc_total"]
        tot["events"] += r["events_total"]
        tot["events_named"] += r["events_named_control"]
        tot["events_procs"] += r["events_distinct_procs"]
        for k, v in r["by_class"].items():
            tot["class_" + k] += v
        for f in r["forms"]:
            tot["forms"] += 1
            tot["form_caption"] += 1 if f["caption"] else 0
            tot["form_geometry"] += 1 if f["geometry"] else 0
            tot["ctl_count"] += f["count"]
            tot["ctl_records"] += f["records_parsed"]
            tot["ctl_caption"] += f["records_caption"]
            tot["ctl_geometry"] += f["records_geometry"]
            tot["ctl_font"] += f["records_font"]
    summary = {"samples": len(results), **dict(tot)}
    out = {"summary": summary, "results": results}
    out_path = os.path.join(HERE, "proto_output.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(f"樣本 {summary['samples']} 支，程序 {tot['procs']}")
    print(f"描述子分母 {tot['denom']}，真名對應 {tot['true_named']} "
          f"({tot['true_named']/tot['denom']:.2%})，身分對應 "
          f"{tot['identity']} ({tot['identity']/tot['denom']:.2%})")
    print("operand 分類:", {k[6:]: v for k, v in sorted(tot.items())
                            if k.startswith("class_")})
    print(f"事件參照 {tot['events']}（控制項真名 {tot['events_named']}，"
          f"相異程序 {tot['events_procs']}）")
    print(f"表單 {tot['forms']}（caption {tot['form_caption']}，"
          f"幾何 {tot['form_geometry']}），控制項記錄 "
          f"{tot['ctl_records']}/{tot['ctl_count']}（caption "
          f"{tot['ctl_caption']}，幾何 {tot['ctl_geometry']}，"
          f"font {tot['ctl_font']}）")
    for r in results:
        print(f" VB{r['version']} {r['sample']}: 分母{r['descriptor_denom']} "
              f"真名{r['true_named']} 身分{r['identity_mapped']} "
              f"事件{r['events_total']}(真名{r['events_named_control']}) "
              f"表單{len(r['forms'])}")
    print("輸出:", out_path)


if __name__ == "__main__":
    main()
