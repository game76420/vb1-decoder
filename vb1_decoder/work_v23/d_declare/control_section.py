# ===========================================================================
# 第二十三輪 D：VBX（NE 自訂控制項）/ OCX・DLL（PE ActiveX）靜態解碼輸入
# 證據：work_v23/d_declare/report.md。樣本只靜態分析不執行。
# VBX：VBGetModelInfo 匯出機器碼型式 -> MODELINFO/MODEL（34B）->
#   pproplist（PROPINFO 16B / 標準屬性負 id）/ peventlist（EVENTINFO 14B）。
#   無 VBGetModelInfo 者（VB1 世代，僅 VBInitCC）以資料段 MODEL 掃描
#   fallback，明標推定。VBX 無獨立方法表：方法以屬性呈現（如
#   MMControl.Command、Graph.DrawMode），不另造方法清單。
# OCX/DLL：PE 匯出/匯入/資源 + MSFT type library（名稱表/型別數/
#   匯入 TLB/GUID 掃描）；VB5/6 OCX 本體 p-code/native 解碼不在範圍，
#   明標。NE DLL：匯出表 + MODEL 掃描（VBX 封裝於 .dll 者）。
# ===========================================================================

_VBX_STD_PROPS = {
    -1: ("Name", "證實"), -2: ("Index", "證實"), -3: ("Tag", "推定"),
    -4: ("BackColor", "推定"), -5: ("ForeColor", "證實"),
    -6: ("Left", "證實（幾何槽）"), -7: ("Top", "推定"),
    -8: ("Width", "推定"), -9: ("Height", "推定"),
    -10: ("Enabled", "證實"), -11: ("Visible", "證實"),
    -13: ("Caption", "證實"), -14: ("FontName", "推定"),
    -15: ("FontBold", "推定"), -16: ("FontItalic", "推定"),
    -17: ("FontStrikethru", "推定"), -18: ("FontUnderline", "推定"),
    -19: ("FontSize", "推定"), -20: ("TabIndex", "證實"),
    -29: ("BorderStyle", "證實"), -32: ("HelpContextID", "推定"),
}
_VBX_STD_EVENTS = {
    -1: "Click", -2: "DblClick", -3: "DragDrop", -4: "DragOver",
    -5: "GotFocus", -6: "KeyDown", -7: "KeyPress", -8: "KeyUp",
    -9: "LostFocus", -10: "MouseDown", -11: "MouseMove", -12: "MouseUp",
}
_VBX_PROP_TYPES = {
    1: "String", 2: "Integer", 3: "Long", 4: "Boolean", 5: "Color",
    6: "Enum", 7: "Single（推定）", 12: "Picture",
}
_VBX_EVENT_PARAM_TYPES = {1: "Integer", 2: "Long", 3: "Single",
                          4: "Double（推定）", 6: "String（推定）"}


def _ne_exports(ne):
    """NE 匯出表：resident/nonresident 名稱 + entry table bundles。
    回 [{ordinal,name,segment,offset,flags}] 與 ordinal0 說明字串。"""
    data = ne.data
    nonres = struct.unpack_from("<I", data, ne.ne_off + 0x2C)[0]
    names = {}
    for base in (ne.ne_off + ne.resname_off, nonres):
        p = base
        while 0 < p < len(data) and data[p]:
            ln = data[p]
            if p + 1 + ln + 2 > len(data):
                break
            names[struct.unpack_from("<H", data, p + 1 + ln)[0]] = \
                data[p + 1:p + 1 + ln].decode("latin1", "replace")
            p += 1 + ln + 2
    ents = {}
    p = ne.ne_off + ne.entry_off
    end = p + ne.entry_len
    ordinal = 1
    while p + 2 <= end and p + 2 <= len(data):
        cnt, typ = data[p], data[p + 1]
        p += 2
        if not cnt:
            break
        if typ == 0:
            ordinal += cnt
            continue
        for _ in range(cnt):
            if typ == 0xFF:  # movable
                if p + 6 > len(data):
                    break
                ents[ordinal] = (data[p + 3],
                                 struct.unpack_from("<H", data, p + 4)[0],
                                 data[p])
                p += 6
            else:  # fixed segment = typ
                if p + 3 > len(data):
                    break
                ents[ordinal] = (typ,
                                 struct.unpack_from("<H", data, p + 1)[0],
                                 data[p])
                p += 3
            ordinal += 1
    out = [{"ordinal": o, "name": names.get(o), "segment": s,
            "offset": off, "flags": fl}
           for o, (s, off, fl) in sorted(ents.items())]
    return out, names.get(0)


