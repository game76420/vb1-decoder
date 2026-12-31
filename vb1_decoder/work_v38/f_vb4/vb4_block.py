# ===========================================================================
# 第三十八輪 F：VB4 16-bit（NE / VB40016.DLL）支援（張書維追加）
# 證據（work_v38/f_vb4/，11 支真樣本 + VB40016.DLL 935,632 B
# SHA-256 c4f54f9e…b1d0，只靜態分析未執行、未打包）：
# - NE header CRC 欄 "THUN"、flags 0x030a、align_shift=4、import
#   VB40016（唯一 import）；無 RCDATA 表單/project/global。
# - 表單 blob 在 segment 內（可多張同段）：ff cc 2d 00 + count +
#   u32 actual-5 + u32 records_start-9，記錄鏈與 VB2/VB3 相同
#   （_fp_parse_vb23_record_list 全樣本 anomalies=0）；head 內嵌
#   [00][name_len u16][name][00][0d][00 caption_len u16 caption 00]
#   [05 geometry 4xi32]；控制項串流 [00][name][00][class_code]
#   [屬性串流]，class_code 與 VB3 _FP_CLASS_NAMES 一致（Label1/
#   Frame3/CommandButton4/Menu19/Image24 等多例對照名稱前綴證實）。
# - 資源：VERSION/ICON + 每表單 _IID_<FORM> 32B GUID + TYPELIB
#   （SLTG，含專案名/表單名/公開成員名）+ BITMAP。
# - p-code segment flags 0x1d10、descriptor/project segment
#   0x1d50、表單 segment 0x1c10/0x1c50（flags 分類為推定，
#   以 ffcc2d 掃描 + 記錄鏈驗證為準，不靠 flags 判定表單）。
# - VB40016.DLL 無 VB3 式 NEXT（26 ad ff e0）dispatch；seg4 有
#   27 處 jmp cs:[bx+disp] 表格 dispatch 候選。p-code token 空間
#   與 VB3 完全不同（高頻 0x209b/0x0f92/0x3eff…），敘述層解碼
#   本輪未解，明標 partial，不以 VB3 表冒充。
# ===========================================================================

class _Vb4RuntimeInfo:
    """VB40016 runtime 配對資訊（無 handler 模擬，operand 長度未解）。"""
    seg = None
    code = b""
    next_count = 0


def _vb4_named_resources(ne):
    """NE 資源（含字串 type/id 名）：回 [{type_name,id_name,...}]。
    VB4 表單 GUID 資源 type=_IID_<FORM>、TYPELIB 為字串名，
    既有 NEFile.resources 只存數字 id，故另行解析。"""
    data, base = ne.data, ne.ne_off + ne.res_off
    if base + 2 > len(data):
        return []
    shift = struct.unpack_from("<H", data, base)[0]
    pos = base + 2
    out = []

    def _pascal(off):
        if off >= len(data):
            return ""
        ln = data[off]
        return data[off + 1:off + 1 + ln].decode("latin1", "replace")

    while pos + 8 <= len(data):
        rtype, count = struct.unpack_from("<HH", data, pos)
        pos += 8
        if rtype == 0:
            break
        tname = (RES_TYPES.get(rtype & 0x7FFF, str(rtype & 0x7FFF))
                 if rtype & 0x8000 else _pascal(base + rtype))
        for _ in range(count):
            if pos + 12 > len(data):
                break
            off, length, rflags, rid, _h, _u = struct.unpack_from(
                "<HHHHHH", data, pos)
            pos += 12
            out.append({
                "type_name": tname,
                "id_name": (str(rid & 0x7FFF) if rid & 0x8000
                            else _pascal(base + rid)),
                "file_off": off << shift,
                "length": length << shift,
                "flags": rflags})
    return out


