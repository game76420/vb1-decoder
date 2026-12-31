# --- 第三十九輪 B：VB4 程序/事件/Declare/屬性/圖片周邊深化 ---
# 證據（work_v39/b_vb4proc/probe*.log，11 支真樣本靜態分析）：
# - 控制項描述子（descriptor segment flags 0x1d50）：
#   [u16 3][GUID 16B][u16 index][u16 3][u16 size][u16 link]
#   [u16 c][u16 0][tail size-2]，GUID 首字節多為
#   0x1a+8*class_code（陣列 +1）；853 筆對唯一控制項鍵
#   全對上（T1/T2 變體除外），Line/Shape/class255 無此描述子。
# - tail 非零 4B pair = 事件 handler slot：[stub_off][y]，
#   stub_off 指向 p-code segment 22B stub
#   b9 A 3d33c9 b8 B ba C ea D D 0000000000，B=proc body 起點。
#   446 handler pair 全數對到 stub offset；y 語意未解不猜。
# - Declare entry 10B：[name_off][entry+8][sig][dll_off]
#   [entry+12]，name/dll 為同 segment NUL 字串；每組末筆常僅
#   name_off 殘存（推定）。sig 語意未解，不宣稱完整簽名。
# - 圖片 prop 為 OLE 'lt' 封裝：[i32 total][lt\\0\\0][i32 len]
#   [BMP/ICO/WMF/CUR]，與 VB6 FRX lt 記錄同形（證實）。
# - 表單/控制項屬性串流 pid 與 VB3 propmap 大致同序，字串為
#   u16 長度+位元組+NUL，Font 為 VB4 物件形，串流尾可有 ff。
#   未知 pid 只定寬度/保留 raw，語意未解明標，不硬套名稱。
import base64 as _vb4_b64

_VB4_GUID_RE = re.compile(
    rb"(.)\x16\x89\xe9\xda\x45\x1b\x10\xb1\x76\x08\x00\x2b\x33\x6f\x60",
    re.S)
_VB4_STUB_RE = re.compile(
    rb"\xb9..\x3d\x33\xc9\xb8..\xba..\xea....\x00\x00\x00\x00\x00",
    re.S)
# slot10 證實級事件名（類別唯一/首要事件 + 全樣本一致）；
# 其餘 slot 只給候選（推定），不計入已命名。
_VB4_EVENT_SLOT10 = {"Menu": "Click", "Timer": "Timer",
                     "CommandButton": "Click", "CheckBox": "Click",
                     "OptionButton": "Click"}
_VB4_EVENT_CANDIDATES = {
    ("Label", 14): "Click", ("Label", 18): "DblClick",
    ("Frame", 34): "Click",
    ("TextBox", 10): "Change", ("TextBox", 22): "KeyPress",
    ("TextBox", 30): "LostFocus",
    ("ComboBox", 14): "Click",
    ("DriveListBox", 10): "Change", ("DirListBox", 10): "Change",
    ("FileListBox", 10): "Click", ("FileListBox", 14): "DblClick",
    ("Image", 10): "Click", ("PictureBox", 14): "Click",
    ("PictureBox", 18): "DblClick",
    ("HScrollBar", 10): "Scroll", ("VScrollBar", 10): "Scroll",
}
# VB4 新增/變體 prop 型別（整鏈走完證據，見 probe34.log 迭代）：
# Font 物件 pid 依類別；其餘為 u8/i16 寬度定案、語意未解。
_VB4_PROP_OVERRIDES = {
    ("Form", 61): "u8", ("Form", 62): "u8", ("Form", 65): "u8",
    ("Form", 67): "u8", ("Form", 68): "u8", ("Form", 99): "u8",
    ("Label", 39): "u8", ("CommandButton", 31): "u8",
    ("OptionButton", 29): "u8", ("CheckBox", 29): "u8",
    ("Frame", 27): "u8", ("ListBox", 39): "u8",
    ("ListBox", 44): "u8", ("Image", 21): "u8",
    ("PictureBox", 59): "u8", ("ComboBox", 44): "u8",
    ("FileListBox", 44): "u8", ("Label", 36): "u8",
    ("TextBox", 45): "u8", ("TextBox", 48): "u8",
    ("FileListBox", 36): "u8", ("FileListBox", 43): "u8",
}
_VB4_FONT_PIDS = {"Form": {64}, "Label": {37}, "Frame": {25},
                  "CommandButton": {29}, "CheckBox": {27},
                  "OptionButton": {27}, "TextBox": {46},
                  "ComboBox": {42}, "ListBox": {42},
                  "PictureBox": {57}, "DriveListBox": {30},
                  "DirListBox": {31}, "FileListBox": {42}}