def _vbx_cstr(d, off):
    if not off or off >= len(d):
        return None
    e = d.find(b"\x00", off)
    if e < 0 or e - off > 80 or e == off:
        return None
    s = d[off:e]
    if not all(32 <= c < 127 for c in s):
        return None
    return s.decode("latin1")


def _vbx_follow_mov(code, pos):
    for _ in range(16):
        if pos >= len(code):
            return None
        op = code[pos]
        if op == 0xB8 and pos + 2 < len(code):
            return struct.unpack_from("<H", code, pos + 1)[0]
        if op == 0xEB:
            pos += 2 + struct.unpack_from("<b", code, pos + 1)[0]
        elif op == 0xE9:
            pos += 3 + struct.unpack_from("<h", code, pos + 1)[0]
        elif op == 0x90:
            pos += 1
        else:
            return None
    return None


def _vbx_modelinfo_offsets(code):
    """VBGetModelInfo 機器碼 -> [(version門檻, 資料段offset)]。
    型式：cmp [bp+6]/bx,imm16; jae/jb; mov ax,imm（可鏈 cmp 0x200/0x300）
    或單一 mov ax,imm; mov dx,ds。逐版本值模擬分支（靜態）。"""
    cmp_pats = (b"\x81\x7e\x06", b"\x81\xfb")
    starts = [code.find(p) for p in cmp_pats]
    starts = [s for s in starts if 0 <= s <= 40]
    if not starts:
        m = re.search(rb"\xb8(..)\x8c\xda", code[:64], re.S)
        if m:
            return [(0, struct.unpack_from("<H", m.group(1))[0])]
        return []
    out = []
    for ver in (0x100, 0x200, 0x300):
        p = min(starts)
        pos = None
        for _ in range(32):
            if code[p:p + 3] == b"\x81\x7e\x06":
                imm = struct.unpack_from("<H", code, p + 3)[0]
                j = p + 5
            elif code[p:p + 2] == b"\x81\xfb":
                imm = struct.unpack_from("<H", code, p + 2)[0]
                j = p + 4
            elif p < len(code) and code[p] == 0xB8:
                pos = struct.unpack_from("<H", code, p + 1)[0]
                break
            elif p < len(code) and code[p] == 0xEB:
                p += 2 + struct.unpack_from("<b", code, p + 1)[0]
                continue
            elif p < len(code) and code[p] == 0xE9:
                p += 3 + struct.unpack_from("<h", code, p + 1)[0]
                continue
            elif p < len(code) and code[p] == 0x90:
                p += 1
                continue
            else:
                break
            if j < len(code) and code[j] in (0x72, 0x73):
                rel = struct.unpack_from("<b", code, j + 1)[0]
                taken = (ver >= imm) if code[j] == 0x73 else (ver < imm)
                p = j + 2 + rel if taken else j + 2
                continue
            break
        if pos is not None:
            out.append((ver, pos))
    return out


