def _vb23_declare_strings(global_blob):
    """id2 Declare 池內的 DLL/函式名（第七輪池格式定案，見
    _vb23_parse_declare_pool）；無池回傳 []。保留相容介面。"""
    pool = _vb23_parse_declare_pool(global_blob)
    if not pool:
        return []
    out = []
    for r in pool["records"]:
        if r["name"] not in out:
            out.append(r["name"])
    return out


# --- 第七輪：seg3 描述子（重定位定錨，VB2/VB3 統一 56B 記錄）---
# 證據：work_v7/descriptor/report.md、work_v7/calls/report.md。
# seg3 = 8B header + 64B 全域/模組描述子 + 每模組 56B 程序描述子表；
# NE 重定位 offset = 程序表首筆 + 38（w19 code segment selector 欄）。
# 程序記錄判準 w11=self+1、w7 低 byte=0x34、w20=0x0FFD/0x0FFE；
# 外部（Declare）記錄判準 w7 低 byte=0x0C、w27=0x0100、w11=w10、
# w6 屬已知集合。第六輪 VB3 表起點比真記錄起點晚 36 bytes，本輪修正。

_VB23_EXT_W6 = {1, 0x102, 0x202, 0x402, 0x602, 0x702, 0x801}
# 陣列元素存取家族（handler 證實，非呼叫；VB2/VB3 共用低位址）
VB23_ARRAY_TOKENS = {0x006A, 0x007E, 0x00CC, 0x00E0, 0x024A, 0x0425,
                     0x0481, 0x050F, 0x0609}
VB23_DIRECT_CALL_TOKENS = {2: {0x55F6, 0x55F9}, 3: {0x62DD, 0x62E0}}
VB23_INDIRECT_CALL_TOKEN = {2: 0x55C0, 3: 0x62A7}


def _vb23_scan_seg3_records(seg3, version):
    """全掃描 seg3 程序/外部描述子記錄。回傳 (proc_recs, ext_recs)，
    皆 {desc_off: words list}。"""
    want20 = 0x0FFD if version == 2 else 0x0FFE
    proc_recs, ext_recs = {}, {}
    for off in range(0, len(seg3) - 55, 2):
        w = struct.unpack_from("<28H", seg3, off)
        if w[11] == off + 1 and (w[7] & 0xFF) == 0x34 and w[20] == want20:
            proc_recs[off] = list(w)
        elif (w[7] & 0xFF) == 0x0C and w[27] == 0x0100 \
                and w[6] in _VB23_EXT_W6 and w[11] == w[10]:
            ext_recs[off] = list(w)
    return proc_recs, ext_recs


def _vb23_parse_seg3(ne, version, proc_counts):
    """回傳 dict：modules {seg: {table, module_desc_off, module_ok,
    module_words, procs[{desc_off, code_off, next_code_off, words}]}},
    desc_owner {desc_off: (seg, proc_index)}, proc_records, ext_records。
    proc_counts: {segment: 程序數}。"""
    seg3 = ne.segment_bytes(ne.segments[2]) if len(ne.segments) >= 3 else b""
    proc_recs, ext_recs = _vb23_scan_seg3_records(seg3, version)
    rel = {}
    if len(ne.segments) >= 3:
        for r in _vb23_relocations(ne, ne.segments[2]):
            rel[r["target_seg"]] = r["off"] - 38
    modules, desc_owner = {}, {}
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
                     if 0 <= mod_off and mod_off + 64 <= len(seg3) else None)
        # 模組描述子有效性：w0=0x16 且（w13=程序數或 w11 flags 型式）；
        # 少數模組前有額外描述子插入（VBX/UDT/Declare 推定），明標異常。
        mod_ok = bool(mod_words) and mod_words[0] == 0x16 and (
            mod_words[13] == cnt or (mod_words[11] & 0x80) != 0)
        modules[seg_idx] = {"table": table, "module_desc_off": mod_off,
                            "module_words": mod_words, "module_ok": mod_ok,
                            "procs": procs}
    return {"seg3_len": len(seg3), "modules": modules,
            "desc_owner": desc_owner, "proc_records": proc_recs,
            "ext_records": ext_recs}


def _vb23_seg3_vb2(seg3, proc_counts):
    """相容介面（第六輪）：以程序記錄掃描分組。proc_counts 為各模組
    程序數清單。第七輪主流程改用 _vb23_parse_seg3（重定位定錨）。"""
    proc_recs, _ = _vb23_scan_seg3_records(seg3, 2)
    offs = sorted(proc_recs)
    groups, pos = [], 0
    for cnt in proc_counts:
        cur = []
        for off in offs[pos:pos + cnt]:
            w = proc_recs[off]
            cur.append({"desc_off": off, "code_off": w[12],
                        "next_code_off": w[18], "words": w})
        pos += cnt
        groups.append(cur)
    return groups