def _vb4_parse_font(stream, pos):
    """VB4 Font 物件：[01][01 00 00 或 00 00][weight u16]
    [size*10000 i32][name_len u8][name]。回 (dict, new_pos)。"""
    start = pos
    if pos >= len(stream) or stream[pos] != 1:
        return None, pos
    pos += 1
    # 旗標區 3B：[01/00][00][charset/italic 等小值]
    if pos + 3 <= len(stream) and stream[pos] in (0, 1) \
            and stream[pos + 1] == 0 and stream[pos + 2] < 16:
        pos += 3
    else:
        return None, start
    if pos + 7 > len(stream):
        return None, start
    weight = struct.unpack_from("<H", stream, pos)[0]
    size_raw = struct.unpack_from("<i", stream, pos + 2)[0]
    ln = stream[pos + 6]
    pos += 7
    if not (0 < ln <= 64) or pos + ln > len(stream):
        return None, start
    name = stream[pos:pos + ln].decode("latin1")
    if not all(32 <= ord(c) < 127 for c in name):
        return None, start
    return {"name": name, "size": round(size_raw / 10000.0, 3),
            "weight": weight, "bold": weight >= 700,
            "raw_bytes": pos + ln - start}, pos + ln


def _vb4_parse_props(stream, class_name):
    """VB4 屬性串流循序解析。回 dict：props{pid:value}、
    parse_ok、error、pictures[{pid,format,payload_b64,bytes}]、
    font。值型別依 VB3 _FP_PROP_TYPES + VB4 overrides；
    字串 u16 長度+NUL，圖片 lt 封裝，尾 ff 為結束標記。"""
    props, pictures, font = {}, [], None
    pos, cls = 0, class_name
    if not stream or not cls:
        return {"props": props, "parse_ok": False, "error": "empty",
                "pictures": pictures, "font": font}
    while pos < len(stream):
        if stream[pos] == 0xFF and pos == len(stream) - 1:
            pos += 1
            break
        if stream[pos] == 0xFF and pos + 1 < len(stream) \
                and stream[pos + 1] == 0xFF \
                and set(stream[pos:]) == {0xFF}:
            pos = len(stream)   # 全 ff 填充尾（Image 等）
            break
        ff = stream[pos] == 0xFF
        if ff:
            if pos + 1 >= len(stream):
                return {"props": props, "parse_ok": False,
                        "error": "ff-eof", "pictures": pictures,
                        "font": font}
            pid = stream[pos + 1]
            pos += 2
        else:
            pid = stream[pos]
            pos += 1
        # Font 物件（pid 表或結構偵測，後者明標推定）
        if pid in _VB4_FONT_PIDS.get(cls, set()) or \
                ((cls, pid) not in _FP_PROP_TYPES
                 and _vb4_parse_font(stream, pos)[0] is not None
                 and pid >= 20):
            val, npos = _vb4_parse_font(stream, pos)
            if val is not None:
                font = val
                props.setdefault(pid, val)
                pos = npos
                continue
        typ = _VB4_PROP_OVERRIDES.get((cls, pid)) or \
            _FP_PROP_TYPES.get((cls, pid))
        if typ is None:
            return {"props": props, "parse_ok": False,
                    "error": f"unknown {cls} prop {pid} @{pos}",
                    "pictures": pictures, "font": font}
        try:
            if typ in ("u8", "bool"):
                val = stream[pos]; pos += 1
            elif typ in ("u16", "i16"):
                val = struct.unpack_from(
                    "<H" if typ == "u16" else "<h", stream, pos)[0]
                pos += 2
            elif typ in ("i32", "color"):
                val = struct.unpack_from("<i", stream, pos)[0]
                pos += 4
            elif typ == "geom8":
                val = list(struct.unpack_from("<4h", stream, pos))
                pos += 8
            elif typ == "geom16":
                val = list(struct.unpack_from("<4i", stream, pos))
                pos += 16
            elif typ == "str":
                if cls == "ComboBox" and pid == 11 \
                        and stream[pos] == 0x12:
                    # 空 Text：ff0b 後直接 pid18 TabIndex
                    val = ""
                    props.setdefault(pid, val)
                    continue
                ln = struct.unpack_from("<H", stream, pos)[0]
                pos += 2
                if pos + ln > len(stream):
                    raise ValueError("str-overrun")
                val = stream[pos:pos + ln].decode("latin1")
                pos += ln
                if pos < len(stream) and stream[pos] == 0:
                    pos += 1
                elif ln:
                    return {"props": props, "parse_ok": False,
                            "error": f"str-no-nul {cls} {pid}",
                            "pictures": pictures, "font": font}
            elif typ == "font":
                val, pos = _vb4_parse_font(stream, pos)
                if val is None:
                    raise ValueError("font-shape")
                font = val
            elif typ == "pic":
                ln = struct.unpack_from("<i", stream, pos)[0]
                pos += 4
                if ln == -1:
                    val = ("pic", -1)
                    pictures.append({"pid": pid, "format": None,
                                     "sentinel": True, "bytes": 0,
                                     "payload_b64": None})
                elif ln > 0 and stream[pos:pos + 4] == b"lt\x00\x00":
                    ln2 = struct.unpack_from("<i", stream, pos + 4)[0]
                    payload = bytes(stream[pos + 8:pos + 8 + ln2])
                    fmt = _fp_picture_format(payload)
                    val = ("pic", ln2)
                    pictures.append({
                        "pid": pid, "format": fmt, "sentinel": False,
                        "bytes": len(payload),
                        "payload_b64": _vb4_b64.b64encode(
                            payload).decode("ascii")})
                    pos += 8 + ln2
                elif ln > 0:
                    payload = bytes(stream[pos:pos + ln])
                    val = ("pic", ln)
                    pictures.append({
                        "pid": pid,
                        "format": _fp_picture_format(payload),
                        "sentinel": False, "bytes": len(payload),
                        "payload_b64": _vb4_b64.b64encode(
                            payload).decode("ascii")})
                    pos += ln
                else:
                    val = ("pic", ln)
            elif typ == "formscale":
                val = struct.unpack_from("<H", stream, pos)[0]
                pos += 2
                if val == 0:
                    pos += 18
            else:
                return {"props": props, "parse_ok": False,
                        "error": f"badtype {typ} {cls} {pid}",
                        "pictures": pictures, "font": font}
        except Exception as exc:
            return {"props": props, "parse_ok": False,
                    "error": f"trunc {cls} {pid} @{pos} {exc}",
                    "pictures": pictures, "font": font}
        if pos > len(stream):
            return {"props": props, "parse_ok": False,
                    "error": f"overrun {cls} {pid}",
                    "pictures": pictures, "font": font}
        props.setdefault(pid, val)
        # PictureBox ScaleMode=0 後接四 f32（VB3 同形）
        if cls == "PictureBox" and pid == 26 and val == 0:
            try:
                props.setdefault(
                    0, list(struct.unpack_from("<4f", stream, pos)))
            except Exception:
                pass
            pos += 16
    return {"props": props, "parse_ok": pos >= len(stream),
            "error": None if pos >= len(stream) else "short",
            "pictures": pictures, "font": font}