def _vbx_parse_model(d, off):
    """MODEL 34B：usVersion/fl/pctlproc/fsClassStyle/flWndStyle/cbCtlExtra/
    idBmpPalette/cpszDefClsName/cpszDefCtlName/cpszDefParentName/
    pproplist/peventlist/tail。far ptr segment 欄為 NE reloc chain，不用。"""
    if off < 0 or off + 34 > len(d):
        return None
    w = struct.unpack_from("<17H", d, off)
    cls, ctl = _vbx_cstr(d, w[10]), _vbx_cstr(d, w[11])
    if not cls or not ctl:
        return None
    return {"off": off, "version": w[0], "fl": w[1] | (w[2] << 16),
            "ctlproc_off": w[3], "class_style": w[5],
            "wnd_style": w[6] | (w[7] << 16), "cb_extra": w[8],
            "bmp_palette": w[9], "class_name": cls, "control_name": ctl,
            "parent": _vbx_cstr(d, w[12]) if w[12] else None,
            "proplist": w[13], "eventlist": w[14],
            "tail": [w[15], w[16]]}


def _vbx_models_at(d, off):
    m = _vbx_parse_model(d, off)
    if m and m["version"] in (0x100, 0x200, 0x300):
        return [m], "MODEL"
    if 0 <= off and off + 6 <= len(d):
        ver, arr = struct.unpack_from("<HH", d, off)
        if ver in (0x100, 0x200, 0x300) and arr and arr + 4 <= len(d):
            models, p = [], arr
            while p + 4 <= len(d) and len(models) < 64:
                moff = struct.unpack_from("<H", d, p)[0]
                p += 4
                if moff == 0:
                    break
                mm = _vbx_parse_model(d, moff)
                if not mm:
                    break
                models.append(mm)
            if models:
                return models, "MODELINFO"
    return [], None


def _vbx_parse_props(d, off):
    """pproplist：near ptr 陣列 0 結尾；負值=標準屬性 id；正值=PROPINFO
    16B [pszName][type|flags<<8][field4][ibData][default dword]
    [enumListPtr][enumMax]。enum 清單為字串 ptr 陣列（推定格式）。"""
    out = []
    if not off:
        return out
    p, idx = off, 0
    while p + 2 <= len(d) and idx < 512:
        v = struct.unpack_from("<H", d, p)[0]
        p += 2
        if v == 0:
            break
        if v >= 0x8000:
            std = v - 0x10000
            name, tier = _VBX_STD_PROPS.get(std, (None, "未解"))
            out.append({"index": idx, "std_id": std, "name": name,
                        "name_tier": tier})
        else:
            if v + 16 > len(d):
                break
            rw = struct.unpack_from("<8H", d, v)
            e = {"index": idx, "record_off": v,
                 "name": _vbx_cstr(d, rw[0]), "name_tier": "證實",
                 "type_code": rw[1] & 0xFF,
                 "type": _VBX_PROP_TYPES.get(rw[1] & 0xFF,
                                             f"type{rw[1] & 0xFF}"),
                 "flags": rw[1] >> 8, "field4": rw[2], "ib_data": rw[3],
                 "default": rw[4] | (rw[5] << 16),
                 "enum_ptr": rw[6], "enum_max": rw[7]}
            if e["type_code"] == 6 and rw[6]:
                vals = []
                for k in range(min(rw[7] + 1, 64)):
                    if rw[6] + k * 2 + 2 > len(d):
                        break
                    sp = struct.unpack_from("<H", d, rw[6] + k * 2)[0]
                    s = _vbx_cstr(d, sp)
                    if s is None:
                        break
                    vals.append(s)
                if vals:
                    e["enum_values"] = vals
            out.append(e)
        idx += 1
    return out