def _vb4_caption_from_props(props, class_name):
    """VB4 屬性串流 caption  targeted 提取（證據分級明標）：
    Menu ff03 len16、Label 等 ff00 len16、CommandButton 首 prop
    00 len16。回 (caption, source) 或 (None, None)。"""
    def _str_at(i):
        if i + 2 > len(props):
            return None
        ln = struct.unpack_from("<H", props, i)[0]
        if not (0 < ln <= 512) or i + 2 + ln > len(props):
            return None
        raw = props[i + 2:i + 2 + ln]
        if props[i + 2 + ln:i + 3 + ln] != b"\x00":
            return None
        try:
            txt = raw.decode("latin1")
        except UnicodeDecodeError:
            return None
        if not all(32 <= ord(c) < 127 or c in "\r\n\t" for c in txt):
            return None
        return txt
    if class_name == "Menu" and props[:2] == b"\xff\x03":
        txt = _str_at(2)
        if txt is not None:
            return txt, "vb4-menu-ff03（證實）"
    if props[:1] == b"\x00":
        txt = _str_at(1)
        if txt is not None:
            return txt, "vb4-prop00（證實）"
    idx = props.find(b"\xff\x00")
    while 0 <= idx < 64:
        txt = _str_at(idx + 2)
        if txt is not None:
            return txt, "vb4-ff00（證實）"
        idx = props.find(b"\xff\x00", idx + 1)
    return None, None


def _vb4_geometry_from_props(props, form_geom=None):
    """幾何：首 prop pid 02/04/05 + 4xu16（依類別 propmap 序號，
    多例對照證實）；Timer/Menu 無幾何。"""
    if len(props) >= 9 and props[0] in (2, 4, 5):
        vals = list(struct.unpack_from("<4H", props, 1))
        if vals[2] > 0 and all(v <= 30000 for v in vals):
            return vals
    return None


def _vb4_parse_form_blob(blob, seg_index, seg_off):
    """解析一張 VB4 表單 blob；驗證失敗回 None。"""
    if len(blob) < 20 or blob[:3] != b"\xff\xcc\x2d":
        return None
    recs, anoms, start, actual, end = _fp_parse_vb23_record_list(blob)
    if anoms or not recs or not (2 <= actual - end <= 3):
        return None
    # head: [13]=00 [14:16]=name_len [16:]=name 00 0d ...
    if blob[13] != 0:
        return None
    name_len = struct.unpack_from("<H", blob, 14)[0]
    if not (0 < name_len <= 64) or 16 + name_len > len(blob):
        return None
    try:
        name = blob[16:16 + name_len].decode("ascii")
    except UnicodeDecodeError:
        return None
    if not all(32 <= ord(c) < 127 for c in name):
        return None
    pos = 16 + name_len
    if blob[pos:pos + 2] != b"\x00\x0d":
        return None
    pos += 2
    caption, caption_source = None, None
    if blob[pos:pos + 1] == b"\x00":
        ln = struct.unpack_from("<H", blob, pos + 1)[0]
        raw = blob[pos + 3:pos + 3 + ln]
        if len(raw) == ln and blob[pos + 3 + ln:pos + 4 + ln] == b"\x00":
            caption = raw.decode("latin1", "replace")
            caption_source = "vb4-head-0d00（證實）"
            pos += 4 + ln
    geometry = None
    if blob[pos:pos + 1] == b"\x05" and pos + 17 <= len(blob):
        vals = list(struct.unpack_from("<4i", blob, pos + 1))
        if vals[2] > 0 and vals[3] > 0 and \
                all(-30000 <= v <= 60000 for v in vals):
            geometry = vals
    controls, control_records = [], []
    for r in recs:
        if r["index"] is None:
            continue
        stream = r["stream"]
        cname, class_code, props = None, None, stream
        if stream[:1] == b"\x00":
            e = stream.find(b"\x00", 1)
            if e > 1 and e + 1 < len(stream):
                raw = stream[1:e]
                if all(32 <= c < 127 for c in raw):
                    cname = raw.decode("latin1")
                    class_code = stream[e + 1]
                    props = stream[e + 2:]
        class_name = _FP_CLASS_NAMES.get(
            class_code, f"未知類別 0x{class_code:02x}"
            if class_code is not None else None)
        cap, cap_src = (None, None)
        if class_name not in ("Timer",):
            cap, cap_src = _vb4_caption_from_props(props, class_name)
        geom = _vb4_geometry_from_props(props, geometry)
        # 圖片 payload 計數（既有 span 掃描，transformed 串流）
        pics = []
        try:
            pics = [_fp_picture_meta(p) for p in
                    _fp_picture_spans2(
                        bytes([class_code or 0]) + props, 1)
                    if not p.get("sentinel")]
        except Exception:
            pics = []
        menu = None
        if class_name == "Menu":
            # ff03 caption 後：07 ffff=有子選單、06 ffff=分隔線
            tail = props[2 + 2 + len(cap or "") + 1:] if cap else props
            menu = {"caption": cap,
                    "has_children": tail[:3] == b"\x07\xff\xff",
                    "separator": cap == "-"}
        control_records.append({
            "index": r["index"], "array_index": r["array_index"],
            "mark": r["mark"], "sub": r["sub"], "name": cname,
            "caption": cap, "caption_source": cap_src,
            "caption_confidence": "證實" if cap is not None else None,
            "text": None, "text_source": None,
            "text_confidence": None,
            "class_guess": class_name, "class_code": class_code,
            "geometry": geom,
            "geometry_source": "vb4-geom-pid（證實）" if geom else None,
            "geometry_evidence": None, "outside_form": False,
            "menu": menu, "vbx": None,
            "pops_before": r.get("pops_before") or 0,
            "parent_pos": r.get("parent_pos"),
            "depth": r.get("depth", 0),
            "pictures": pics, "picture_mode": None,
            "font": None, "font_detail": None, "appearance": None,
            "z_index": len(control_records),
            "record_off": seg_off + r["off"]})
        controls.append(cname or "")
    _menus = [c for c in control_records if c.get("menu")]
    _levels, _parents = _fp_menu_levels([
        {"has_children": c["menu"].get("has_children"),
         "pops_before": c.get("pops_before") or 0} for c in _menus])
    for _c, _lv, _par in zip(_menus, _levels, _parents):
        _c["menu_level"] = _lv
        _c["menu_parent"] = (_menus[_par]["name"]
                             if _par is not None else None)
    return {
        "name": name, "caption": caption,
        "caption_source": caption_source,
        "geometry": geometry, "geometry_evidence": None,
        "appearance": None, "rcdata_id": None,
        "segment": seg_index, "segment_offset": seg_off,
        "blob_length": actual, "count_byte": blob[4],
        "controls": controls, "name_count": len(controls) + 1,
        "control_records": control_records, "events": [],
        "pictures": [], "field9": None}