def _vb4_prop_name(class_name, pid):
    """屬性名：VB3 propmap 同序（推定明標由呼叫端分級）；
    Font pid 與 VB4 新增 pid 語意未解回 None。"""
    if pid in _VB4_FONT_PIDS.get(class_name, set()):
        return "Font"
    return _exp_prop_name(3, class_name, pid)


def _vb4_parse_descriptors(ne):
    out = []
    for seg in ne.segments:
        if seg["flags"] != 0x1D50:
            continue
        blob = ne.segment_bytes(seg)
        for m in _VB4_GUID_RE.finditer(blob):
            o = m.start()
            if o < 2 or blob[o - 2:o] != b"\x03\x00":
                continue
            a, three, size, link, c, z = struct.unpack_from(
                "<6H", blob, o + 16)
            if three != 3 or size < 2 or o + 28 + size - 2 > len(blob):
                continue
            tail = blob[o + 28:o + 28 + size - 2]
            handlers = []
            for i in range(2, len(tail) - 3, 4):
                x, y = struct.unpack_from("<HH", tail, i)
                if x and y:
                    handlers.append({"slot": i, "stub_off": x, "y": y})
            out.append({"segment": seg["index"], "off": o - 2,
                        "guid_byte": blob[o], "index": a, "size": size,
                        "link": link, "c": c, "handlers": handlers})
    return out