def _vbx_parse_events(d, off):
    """peventlist：near ptr 陣列 0 結尾；負值=標準事件 id；正值=
    EVENTINFO 14B [pszName][cParams][cbParams][paramTypesPtr]
    [paramNamesPtr][w5][w6]。paramNames 為 "Name As Type, ..." 字串。"""
    out = []
    if not off:
        return out
    p, idx = off, 0
    while p + 2 <= len(d) and idx < 512:
        v = struct.unpack_from("<H", d, p)[0]
        p += 2
        if v == 0:
            break
        if v >= 0x8000:
            std = v - 0x10000
            out.append({"index": idx, "std_id": std,
                        "name": _VBX_STD_EVENTS.get(std),
                        "name_tier": "推定（標準事件表）" if std in
                        _VBX_STD_EVENTS else "未解"})
        else:
            if v + 14 > len(d):
                break
            rw = struct.unpack_from("<7H", d, v)
            e = {"index": idx, "record_off": v,
                 "name": _vbx_cstr(d, rw[0]), "name_tier": "證實",
                 "n_params": rw[1],
                 "param_names": _vbx_cstr(d, rw[4]) if rw[1] else None}
            if rw[1] and rw[3]:
                types = []
                for k in range(min(rw[1], 16)):
                    if rw[3] + k * 2 + 2 > len(d):
                        break
                    tc = struct.unpack_from("<H", d, rw[3] + k * 2)[0]
                    types.append(_VBX_EVENT_PARAM_TYPES.get(
                        tc, f"type{tc}"))
                e["param_types"] = types
            out.append(e)
        idx += 1
    return out


def _vbx_scan_models(d):
    """資料段 MODEL 掃描 fallback（無 VBGetModelInfo 匯出，推定）。"""
    out, seen = [], set()
    for off in range(0, len(d) - 34, 2):
        m = _vbx_parse_model(d, off)
        if not m or m["version"] not in (0x100, 0x200, 0x300):
            continue
        if m["cb_extra"] > 8192 or not m["proplist"]:
            continue
        props = _vbx_parse_props(d, m["proplist"])
        if len(props) < 3 or not any(p.get("name") for p in props):
            continue
        if any("name" in p and p.get("record_off") is not None
               and not p["name"] for p in props):
            continue
        key = (m["class_name"], m["control_name"], m["version"])
        if key in seen:
            continue
        seen.add(key)
        m["props"] = props
        m["events"] = _vbx_parse_events(d, m["eventlist"]) \
            if m["eventlist"] else []
        m["via"] = "scan"
        m["info_kind"] = "MODEL(scan)"
        out.append(m)
    return out


def analyze_vbx_bytes(data, filename=""):
    """VBX / NE DLL 自訂控制項靜態解碼。回 dict（models/exports/證據）。"""
    ne = NEFile(data, filename)
    exports, description = _ne_exports(ne)
    d = b""
    if 1 <= ne.autodata <= len(ne.segments):
        d = ne.segment_bytes(ne.segments[ne.autodata - 1])
    result = {"file": filename, "size": len(data), "format": "NE",
              "is_dll": bool(ne.flags & 0x8000),
              "resident_name": ne.resident_name,
              "description": description,
              "imports": list(ne.imported_modules),
              "exports": exports, "models": [], "evidence": []}
    for e in exports:
        if e["name"] and e["name"].upper() == "VBGETMODELINFO" \
                and 1 <= e["segment"] <= len(ne.segments):
            seg = ne.segments[e["segment"] - 1]
            code = ne.segment_bytes(seg)[e["offset"]:e["offset"] + 96]
            offs = _vbx_modelinfo_offsets(code)
            result["getmodelinfo"] = {"segment": e["segment"],
                                      "offset": e["offset"],
                                      "offsets": offs}
            seen = set()
            for ver, moff in offs:
                if moff in seen:
                    continue
                seen.add(moff)
                models, kind = _vbx_models_at(d, moff)
                for m in models:
                    m["via"] = f"VBGetModelInfo(>={ver:#x})"
                    m["info_kind"] = kind
                    m["props"] = _vbx_parse_props(d, m["proplist"])
                    m["events"] = _vbx_parse_events(d, m["eventlist"])
                    result["models"].append(m)
            if result["models"]:
                result["evidence"].append(
                    "VBGetModelInfo 匯出機器碼型式 -> MODELINFO/MODEL"
                    "（證實）")
    if not result["models"] and d:
        result["models"] = _vbx_scan_models(d)
        if result["models"]:
            result["evidence"].append(
                "無 VBGetModelInfo 匯出（VB1 世代僅 VBInitCC）："
                "資料段 MODEL 掃描（推定）")
    result["unresolved"] = [
        "標準屬性 id -12/-21/-22/-23/-25/-26/-39/-41/-42/-43 名稱未解"
        "（只報 std id）",
        "PROPINFO field4/flags 位元語意未全解（原值保留）",
        "VBX 無獨立方法表：方法以屬性呈現，不另列方法清單",
    ]
    return result