def _vb4_typelib_names(ne, named_res):
    """TYPELIB (SLTG) 名稱字串提取：專案名/表單名/公開成員名。
    分類為推定（SLTG 結構未完整解析），字串本身證實存在。"""
    names = []
    for res in named_res:
        if res["type_name"].upper() != "TYPELIB":
            continue
        blob = ne.data[res["file_off"]:
                       res["file_off"] + res["length"]]
        if blob[:4] != b"SLTG":
            continue
        for m in re.finditer(rb"[A-Za-z_][A-Za-z0-9_]{2,40}\x00", blob):
            txt = m.group()[:-1].decode("latin1")
            if txt not in names and txt not in (
                    "SLTG", "CompObj", "dir", "TYPELIB",
                    "GetTypeInfoCount", "GetTypeInfo",
                    "GetIDsOfNames", "Invoke", "QueryInterface",
                    "AddRef", "Release"):
                names.append(txt)
    return names


def analyze_vb4(exe_path, data, ne, vb_runtime, handlers,
                runtime_info, runtime_warning,
                module_filter=None, proc_filter=None):
    """VB4 16-bit 容器/表單/控制項解析（p-code 敘述未解明標）。"""
    named_res = _vb4_named_resources(ne)
    iid_forms = [r["type_name"][5:] for r in named_res
                 if r["type_name"].upper().startswith("_IID_")]
    forms = []
    for seg in ne.segments:
        blob_seg = ne.segment_bytes(seg)
        i = 0
        while True:
            i = blob_seg.find(b"\xff\xcc\x2d", i)
            if i < 0:
                break
            form = _vb4_parse_form_blob(blob_seg[i:], seg["index"], i)
            if form is not None:
                forms.append(form)
                i += max(form["blob_length"], 4)
            else:
                i += 4
    typelib_names = _vb4_typelib_names(ne, named_res)
    form_names = {f["name"] for f in forms}
    # 專案名：typelib 中第一個非表單名（推定）；公開成員其餘
    project_name = next((n for n in typelib_names
                         if n not in form_names), None)
    public_members = [n for n in typelib_names
                      if n not in form_names and n != project_name]
    # p-code / declare segment 盤點（flags 0x1d10 推定）
    pcode_segments, string_literals, declares = [], [], []
    for seg in ne.segments:
        if seg["flags"] != 0x1D10:
            continue
        blob = ne.segment_bytes(seg)
        lits = [m.group().decode("latin1")
                for m in re.finditer(rb"[ -~]{4,}", blob)]
        # Declare DLL/函式名候選：segment 首部 dll 名串列
        seg_declares = []
        head = blob[:4096]
        dlls = [m.group().decode("latin1") for m in
                re.finditer(rb"(?i)\b(kernel|user|gdi|shell|"
                            rb"comdlg|winmm|toolhelp)\x00", head)]
        funcs = [s for s in lits
                 if re.fullmatch(r"[A-Z][A-Za-z0-9]{3,40}", s)]
        for fn in funcs[:200]:
            seg_declares.append({"dll": dlls[0] if dlls else None,
                                 "name": fn,
                                 "confidence": "推定（字串池）"})
        pcode_segments.append({
            "segment": seg["index"], "length": seg["length"],
            "string_literal_count": len(lits),
            "declare_candidates": len(seg_declares)})
        string_literals.extend(lits)
        declares.extend(seg_declares)
    # 模組骨架：表單模組 + 公開成員（程序體未解明標）
    modules = []
    for form in forms:
        lines = [f"' VB4 表單模組 {form['name']}（seg"
                 f"{form['segment']}@{form['segment_offset']:#x}，"
                 "控制項/幾何/caption 證實；事件程序體 p-code "
                 "敘述未解，不猜）"]
        for c in form["control_records"]:
            lines.append(
                f"'   {c['class_guess']} {c['name']}"
                + (f" Caption={c['caption']!r}"
                   if c["caption"] is not None else "")
                + (f" 幾何={c['geometry']}" if c["geometry"] else ""))
        modules.append({
            "name": form["name"], "segment": form["segment"],
            "rcdata_id": None, "is_form": True, "declares": [],
            "procs": [], "pseudo_basic": {form["name"]: lines}})
    if public_members or declares:
        lines = ["' VB4 標準模組/公開成員（TYPELIB 名稱證實存在，"
                 "歸屬模組推定；程序體未解）"]
        for n in public_members:
            lines.append(f"' Public 成員 {n}（程序體未解）")
        modules.append({
            "name": project_name or "Module1", "segment": None,
            "rcdata_id": None, "is_form": False,
            "declares": [{"name": d["name"], "dll": d["dll"],
                          "signature": f"' Declare 候選 {d['name']}"
                          + (f" Lib \"{d['dll']}\"" if d["dll"] else "")
                          + "（簽名未解）",
                          "name_confidence": d["confidence"]}
                         for d in declares[:100]],
            "procs": [], "pseudo_basic": {"public": lines}})
    ctl_total = sum(len(f["control_records"]) for f in forms)
    totals = {
        "forms": len(forms), "iid_forms": len(iid_forms),
        "controls_total": ctl_total,
        "controls_named": sum(1 for f in forms
                              for c in f["control_records"]
                              if c["name"]),
        "control_records": ctl_total,
        "control_count_total": ctl_total,
        "form_caption": sum(1 for f in forms if f["caption"]),
        "form_geometry": sum(1 for f in forms if f["geometry"]),
        "control_geometry": sum(1 for f in forms
                                for c in f["control_records"]
                                if c["geometry"]),
        "control_caption": sum(1 for f in forms
                               for c in f["control_records"]
                               if c["caption"] is not None),
        "menus": sum(1 for f in forms for c in f["control_records"]
                     if c["menu"]),
        "pictures": sum(len(c["pictures"]) for f in forms
                        for c in f["control_records"]),
        "pcode_segments": len(pcode_segments),
        "pcode_bytes": sum(s["length"] for s in pcode_segments),
        "string_literals": len(string_literals),
        "public_members": len(public_members),
        "declare_candidates": len(declares),
        "procs": 0, "pseudo_statements": 0, "pseudo_restored": 0,
        "events_total": 0,
    }
    # 完成度：容器/表單高、p-code 敘述 0，明標不可與 VB1-3
    # 敘述嚴格口徑直接比較。
    components = {
        "程序切分": {"weight": 0.15, "value": 0.3},
        "token 對齊解碼": {"weight": 0.20, "value": 0.0},
        "token 語意命名": {"weight": 0.15, "value": 0.0},
        "型別/BOS 分類": {"weight": 0.10, "value": 0.0},
        "描述子/符號對應": {"weight": 0.15, "value": 0.5},
        "呼叫/Declare": {"weight": 0.10, "value": 0.2},
        "偽 Basic 還原": {"weight": 0.15, "value": 0.1},
    }
    percent = round(100 * sum(c["weight"] * c["value"]
                              for c in components.values()), 1)
    return {
        "vb_version": 4, "vb_runtime_import": vb_runtime,
        "is_vb1": False, "supported": True, "partial": True,
        "runtime_warning": runtime_warning,
        "ne": ne.summary(),
        "project": {"name": project_name, "files": [],
                    "iid_forms": iid_forms},
        "runtime": runtime_info, "skipped_resources": [],
        "forms": forms, "modules": modules, "naming": None,
        "proc_names": {}, "totals": totals,
        "typelib_names": typelib_names,
        "public_members": public_members,
        "pcode_segments": pcode_segments,
        "string_literals": string_literals[:2000],
        "declares": declares,
        "named_resources": named_res,
        "completion": {"percent": percent,
                       "components": components,
                       "note": "VB4 容器/表單完成度估計；p-code "
                               "敘述解碼 0%，不可與 VB1-VB3 "
                               "敘述嚴格口徑比較"},
    }