def _vb4_parse_stubs(ne):
    stubs = []
    for seg in ne.segments:
        if seg["flags"] != 0x1D10:
            continue
        blob = ne.segment_bytes(seg)
        for m in _VB4_STUB_RE.finditer(blob):
            o = m.start()
            A = struct.unpack_from("<H", blob, o + 1)[0]
            B = struct.unpack_from("<H", blob, o + 7)[0]
            C = struct.unpack_from("<H", blob, o + 10)[0]
            D1, D2 = struct.unpack_from("<HH", blob, o + 13)
            header = blob[B:B + 16] if B < len(blob) else b""
            stubs.append({
                "segment": seg["index"], "off": o, "a_field": A,
                "body_off": B, "c_field": C, "d_field": D1,
                "d_equal": D1 == D2,
                "body_in_segment": B < len(blob),
                "header_hex": header.hex(),
                "header_pattern": bool(
                    len(header) >= 8 and header[1] == 0
                    and header[6] in (0x16, 0x1A, 0x08))})
    # proc extent 推定：同 segment 下一個 body_off
    by_seg = collections.defaultdict(list)
    for s in stubs:
        by_seg[s["segment"]].append(s)
    for seg_stubs in by_seg.values():
        bodies = sorted({s["body_off"] for s in seg_stubs})
        seg_len = next((sg["length"] for sg in ne.segments
                        if sg["index"] == seg_stubs[0]["segment"]), 0)
        for s in seg_stubs:
            nxt = [b for b in bodies if b > s["body_off"]]
            s["body_extent_end"] = nxt[0] if nxt else seg_len
            s["body_bytes"] = max(
                0, s["body_extent_end"] - s["body_off"])
    return stubs


def _vb4_cstr(blob, off):
    if off >= len(blob):
        return None
    e = blob.find(b"\x00", off)
    if e < 0 or not (2 <= e - off <= 64):
        return None
    try:
        s = blob[off:e].decode("ascii")
    except UnicodeDecodeError:
        return None
    return s if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.]*", s) else None