def render_vbx(result):
    lines = [f"檔案：{result['file']}（{result['size']} B）NE"
             f"{' DLL' if result['is_dll'] else ''} "
             f"resident={result['resident_name']}"]
    if result.get("description"):
        lines.append(f"說明：{result['description']}")
    if result["imports"]:
        lines.append("imports：" + ", ".join(result["imports"]))
    named = [e for e in result["exports"] if e["name"]]
    if named:
        lines.append("匯出：" + ", ".join(
            f"{e['name']}@{e['ordinal']}" for e in named))
    for ev in result["evidence"]:
        lines.append("證據：" + ev)
    if not result["models"]:
        lines.append("未找到 MODEL（非 VBX 自訂控制項或格式未解）")
    for m in result["models"]:
        lines.append(
            f"控制項 {m['control_name']}（class {m['class_name']}"
            f"{' parent ' + m['parent'] if m['parent'] else ''}，"
            f"MODEL v{m['version']:#x}，{m['info_kind']} via {m['via']}，"
            f"cbCtlExtra={m['cb_extra']}，bmpPalette={m['bmp_palette']}）")
        lines.append(f"  屬性 {len(m['props'])}：")
        for p in m["props"]:
            if "std_id" in p:
                lines.append(f"    [{p['index']}] std{p['std_id']} "
                             f"{p['name'] or '（名稱未解）'}"
                             f"（{p['name_tier']}）")
            else:
                extra = ""
                if p.get("enum_values"):
                    extra = " enum=" + "/".join(p["enum_values"])
                lines.append(f"    [{p['index']}] {p['name']} As "
                             f"{p['type']}（default={p['default']}，"
                             f"ibData={p['ib_data']}，flags={p['flags']:#x}"
                             f"{extra}）")
        lines.append(f"  事件 {len(m['events'])}：")
        for e in m["events"]:
            if "std_id" in e:
                lines.append(f"    [{e['index']}] std{e['std_id']} "
                             f"{e['name'] or '（名稱未解）'}"
                             f"（{e['name_tier']}）")
            else:
                params = e.get("param_names") or ""
                lines.append(f"    [{e['index']}] {e['name']}({params})")
    for u in result.get("unresolved") or []:
        lines.append("未解：" + u)
    return "\n".join(lines)


# --- PE DLL/OCX（ActiveX）進階報告 ---