def _vb23_seg3_vb3(ne):
    """相容介面（第六輪簽名）：回傳 {code_segment: [程序描述子]}，
    第七輪已修正記錄起點（第六輪晚 36 bytes）。"""
    info = _vb23_parse_seg3(ne, 3, {})
    seg3 = ne.segment_bytes(ne.segments[2]) if len(ne.segments) >= 3 else b""
    out = {}
    for seg_idx, mod in info["modules"].items():
        descs = []
        # 筆數未知時掃到判準不符為止（上限防呆）
        for i in range(4096):
            off = mod["table"] + i * 56
            if off not in info["proc_records"]:
                break
            w = info["proc_records"][off]
            descs.append({"desc_off": off, "code_off": w[12],
                          "next_code_off": w[18], "words": w})
        out[seg_idx] = descs
    return out


def _vb23_relocations(ne, seg):
    """NE 重定位表：緊跟 segment 資料之後（flags & 0x100）。"""
    if not (seg["flags"] & 0x0100):
        return []
    p = seg["file_off"] + seg["length"]
    if p + 2 > len(ne.data):
        return []
    cnt = struct.unpack_from("<H", ne.data, p)[0]
    out = []
    for i in range(cnt):
        if p + 2 + i * 8 + 8 > len(ne.data):
            break
        typ, flg, off, tgt, ordv = struct.unpack_from(
            "<BBHHH", ne.data, p + 2 + i * 8)
        out.append({"type": typ, "flags": flg, "off": off,
                    "target_seg": tgt, "ord": ordv})
    return out


# --- 第七輪：Declare 字串池（id2）---
def _vb23_parse_declare_pool(blob):
    """解析 id2 Declare 字串池：[len u8][name][link u16][00] 串列；
    DLL 名以 '.' 結尾或含 .DLL，其後函式名歸屬該 DLL 直到下一個 DLL；
    池尾哨兵 link=0x48。回傳 {pool_start, records, dlls, functions}
    或 None。逐參數型別/Alias 欄位未解（不冒充）。"""
    if not blob:
        return None
    best = None
    for start in range(0, len(blob) - 8):
        recs, pos = [], start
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
            if link == 0x48:
                break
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


# --- 第七輪：表單屬性/控制項記錄/事件參照 ---
def _vb23_form_strings(stream):
    out, i = [], 0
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


def _vb23_control_geometry(stream):
    """幾何型式 [04|05] 後接 4×u16 twips（推定 Left/Top/Width/Height）。"""
    for i in range(len(stream) - 9):
        if stream[i] in (4, 5) and i + 9 <= len(stream):
            vals = struct.unpack_from("<4H", stream, i + 1)
            if all(0 <= v <= 30000 for v in vals) and vals[2] > 0 \
                    and vals[3] > 0 and sum(1 for v in vals if v) >= 3:
                if i == 0 or stream[i - 1] < 0x20 or stream[i - 1] == 0:
                    return list(vals)
    return None


def _vb23_classify_control(stream):
    """依串流型式推定控制項類別（推定，明標）。"""
    strs = _vb23_form_strings(stream)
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


def _vb23_event_name(cls, ff_byte, is_menu=False):
    """事件名推定（caption/類別/行為證據）；參照到哪個程序是已證實，
    事件名本身推定，明標。"""
    if is_menu:
        return "Click"
    if cls.startswith("Timer"):
        return "Timer"
    if cls.startswith(("CommandButton", "OptionButton")):
        return "Click"
    return f"event_ff{ff_byte:02x}"