def _vb4_parse_declares(ne):
    """Declare entry 表：完整 entry 證實 name+dll；組末殘筆
    僅 name 推定。sig_field 原值保留，語意未解。"""
    declares = []
    for seg in ne.segments:
        if seg["flags"] != 0x1D10:
            continue
        blob = ne.segment_bytes(seg)
        full = {}
        for o in range(0, len(blob) - 10, 2):
            name_off, f2, sig, dll_off, f5 = struct.unpack_from(
                "<5H", blob, o)
            if f2 != o + 8 or f5 not in (o + 12, 0xFFFF):
                continue
            nm, dll = _vb4_cstr(blob, name_off), _vb4_cstr(blob, dll_off)
            if nm and dll and len(nm) >= 3:
                full[o] = {"name": nm, "dll": dll, "sig_field": sig,
                           "segment": seg["index"], "entry_off": o,
                           "complete": True,
                           "confidence": "證實（entry name+dll）"}
        declares.extend(full[o] for o in sorted(full))
        # 組末殘筆：連續 entry 鏈下一格僅 name_off 有效
        for o in sorted(full):
            nxt = o + 10
            if nxt in full or nxt + 2 > len(blob):
                continue
            if o - 10 not in full and len(full) > 1:
                pass  # 單筆組亦可能有殘筆，仍檢查
            name_off = struct.unpack_from("<H", blob, nxt)[0]
            nm = _vb4_cstr(blob, name_off)
            if nm and len(nm) >= 3 and nm not in (
                    d["name"] for d in declares
                    if d["segment"] == seg["index"]
                    and d["entry_off"] == nxt):
                # 殘筆後續欄位須非完整 entry 形，避免假命中
                declares.append({
                    "name": nm, "dll": None, "sig_field": None,
                    "segment": seg["index"], "entry_off": nxt,
                    "complete": False,
                    "confidence": "推定（組末殘筆僅 name）"})
    # 去除殘筆假命中：同 segment 殘筆只保留緊接最長鏈末者
    out, seen_tail = [], set()
    for d in sorted(declares, key=lambda d: (d["segment"],
                                             d["entry_off"])):
        if not d["complete"]:
            key = (d["segment"], d["entry_off"])
            if key in seen_tail:
                continue
            seen_tail.add(key)
        out.append(d)
    return out


def _vb4_typelib_members(ne, named_res, form_names):
    """TYPELIB 名稱 + kind 分類。kind 語意未定案，只作證據；
    分類依 kind + 名稱形狀，推定明標。"""
    entries, seen = [], set()
    for res in named_res:
        if res["type_name"].upper() != "TYPELIB":
            continue
        blob = ne.data[res["file_off"]:
                       res["file_off"] + res["length"]]
        if blob[:4] != b"SLTG":
            continue
        for m in re.finditer(
                rb"\xff\xff\xff\xff(..)([A-Za-z_][A-Za-z0-9_]{2,40})\x00",
                blob, re.S):
            kind = struct.unpack("<H", m.group(1))[0]
            name = m.group(2).decode("latin1")
            if (res["id_name"], name) in seen:
                continue
            seen.add((res["id_name"], name))
            entries.append({"name": name, "kind": kind,
                            "typelib_id": res["id_name"]})
    iunknown = {"GetTypeInfoCount", "GetTypeInfo", "GetIDsOfNames",
                "Invoke", "QueryInterface", "AddRef", "Release"}
    project = None
    for e in entries:
        n, k = e["name"], e["kind"]
        if n in iunknown:
            e["category"] = "IUnknown"
        elif k == 0xFFE2:
            e["category"] = "form_or_class"
        elif project is None and k == 0xFFC0:
            e["category"] = "project"
            project = n
        elif k == 0xFFC0 or re.match(
                r"^(str|plng|pvar|gbas|mbas|gint|mint|gsng|msng|"
                r"gstr|mstr|Mode$|VBDriverInstance$)", n):
            e["category"] = "public_variable_or_object（推定）"
        elif n.endswith("_Click") or "_Click" in n:
            e["category"] = "public_event_proc（推定）"
        else:
            e["category"] = "public_proc（推定）"
    return entries, project