def _pe_parse(data):
    """PE 表頭/區段/import/export/資源目錄（靜態）。回 dict 或 None。"""
    if len(data) < 0x40 or data[:2] != b"MZ":
        return None
    off = struct.unpack_from("<I", data, 0x3C)[0]
    if off + 24 > len(data) or data[off:off + 4] != b"PE\x00\x00":
        return None
    machine, nsec = struct.unpack_from("<HH", data, off + 4)
    characteristics = struct.unpack_from("<H", data, off + 22)[0]
    opt_size = struct.unpack_from("<H", data, off + 20)[0]
    opt = off + 24
    magic = struct.unpack_from("<H", data, opt)[0] if opt + 2 <= len(data) \
        else 0
    is64 = magic == 0x20B
    dd_base = opt + (112 if is64 else 96)
    sections = []
    sec_off = opt + opt_size
    for i in range(nsec):
        p = sec_off + i * 40
        if p + 40 > len(data):
            break
        name = data[p:p + 8].split(b"\x00")[0].decode("latin1", "replace")
        vsize, vaddr, raw_size, raw_ptr = struct.unpack_from(
            "<IIII", data, p + 8)
        sections.append({"name": name, "vaddr": vaddr, "vsize": vsize,
                         "raw_size": raw_size, "raw_ptr": raw_ptr})

    def rva_to_off(rva):
        for s in sections:
            if s["vaddr"] <= rva < s["vaddr"] + max(s["vsize"],
                                                    s["raw_size"]):
                return s["raw_ptr"] + (rva - s["vaddr"])
        return None

    def cstr_at(rva):
        p = rva_to_off(rva)
        if p is None:
            return None
        end = data.find(b"\x00", p)
        if end <= p or end - p > 512:
            return None
        return data[p:end].decode("latin1", "replace")

    dirs = []
    for i in range(16):
        if dd_base + i * 8 + 8 <= len(data):
            dirs.append(struct.unpack_from("<II", data, dd_base + i * 8))
        else:
            dirs.append((0, 0))
    imports = []
    p = rva_to_off(dirs[1][0]) if dirs[1][0] else None
    guard = 0
    while p is not None and p + 20 <= len(data) and guard < 256:
        guard += 1
        fields = struct.unpack_from("<IIIII", data, p)
        if not any(fields):
            break
        nm = cstr_at(fields[3])
        if nm:
            imports.append(nm)
        p += 20
    exports = []
    exp_name = None
    p = rva_to_off(dirs[0][0]) if dirs[0][0] else None
    if p is not None and p + 40 <= len(data):
        (_c, _t, _maj, _min, name_rva, base, nfunc, nname,
         _addr_func, addr_names, addr_ord) = struct.unpack_from(
            "<IIHHIIIIIII", data, p)
        exp_name = cstr_at(name_rva)
        names_p = rva_to_off(addr_names)
        ord_p = rva_to_off(addr_ord)
        if names_p is not None and ord_p is not None:
            for i in range(min(nname, 4096)):
                if names_p + i * 4 + 4 > len(data) or \
                        ord_p + i * 2 + 2 > len(data):
                    break
                nrva = struct.unpack_from("<I", data, names_p + i * 4)[0]
                ordi = struct.unpack_from("<H", data, ord_p + i * 2)[0]
                exports.append({"name": cstr_at(nrva),
                                "ordinal": base + ordi})
    resources = []

    def walk_res(rva, depth, path):
        p = rva_to_off(rva)
        if p is None or p + 16 > len(data) or depth > 3:
            return
        _c, _t, _maj, _min, _named, count = struct.unpack_from(
            "<IIHHHH", data, p)
        for i in range(min(count, 512)):
            ep = p + 16 + i * 8
            if ep + 8 > len(data):
                break
            name_id, target = struct.unpack_from("<II", data, ep)
            label = name_id & 0x7FFFFFFF
            if name_id & 0x80000000:
                sp = rva_to_off(dirs[2][0] + label)
                if sp is not None and sp + 2 <= len(data):
                    ln = struct.unpack_from("<H", data, sp)[0]
                    label = data[sp + 2:sp + 2 + ln * 2].decode(
                        "utf-16-le", "replace")
            if target & 0x80000000:
                walk_res(dirs[2][0] + (target & 0x7FFFFFFF), depth + 1,
                         path + [label])
            else:
                dp = rva_to_off(dirs[2][0] + target)
                if dp is not None and dp + 16 <= len(data):
                    drva, dsize = struct.unpack_from("<II", data, dp)
                    resources.append({"path": path + [label],
                                      "rva": drva, "size": dsize,
                                      "file_off": rva_to_off(drva)})
    if dirs[2][0]:
        walk_res(dirs[2][0], 0, [])
    return {"machine": machine, "is_dll": bool(characteristics & 0x2000),
            "is64": is64, "sections": sections, "imports": imports,
            "exports": exports, "export_name": exp_name,
            "resources": resources, "dirs": dirs}