def _vb23_parse_form_details(ne, version, forms, desc_owner):
    """為 forms 補 caption/幾何/控制項記錄/事件參照（原地更新並回傳）。
    控制項記錄鏈 [01|03][len][00 00 00][index][00][串流]，總長 len+1；
    事件參照 = 串流中 ff<event_index> <proc_desc_off+1 u16>；
    選單事件 ff01 同格式（caption 鄰近抽出，控制項名未對到）。"""
    magic = b"\xff\xcc\x2b\x00" if version == 2 else b"\xff\xcc\x2c\x00"
    by_id = {f["rcdata_id"]: f for f in forms}
    for res in ne.resources:
        if res["type"] != "RCDATA":
            continue
        blob = ne.resource_bytes(res)
        if blob[:4] != magic or res["id"] not in by_id:
            continue
        form = by_id[res["id"]]
        count = blob[4] if len(blob) > 4 else 0
        actual = struct.unpack_from("<I", blob, 5)[0] + 5 \
            if len(blob) >= 9 else len(blob)
        actual = min(actual, len(blob))
        form["field9"] = struct.unpack_from("<H", blob, 9)[0] \
            if len(blob) >= 11 else None
        head = blob[15:actual]
        form["caption"] = next(
            (t for _i, k, t in _vb23_form_strings(head[:400]) if k == 0),
            None)
        form_geom = None
        m = re.search(rb"\x05(.{16})", head[:300], re.S)
        if m:
            vals = struct.unpack("<4I", m.group(1))
            if all(v <= 60000 for v in vals) and vals[2] > 0:
                form_geom = list(vals)
        form["geometry"] = form_geom

        def header_at(i):
            return (i + 7 <= actual and blob[i] in (1, 3)
                    and blob[i + 2:i + 5] == b"\0\0\0" and blob[i + 6] == 0
                    and 0 < blob[i + 5] <= count and blob[i + 1] >= 8)

        best = []
        starts = [i for i in range(15, max(15, actual - 7)) if header_at(i)]
        for s in starts[:300]:
            recs, i = [], s
            while i < actual - 7:
                if header_at(i):
                    ln = blob[i + 1]
                    recs.append({"off": i, "mark": blob[i], "len": ln,
                                 "index": blob[i + 5],
                                 "stream": blob[i + 7:i + ln + 1]})
                    i += ln + 1
                else:
                    j = i + 1
                    while j < actual - 7 and not header_at(j):
                        j += 1
                    if j >= actual - 7:
                        break
                    i = j
            if len(recs) > len(best):
                best = recs
        controls, events = [], []
        for r in best:
            idx = r["index"]
            name = (form["controls"][idx - 1]
                    if 1 <= idx <= len(form["controls"]) else None)
            strs = _vb23_form_strings(r["stream"])
            caption = next((t for _i, k, t in strs if k == 0), None)
            font = None
            for fm in re.finditer(rb"\x0c(.)([ -~]{3,40})\x00",
                                  r["stream"], re.S):
                if fm.group(1)[0] == len(fm.group(2)):
                    font = fm.group(2).decode("ascii")
                    break
            cls = _vb23_classify_control(r["stream"])
            controls.append({"index": idx, "name": name, "caption": caption,
                             "class_guess": cls,
                             "geometry": _vb23_control_geometry(r["stream"]),
                             "font": font, "record_off": r["off"]})
            for i in range(len(r["stream"]) - 3):
                if r["stream"][i] == 0xFF:
                    v = struct.unpack_from("<H", r["stream"], i + 2)[0]
                    if v - 1 in desc_owner:
                        seg_idx, proc_idx = desc_owner[v - 1]
                        events.append({
                            "form": form["name"], "control_index": idx,
                            "control": name, "caption": caption,
                            "class_guess": cls, "ff": r["stream"][i + 1],
                            "event": _vb23_event_name(
                                cls, r["stream"][i + 1]),
                            "event_name_source": "推定（類別/caption/行為）",
                            "desc_off": v - 1, "seg": seg_idx,
                            "proc_index": proc_idx, "menu": False})
        for i in range(15, actual - 3):
            if blob[i] == 0xFF and blob[i + 1] == 1:
                v = struct.unpack_from("<H", blob, i + 2)[0]
                if v - 1 in desc_owner and not any(
                        e["desc_off"] == v - 1 and not e["menu"]
                        for e in events):
                    seg_idx, proc_idx = desc_owner[v - 1]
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
                    events.append({
                        "form": form["name"], "control_index": None,
                        "control": None, "caption": capm,
                        "class_guess": "Menu（推定）", "ff": 1,
                        "event": "Click",
                        "event_name_source": "推定（選單主事件）",
                        "desc_off": v - 1, "seg": seg_idx,
                        "proc_index": proc_idx, "menu": True})
        form["control_records"] = controls
        form["events"] = events
    for form in forms:
        form.setdefault("caption", None)
        form.setdefault("geometry", None)
        form.setdefault("control_records", [])
        form.setdefault("events", [])
        form.setdefault("field9", None)
    return forms


# --- 第七輪：描述子 operand 分類（身分對應 vs 真名對應分開報）---
def _vb23_descriptor_operand(insn):
    """描述子 operand 值（陣列/索引屬性取 operand[1]，其餘 operand[0]）。"""
    m = insn["mnemonic"] or ""
    ops = insn["operands"]
    if not ops:
        return None
    if m.startswith(("LOAD_ARRAY", "STORE_ARRAY", "GET_PROP_IDX",
                     "SET_PROP_IDX")) and len(ops) >= 2:
        return ops[1]
    return ops[0]


def _vb23_classify_operand(mnemonic, value):
    """operand 分類（handler 定址證據）：
    heap_offset <0x8000 模組 descriptor heap byte offset（身分
    (segment, offset, token 型別)，原變數名不在 exe）；
    prop_id 0xC000+n 屬性/方法 ID（ID→名未定案）；
    control_index 0x8000+index 控制項索引（VB2，可對真名）；
    method_id_small 小整數方法 ID（推定）；special_ff 0xFFxx 未對應。"""
    if value is None:
        return "none"
    if value >= 0xF000:
        return "special_ff"
    if 0xC000 <= value < 0xD000:
        return "prop_id"
    if 0x8000 <= value < 0x9000:
        return "control_index"
    if value < 0x8000:
        if mnemonic in ("SET_PROP_DISPATCH", "GET_PROP_DISPATCH",
                        "SET_PROP_DESC", "GET_PROP_DESC_B",
                        "PROP_DISPATCH_C", "PROP_DISPATCH_8",
                        "STORE_DESC", "STORE_DESC_B") and value < 0x100:
            return "method_id_small"
        return "heap_offset"
    return "other_tag"