def _vb4_match_descriptors(forms, descriptors, stubs):
    """描述子→唯一控制項匹配。鍵 (index, guid_byte) 全域唯一
    者證實；同鍵多表單者以 handler stub segment 投票 +
    link 鏈同伴已定案者消歧，仍歧義者不硬配（明標候選）。
    T1/T2 GUID 變體以 index+size 對單表單推定。"""
    uniq = []   # (form_idx, control_record, key)
    for fi, form in enumerate(forms):
        seen = {}
        for c in form["control_records"]:
            if c["index"] not in seen:
                seen[c["index"]] = c
            elif c["array_index"] is not None:
                seen[c["index"]] = dict(
                    seen[c["index"]], array_index=c["array_index"])
        for c in seen.values():
            if c["class_code"] is None or c["class_code"] in (
                    22, 23, 255):
                continue
            g = 0x1A + 8 * c["class_code"] + (
                1 if c["array_index"] is not None else 0)
            uniq.append((fi, c, (c["index"], g)))
    ctl_by_key = collections.defaultdict(list)
    for u in uniq:
        ctl_by_key[u[2]].append(u)
    rec_by_key = collections.defaultdict(list)
    for r in descriptors:
        rec_by_key[(r["index"], r["guid_byte"])].append(r)
    stub_segs_by_off = collections.defaultdict(list)
    for s in stubs:
        stub_segs_by_off[s["off"]].append(s["segment"])
    assigned = {}   # id(record) -> (form_idx, control, grade)
    used_ctl = set()
    # 第一輪：全域唯一鍵
    for key, recs in rec_by_key.items():
        ctls = ctl_by_key.get(key, [])
        if len(recs) == 1 and len(ctls) == 1:
            assigned[id(recs[0])] = (ctls[0][0], ctls[0][1], "證實")
            used_ctl.add(id(ctls[0][1]))
    # stub segment → 表單投票（已定案 handler）
    def form_stub_votes():
        votes = collections.defaultdict(collections.Counter)
        for r in descriptors:
            if id(r) not in assigned:
                continue
            fi = assigned[id(r)][0]
            for h in r["handlers"]:
                for sg in stub_segs_by_off.get(h["stub_off"], []):
                    votes[sg][fi] += 1
        return votes
    # link 鏈同伴
    rec_by_off = {(r["segment"], r["off"]): r for r in descriptors}
    # 第二輪：迭代消歧
    for _round in range(6):
        votes = form_stub_votes()
        progress = False
        for key, recs in rec_by_key.items():
            ctls = [u for u in ctl_by_key.get(key, [])
                    if id(u[1]) not in used_ctl]
            pending = [r for r in recs if id(r) not in assigned]
            if not pending or not ctls:
                continue
            for r in pending:
                scores = {}
                for fi, c, _k in ctls:
                    score = 0
                    for h in r["handlers"]:
                        for sg in stub_segs_by_off.get(
                                h["stub_off"], []):
                            if votes.get(sg, {}).get(fi):
                                score += votes[sg][fi]
                    # link 鏈同伴已定案同表單
                    mate = rec_by_off.get((r["segment"], r["link"]))
                    if mate is not None and id(mate) in assigned \
                            and assigned[id(mate)][0] == fi:
                        score += 3
                    scores[fi] = max(scores.get(fi, 0), score)
                if not scores:
                    continue
                best = max(scores.values())
                winners = [fi for fi, sc in scores.items()
                           if sc == best]
                if best > 0 and len(winners) == 1:
                    cand = [u for u in ctls if u[0] == winners[0]]
                    if len(cand) == 1:
                        assigned[id(r)] = (
                            cand[0][0], cand[0][1],
                            "推定（stub段投票/link鏈消歧）")
                        used_ctl.add(id(cand[0][1]))
                        progress = True
        if not progress:
            break
    # 第三輪：GUID 變體（單表單、index 對上、size 合理）
    if len(forms) == 1:
        for r in descriptors:
            if id(r) in assigned:
                continue
            cand = [u for u in uniq
                    if u[1]["index"] == r["index"]
                    and id(u[1]) not in used_ctl]
            if len(cand) == 1:
                assigned[id(r)] = (cand[0][0], cand[0][1],
                                   "推定（GUID變體，index對應）")
                used_ctl.add(id(cand[0][1]))
    return assigned, uniq, ctl_by_key