def _parse_typelib_msft(tl):
    """MSFT type library：header/typeinfo 數/名稱表/字串表/匯入 TLB。
    成員（func/var）記錄深層解析未實作，明標未解。"""
    if len(tl) < 0x54 or tl[:4] != b"MSFT":
        return None
    hdr = [struct.unpack_from("<I", tl, i * 4)[0] for i in range(21)]
    nr = hdr[8]
    if nr > 100000:
        return None
    dir_off = 0x54 + nr * 4
    segs = []
    for s in range(15):
        if dir_off + s * 16 + 16 > len(tl):
            segs.append((0xFFFFFFFF, 0))
            continue
        off, length = struct.unpack_from("<II", tl, dir_off + s * 16)
        segs.append((off, length))
    names = []
    # seg7 名稱表：8B ff 前綴 + [len][flags][hash][name pad4][dword][dword]
    if segs[7][0] != 0xFFFFFFFF:
        p = segs[7][0] + 8
        end = min(segs[7][0] + segs[7][1], len(tl))
        while p + 4 <= end and len(names) < 20000:
            ln = tl[p]
            if ln == 0 or p + 4 + ln > end:
                break
            name = tl[p + 4:p + 4 + ln].decode("latin1", "replace")
            if not all(32 <= ord(c) < 127 for c in name):
                break
            names.append({"name": name, "flags": tl[p + 1],
                          "is_typeinfo": tl[p + 1] == 0x38})
            p += 4 + ((ln + 3) & ~3) + 8
    strings = []
    if segs[8][0] != 0xFFFFFFFF:
        p = segs[8][0]
        end = min(segs[8][0] + segs[8][1], len(tl))
        while p + 2 <= end and len(strings) < 20000:
            ln = struct.unpack_from("<H", tl, p)[0]
            if ln == 0 or ln > 4096 or p + 2 + ln > end:
                break
            raw_s = tl[p + 2:p + 2 + ln]
            if not all(32 <= c < 127 for c in raw_s):
                break
            strings.append(raw_s.decode("latin1"))
            p += 2 + ((ln + 3) & ~3)
    import_files = []
    if segs[2][0] != 0xFFFFFFFF:
        chunk = tl[segs[2][0]:segs[2][0] + segs[2][1]]
        for m in re.finditer(rb"[ -~]{4,}\.(?:TLB|OLB|OCX|DLL)",
                             chunk, re.I):
            import_files.append(m.group().decode("latin1"))
    return {"lcid": hdr[3], "version_word": hdr[5],
            "typeinfo_count": nr, "name_count_header": hdr[12],
            "names": names, "strings": strings,
            "import_files": import_files,
            "segments": [{"off": o, "length": l} for o, l in segs]}