def _export_vb4_project(exe_path, report, out_dir):
    """VB4 匯出：VERSION 4.00 文字 FRM + .vbp + BAS 骨架。
    控制項幾何/caption 證實值；程序體未解以註解明標，
    不冒充可編譯完整專案（IDE 實開未測）。"""
    os.makedirs(out_dir, exist_ok=True)
    used = set()
    form_files, form_texts = [], []
    for form in report.get("forms") or []:
        base = _exp_sanitize(form["name"], "Form")
        fname = _exp_filename(base, ".frm", used, True)
        used.add(fname.lower())
        lines = ["VERSION 4.00",
                 f"Begin VB.Form {form['name']}"]
        if form.get("caption") is not None:
            lines.append(f'   Caption         =   '
                         f'{_exp_fmt_str(form["caption"])}')
        if form.get("geometry"):
            g = form["geometry"]
            lines += [f"   ClientHeight    =   {g[3]}",
                      f"   ClientLeft      =   {g[0]}",
                      f"   ClientTop       =   {g[1]}",
                      f"   ClientWidth     =   {g[2]}"]
        for c in form["control_records"]:
            cls = c["class_guess"] or "Label"
            if cls.startswith("未知"):
                lines.append(f"   ' 未知類別控制項 {c['name']} "
                             f"class_code={c['class_code']}（未解）")
                continue
            lines.append(f"   Begin VB.{cls} {c['name']}")
            if c["caption"] is not None and cls != "Menu":
                lines.append(f'      Caption         =   '
                             f'{_exp_fmt_str(c["caption"])}')
            if cls == "Menu" and c["caption"] is not None:
                lines.append(f'      Caption         =   '
                             f'{_exp_fmt_str(c["caption"])}')
            if c["geometry"]:
                g = c["geometry"]
                lines += [f"      Height          =   {g[3]}",
                          f"      Left            =   {g[0]}",
                          f"      Top             =   {g[1]}",
                          f"      Width           =   {g[2]}"]
            if c.get("array_index") is not None:
                lines.append(f"      Index           =   "
                             f"{c['array_index']}")
            lines.append("   End")
        lines.append("End")
        lines.append(f'Attribute VB_Name = "{form["name"]}"')
        lines.append("' [exported by vb1_decoder v38-F: VB4 16-bit "
                     "form design recovered; p-code procedure "
                     "bodies not yet decoded]")
        text = "\r\n".join(lines) + "\r\n"
        form_texts.append((fname, text))
        with open(os.path.join(out_dir, fname), "wb") as fh:
            fh.write(_exp_encode_text(text)[0])
        form_files.append({"form": form["name"], "name": base,
                           "file": fname, "frx": None,
                           "source": f"seg{form['segment']}",
                           "controls": len(form["control_records"]),
                           "module_matched": True})
    bas_files = []
    if report.get("public_members") or report.get("declares"):
        lines = ['Attribute VB_Name = "Module1"',
                 "' [exported by vb1_decoder v38-F: VB4 public "
                 "members from TYPELIB; bodies not decoded]"]
        for n in report.get("public_members") or []:
            lines.append(f"' Public member {n}")
        for d in (report.get("declares") or [])[:100]:
            lines.append(f"' Declare candidate {d['name']}"
                         + (f" Lib \"{d['dll']}\"" if d["dll"] else "")
                         + " (signature unresolved)")
        with open(os.path.join(out_dir, "Module1.bas"), "wb") as fh:
            fh.write(_exp_encode_text(
                "\r\n".join(lines) + "\r\n")[0])
        bas_files.append({"module": "Module1", "file": "Module1.bas",
                          "generated_name": True})
    proj = _exp_sanitize(
        (report.get("project") or {}).get("name")
        or os.path.splitext(os.path.basename(exe_path or "Project"))[0],
        "Project")
    vbp = ["Type=Exe"]
    vbp += [f'Form={f["file"]}' for f in form_files]
    vbp += [f'Module=Module1; {b["file"]}' for b in bas_files]
    if form_files:
        vbp.append(f'Startup="{form_files[0]["form"]}"')
    vbp += [f'Name="{proj}"', "HelpContextID=\"0\"",
            "CompatibleMode=\"0\"", "MajorVer=1", "MinorVer=0",
            "RevisionVer=0", "AutoIncrementVer=0"]
    proj_file = _exp_filename(proj, ".vbp", used, True)
    with open(os.path.join(out_dir, proj_file), "wb") as fh:
        fh.write(("\r\n".join(vbp) + "\r\n").encode("latin1"))
    result = {
        "vb_version": 4, "target": "VB4 text (VERSION 4.00)",
        "project_file": proj_file, "form_files": form_files,
        "bas_files": bas_files, "original_project_files": [],
        "vbx_files": [], "vbx_classes": [], "vbx_inferred": [],
        "ocx_objects": [],
        "startup_form": form_files[0]["form"] if form_files else None,
        "icon_form": form_files[0]["form"] if form_files else None,
        "runtime_warning": report.get("runtime_warning"),
        "ide_risks": [], "ide_risk_count": 0, "ide_risk_forms": 0,
        "totals": {k: (report.get("totals") or {}).get(k)
                   for k in ("procs", "pseudo_statements",
                             "pseudo_restored", "forms")},
        "note": "VB4 表單設計匯出；p-code 程序體未解，"
                "IDE 實開未測，不宣稱可編譯完整專案",
    }
    with open(os.path.join(out_dir, "export_stats.json"), "w",
              encoding="utf-8") as fh:
        json.dump(result, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(out_dir, "復原報告.md"), "w",
              encoding="utf-8") as fh:
        fh.write("# 復原報告（vb1_decoder v38-F VB4 16-bit）\n\n"
                 f"- 來源：`{os.path.basename(exe_path or '')}`"
                 "（VB4 16-bit，只靜態分析，未執行）\n"
                 f"- 表單 {len(form_files)} 張（設計/控制項/"
                 "幾何/caption 證實值）\n"
                 "- p-code 程序體未解（敘述解碼 0%），"
                 "匯出為設計 + 骨架，IDE 實開未測\n")
    return result