def analyze_pe_dll_bytes(data, filename=""):
    """PE DLL/OCX 靜態進階報告：匯出/匯入/資源/type library/ActiveX
    註冊匯出/VB runtime 判定。VB5/6 本體解碼不在範圍，明標。"""
    pe = _pe_parse(data)
    if pe is None:
        return None
    ext = os.path.splitext(filename)[1].lower()
    upper_imports = [s.upper() for s in pe["imports"]]
    vb_version = None
    for dll, ver in (("MSVBVM60.DLL", 6), ("MSVBVM50.DLL", 5),
                     ("VB40032.DLL", 4)):
        if dll in upper_imports:
            vb_version = ver
            break
    export_names = [e["name"] for e in pe["exports"] if e["name"]]
    activex = [n for n in ("DllRegisterServer", "DllUnregisterServer",
                           "DllGetClassObject", "DllCanUnloadNow",
                           "DllInstall") if n in export_names]
    typelib = None
    typelib_source = None
    # 資源中找 MSFT（TYPELIB 資源型別名或內容魔數）
    for r in pe["resources"]:
        if r["file_off"] is not None and \
                data[r["file_off"]:r["file_off"] + 4] == b"MSFT":
            typelib = _parse_typelib_msft(
                data[r["file_off"]:r["file_off"] + r["size"]])
            typelib_source = f"資源 {r['path']}"
            break
    if typelib is None:
        idx = data.find(b"MSFT")
        if idx >= 0:
            typelib = _parse_typelib_msft(data[idx:])
            typelib_source = "檔案內 MSFT 魔數掃描（推定）"
    return {"file": filename, "size": len(data), "format": "PE",
            "is_dll": pe["is_dll"], "is64": pe["is64"],
            "is_ocx": ext == ".ocx", "vb_version": vb_version,
            "sections": [s["name"] for s in pe["sections"]],
            "imports": pe["imports"], "exports": pe["exports"],
            "export_name": pe["export_name"],
            "activex_exports": activex,
            "resources": [{"path": r["path"], "size": r["size"]}
                          for r in pe["resources"]],
            "typelib": typelib, "typelib_source": typelib_source,
            "unresolved": [
                "VB5/6 OCX/DLL 本體（p-code/native）解碼不在本解碼器"
                "範圍（VB1-3 NE 為主），僅靜態辨識與 type library 名稱層",
                "type library 成員（func/var）記錄與類別歸屬深層解析"
                "未實作：名稱表全列、歸屬未解",
            ]}


def render_pe_dll(result):
    lines = [f"檔案：{result['file']}（{result['size']} B）PE"
             f"{'64' if result['is64'] else '32'}"
             f"{' DLL' if result['is_dll'] else ''}"
             f"{' OCX' if result['is_ocx'] else ''}"]
    if result["vb_version"]:
        lines.append(f"VB 版本：VB{result['vb_version']}"
                     "（runtime import 證實；本體解碼不在範圍）")
    lines.append("區段：" + ", ".join(result["sections"]))
    if result["imports"]:
        lines.append("imports：" + ", ".join(result["imports"][:30]))
    if result["exports"]:
        lines.append(f"匯出 {len(result['exports'])}："
                     + ", ".join(f"{e['name']}@{e['ordinal']}"
                                 for e in result["exports"][:40]
                                 if e["name"]))
    if result["activex_exports"]:
        lines.append("ActiveX 註冊匯出：" + ", ".join(
            result["activex_exports"]))
    if result["resources"]:
        lines.append(f"資源 {len(result['resources'])} 項："
                     + ", ".join(f"{r['path']}({r['size']}B)"
                                 for r in result["resources"][:20]))
    tl = result.get("typelib")
    if tl:
        lines.append(f"Type library（{result['typelib_source']}）："
                     f"typeinfo {tl['typeinfo_count']}、名稱表 "
                     f"{len(tl['names'])}（表頭計數 "
                     f"{tl['name_count_header']}）、字串 {len(tl['strings'])}"
                     f"、lcid={tl['lcid']:#x}")
        if tl["import_files"]:
            lines.append("  匯入 TLB：" + ", ".join(tl["import_files"]))
        type_names = [n["name"] for n in tl["names"] if n["is_typeinfo"]]
        if type_names:
            lines.append("  型別名（flags=0x38，推定）：" + ", ".join(
                type_names[:60]))
        lines.append("  名稱表：" + ", ".join(
            n["name"] for n in tl["names"][:80]))
        if tl["strings"]:
            lines.append("  字串表（前 20）：" + " | ".join(
                tl["strings"][:20]))
    else:
        lines.append("Type library：未找到 MSFT（無或格式未解）")
    for u in result.get("unresolved") or []:
        lines.append("未解：" + u)
    return "\n".join(lines)
