
# ===========================================================================
# 第二十二輪 E：競品功能面（專案匯出/散裝二進位 FRM 轉文字/格式掃描/
# 復原報告/UPX 偵測）。只學公開宣稱功能面，不拆競品核心。
# 匯出原則：屬性值照解析值（appearance.props 原始 prop id->值）；
# 屬性名依 runtime propmap（VB2/VB3 證實、VB1 借 VB2 表推定）；
# 生成名/推定值/未解 prop 以 ASCII 註解明標（FRM 為 latin1 ANSI，
# 中文註解會破壞原字串位元組，故 FRM/MAK/VBP 註解用英文標籤，
# 中文說明在復原報告.md）。FRX 為原始圖片 payload 串接 +
# "file.frx":OFFSET 參照，未實測 VB3/VB6 IDE 載入，不宣稱可開。
# ===========================================================================

_EXP_RUNTIME_ONLY = {"Name", "hWnd", "hDC", "Parent", "Image",
                     "ActiveControl", "ActiveForm", "ListCount",
                     "SelCount", "NewIndex", "Database", "Recordset",
                     "Fonts", "FontCount", "Index"}
_EXP_BOOL_NAMES = {"Enabled", "Visible", "Checked", "Default",
                   "Cancel", "AutoRedraw", "AutoSize", "WordWrap",
                   "MultiLine", "Sorted", "Stretch", "MaxButton",
                   "MinButton", "ControlBox", "KeyPreview",
                   "ClipControls", "MDIChild", "FontTransparent",
                   "TabStop", "HideSelection", "Exclusive",
                   "ReadOnly", "DataChanged", "WindowList"}


def _exp_sanitize(name, fallback):
    s = re.sub(r"[^A-Za-z0-9_]", "_", str(name or ""))
    if not s or s[0].isdigit():
        s = fallback + s
    return s[:40]


def _exp_prop_name(version, cls, pid):
    table = _EXP_PROP_NAMES.get(2 if version == 1 else version, {})
    names = table.get(cls)
    if names and isinstance(pid, int) and 0 <= pid < len(names):
        nm = names[pid].strip()
        return nm or None
    return None


def _exp_fmt_str(v):
    return '"' + str(v).replace('"', '""') + '"'


def _exp_fmt_value(version, cls, pid, name, val):
    """回 (文字值, 類別)；類別 named/comment。"""
    typ = _FP_PROP_TYPES.get((cls, pid))
    if isinstance(val, str):
        return _exp_fmt_str(val), "named"
    if isinstance(val, float):
        return repr(val), "named"
    if isinstance(val, int):
        if typ == "color" or (name or "").endswith("Color"):
            return "&H%08X&" % (val & 0xFFFFFFFF), "named"
        if typ == "bool" or name in _EXP_BOOL_NAMES:
            return ("-1   'True" if val else "0   'False"), "named"
        return str(val), "named"
    return None, "comment"


class _ExpStats:
    def __init__(self):
        self.parsed_props = 0        # appearance.props 項數（不含 TAIL）
        self.exported_named = 0      # 以真屬性名匯出的 prop 數
        self.exported_comment = 0    # 以註解保留原始值的 prop 數
        self.lost_props = 0          # 無法匯出（圖片 payload 缺等）
        self.inferred_lines = 0      # 非 props 來源的推定行（幾何掃描等）
        self.inferred_prop_names = 0  # VBX 推定屬性名匯出數
        self.tail_comments = 0
        self.controls = 0
        self.controls_generated_name = 0
        self.controls_vbx = 0
        self.controls_unknown_class = 0
        self.pictures = 0
        self.picture_bytes = 0
        self.picture_sentinel = 0
        self.procs = 0
        self.procs_exported = 0
        self.declares = 0
        self.declares_comment = 0
        self.forms = 0
        self.modules_bas = 0
        self.frx_entries = []

    def as_dict(self):
        d = dict(self.__dict__)
        d["prop_export_ratio"] = (
            round((self.exported_named + self.exported_comment)
                  / self.parsed_props, 4) if self.parsed_props else None)
        d["prop_named_ratio"] = (
            round(self.exported_named / self.parsed_props, 4)
            if self.parsed_props else None)
        return d


_EXP_VBX_CAPTION_PID = {"VBX:SSCommand": (11, 22), "VBX:SSFrame": (11,),
                        "VBX:SSCheck": (11,), "VBX:SSOption": (11,),
                        "VBX:SSPanel": (15,), "VBX:Label3D": (11,),
                        "VBX:Mh3dButn": (11,), "VBX:CGroupBox": (0,),
                        "VBX:MhThreed": (33,), "VBX:MDIChild": (7,),
                        "VBX:vsInForm": (13,), "VBX:ctCHECK": (24,),
                        "VBX:BL3DPush": (12,)}
_EXP_VBX_TAB_PID = {"VBX:SSFrame": 20, "VBX:SSCheck": 20,
                    "VBX:SSOption": 20, "VBX:SSPanel": 13,
                    "VBX:SSCommand": 20, "VBX:MhCardDeck": 9,
                    "VBX:Grid": 16, "VBX:Label3D": 20,
                    "VBX:Mh3dButn": 20, "VBX:MMControl": 10}


def _exp_vbx_prop_name(cls, pid):
    """VBX 屬性名（推定，證據為既有 _FP_* 對映表/MODEL 盤點）。
    回 (name, kind) kind=geom/font/None；無對映回 (None, None)。"""
    if pid in _fp_geom_pids(cls):
        return "Left", "geom"
    if pid in _EXP_VBX_CAPTION_PID.get(cls, ()):
        return "Caption", None
    if pid == _FP_FONT_PROP.get(cls, 12) and \
            _FP_PROP_TYPES.get((cls, pid)) == "font":
        return "FontName", "font"
    for field, (mp, _tier) in _FP_COLOR_MAP.items():
        if mp.get(cls) == pid:
            return {"back_color": "BackColor",
                    "fore_color": "ForeColor",
                    "border_color": "BorderColor",
                    "fill_color": "FillColor"}[field], None
    ev = _FP_EV_MAP.get(cls)
    if ev:
        if ev[0] == pid:
            return "Enabled", None
        if ev[1] == pid:
            return "Visible", None
    if _EXP_VBX_TAB_PID.get(cls) == pid:
        return "TabIndex", None
    if _FP_PROP_TYPES.get((cls, pid)) == "pic":
        return "Picture", None
    return None, None


def _exp_prop_lines(version, cls, ctl, frx, stats, target_vb6):
    """單一控制項/表單的屬性行（不含 Begin/End）。frx 為
    _ExpFrx 或 None。ctl 需 appearance/geometry/caption/pictures/
    array_index/menu。"""
    lines = []
    app = ctl.get("appearance") or {}
    props = {}
    for k, v in (app.get("props") or {}).items():
        if k == "TAIL":
            stats.tail_comments += 1
            lines.append(f"' [event-tail] ff{v[0]} {v[1]}"
                         " (raw, not a design property)")
            continue
        try:
            props[int(k)] = v
        except (TypeError, ValueError):
            stats.parsed_props += 1
            stats.exported_comment += 1
            lines.append(f"' [unresolved] prop_{k} = {v!r} (raw)")
    # 圖片 payload 佇列（依 prop id）
    pic_queue = {}
    for p in ctl.get("pictures") or []:
        pic_queue.setdefault(p.get("prop"), []).append(p)
    geom_done = False
    caption_done = False
    for pid in sorted(props):
        val = props[pid]
        stats.parsed_props += 1
        name = _exp_prop_name(version, cls, pid)
        vbx_inferred = False
        if name is None and cls.startswith("VBX:"):
            name, _kind = _exp_vbx_prop_name(cls, pid)
            vbx_inferred = name is not None
        typ = _FP_PROP_TYPES.get((cls, pid))
        # 幾何四元組 -> Left/Top/Width/Height（或 X1..Y2 單值另走）
        if typ in ("geom8", "geom16") and isinstance(val, (list, tuple)) \
                and len(val) == 4:
            names4 = [_exp_prop_name(version, cls, pid + i)
                      for i in range(4)]
            if not all(names4) and vbx_inferred:
                names4 = ["Left", "Top", "Width", "Height"]
            if all(names4):
                for nm, vv in zip(names4, val):
                    lines.append(f"{nm} = {int(vv)}")
                stats.exported_named += 1
                if vbx_inferred:
                    stats.inferred_prop_names += 1
                geom_done = True
                continue
        if typ == "scale4" and isinstance(val, (list, tuple)):
            for nm, vv in zip(("ScaleLeft", "ScaleTop", "ScaleWidth",
                               "ScaleHeight"), val):
                lines.append(f"{nm} = {vv!r}   ' [inferred mapping]")
            stats.exported_named += 1
            continue
        if typ == "font" and isinstance(val, (list, tuple)) \
                and len(val) == 3:
            fname, fsize, flag = val
            if target_vb6:
                lines.append("BeginProperty Font")
                lines.append(f"   Name = {_exp_fmt_str(fname)}")
                lines.append(f"   Size = {fsize!r}")
                lines.append("   Charset = 0   ' [generated]")
                lines.append("   Weight = %d   ' [inferred from flag]"
                             % (700 if flag & 1 else 400))
                lines.append("   Underline = %d"
                             % (-1 if flag & 4 else 0))
                lines.append("   Italic = %d" % (-1 if flag & 2 else 0))
                lines.append("   Strikethrough = %d"
                             % (-1 if flag & 8 else 0))
                lines.append("EndProperty")
            else:
                lines.append(f"FontName = {_exp_fmt_str(fname)}")
                lines.append(f"FontSize = {fsize!r}")
                lines.append("FontBold = %d" % (-1 if flag & 1 else 0))
                lines.append("FontItalic = %d"
                             % (-1 if flag & 2 else 0))
                lines.append("FontStrikethru = %d"
                             % (-1 if flag & 8 else 0))
                lines.append("FontUnderline = %d"
                             % (-1 if flag & 4 else 0))
            stats.exported_named += 1
            if vbx_inferred:
                stats.inferred_prop_names += 1
            continue
        if typ == "pic" or (isinstance(val, (list, tuple))
                            and val and val[0] == "pic"):
            ln = val[1] if len(val) > 1 else None
            pic = None
            queue = pic_queue.get(pid) or []
            if queue:
                pic = queue.pop(0)
            if ln in (-1, 0) or (pic and pic.get("sentinel")):
                stats.picture_sentinel += 1
                stats.exported_comment += 1
                lines.append(f"' [no-picture] {name or 'prop_%d' % pid}"
                             f" sentinel len={ln} (not set at design time)")
                continue
            if pic and pic.get("payload") and frx is not None and name:
                ref = frx.add(pic["payload"], cls, name,
                              pic.get("format"))
                lines.append(f"{name} = {ref}")
                stats.exported_named += 1
                stats.pictures += 1
                stats.picture_bytes += len(pic["payload"])
                continue
            stats.lost_props += 1
            lines.append(f"' [lost] {name or 'prop_%d' % pid} picture"
                         f" len={ln} payload not recovered")
            continue
        if name is None or name in _EXP_RUNTIME_ONLY:
            stats.exported_comment += 1
            why = "runtime-only" if name else "unresolved prop id"
            lines.append(f"' [{why}] prop_{pid}"
                         f"{' (' + name + ')' if name else ''}"
                         f" = {val!r} (raw value preserved)")
            continue
        text, kind = _exp_fmt_value(version, cls, pid, name, val)
        if text is None:
            stats.exported_comment += 1
            lines.append(f"' [unresolved] prop_{pid} ({name})"
                         f" = {val!r} (raw value preserved)")
            continue
        lines.append(f"{name} = {text}"
                     + ("   ' [inferred VBX prop name]"
                        if vbx_inferred else ""))
        stats.exported_named += 1
        if vbx_inferred:
            stats.inferred_prop_names += 1
        if name == "Caption":
            caption_done = True
    # 圖片在 pictures 清單但 props 無對應 pic 項（掃描找回者）
    for pid, queue in sorted(pic_queue.items(),
                             key=lambda kv: (kv[0] is None, kv[0])):
        for pic in queue:
            if pic.get("sentinel") or not pic.get("payload"):
                continue
            name = _exp_prop_name(version, cls, pid) if pid else None
            if name and frx is not None:
                ref = frx.add(pic["payload"], cls, name,
                              pic.get("format"))
                lines.append(f"{name} = {ref}   ' [inferred: picture"
                             " recovered by scan, not in prop stream]")
                stats.inferred_lines += 1
                stats.pictures += 1
                stats.picture_bytes += len(pic["payload"])
    # 選單專屬欄位（menu dict，非 appearance.props）
    menu = ctl.get("menu")
    if cls == "Menu" and menu:
        if menu.get("caption") is not None and not caption_done:
            lines.append(f"Caption = {_exp_fmt_str(menu['caption'])}")
            stats.parsed_props += 1
            stats.exported_named += 1
            caption_done = True
        for field, nm in (("checked", "Checked"), ("enabled", "Enabled"),
                          ("visible", "Visible")):
            raw_key = {"checked": None, "enabled": "prop05_raw",
                       "visible": "prop02_raw"}[field]
            stored = (menu.get(raw_key) is not None) if raw_key \
                else bool(menu.get(field))
            if stored:
                lines.append(f"{nm} = {-1 if menu.get(field) else 0}")
                stats.parsed_props += 1
                stats.exported_named += 1
        if menu.get("shortcut_code"):
            lines.append(f"Shortcut = {menu['shortcut_code']}"
                         f"   ' [inferred code: {menu.get('shortcut')}]")
            stats.parsed_props += 1
            stats.exported_comment += 1
    # caption 掃描值（props 無 Caption 槽時）
    if not caption_done and ctl.get("caption") is not None \
            and cls in ("Label", "CommandButton", "CheckBox",
                        "OptionButton", "Frame", "Form") \
            or (not caption_done and cls.startswith("VBX:")
                and ctl.get("caption")):
        lines.append(f"Caption = {_exp_fmt_str(ctl['caption'])}"
                     "   ' [inferred: caption from scan, prop slot"
                     " absent]")
        stats.inferred_lines += 1
        caption_done = True
    # 幾何掃描值（props 無幾何槽時）
    if not geom_done and ctl.get("geometry") and cls != "Menu":
        g = ctl["geometry"]
        if cls == "Line" and ctl.get("line_points"):
            x1, y1, x2, y2 = ctl["line_points"]
            lines += [f"X1 = {x1}   ' [inferred: line endpoints]",
                      f"Y1 = {y1}", f"X2 = {x2}", f"Y2 = {y2}"]
        elif len(g) == 4:
            lines += [f"Left = {int(g[0])}   ' [inferred: geometry"
                      " from scan, prop slot absent]",
                      f"Top = {int(g[1])}", f"Width = {int(g[2])}",
                      f"Height = {int(g[3])}"]
        stats.inferred_lines += 1
    if ctl.get("array_index") is not None:
        lines.append(f"Index = {int(ctl['array_index'])}")
        stats.inferred_lines += 1
    return lines


class _ExpFrx:
    """FRX 容器：原始 payload 串接，參照 "file.frx":OFFSET（hex）。
    非 StdPicture 序列化，IDE 載入未實測（復原報告明標）。"""

    def __init__(self, filename):
        self.filename = filename
        self.data = bytearray()
        self.entries = []

    def add(self, payload, cls, prop_name, fmt):
        off = len(self.data)
        self.data += payload
        self.entries.append({"offset": off, "bytes": len(payload),
                             "class": cls, "property": prop_name,
                             "format": fmt})
        return f'"{self.filename}":%04X' % off


def _exp_stream_pictures(stream, cls, existing):
    """循序屬性解析位置補圖片 payload：_fp_picture_spans2 掃描漏
    SSCommand prop23(0x17)/SSRibbon prop17 等（格式驗證不過或
    marker 不在掃描表），但循序文法已錨定 pid+len，payload 即
    位置 end-len..end。回補齊後的 pictures 清單。"""
    out = list(existing or [])
    have = {(p.get("prop"), p.get("bytes")) for p in out
            if p.get("payload")}
    try:
        props, _ok, _err, positions = _fp_parse_props(
            stream, cls, want_pos=True)
    except Exception:
        return out
    for pid, occs in positions.items():
        if not isinstance(pid, int):
            continue
        if _FP_PROP_TYPES.get((cls, pid)) != "pic":
            continue
        val = props.get(pid)
        if not (isinstance(val, (list, tuple)) and len(val) == 2
                and val[0] == "pic" and isinstance(val[1], int)
                and val[1] > 0):
            continue
        if (pid, val[1]) in have:
            continue
        end = occs[0][2]
        if end - val[1] < 0 or end > len(stream):
            continue
        payload = bytes(stream[end - val[1]:end])
        out.append({"prop": pid, "format": _fp_picture_format(payload),
                    "sentinel": False, "bytes": len(payload),
                    "payload": payload,
                    "source": "sequential-prop-position"})
    return out


def _exp_collect_forms(exe_path, report):
    """正規化表單清單：[{name,caption,geometry,appearance,pictures,
    controls:[{name,class_name,parent_pos,depth,menu_level,...}],
    rcdata_id,source}]。優先由 exe 資源重解析（取 payload/容器樹），
    exe 不可用退回 report（無 payload、平坦樹，明標）。"""
    version = report.get("vb_version")
    forms = []
    blobs = {}
    if exe_path and os.path.isfile(exe_path):
        try:
            with open(exe_path, "rb") as fh:
                ne = NEFile(fh.read(), os.path.basename(exe_path))
            for res in ne.resources:
                if res["type"] == "RCDATA":
                    blobs[res["id"]] = ne.resource_bytes(res)
        except Exception:
            blobs = {}
    if version == 1:
        for rid in sorted(blobs):
            blob = blobs[rid]
            if blob[:2] != b"\x23\xcc":
                continue
            parsed = _fp_parse_vb1_form(blob)
            forms.append({
                "name": parsed.get("name"), "caption": parsed.get("caption"),
                "geometry": parsed.get("geometry"),
                "appearance": parsed.get("appearance"),
                "pictures": parsed.get("pictures") or [],
                "controls": parsed.get("controls") or [],
                "rcdata_id": rid, "source": "exe 表單資源重解析"})
        if forms:
            return forms
    if version in (2, 3):
        magic = b"\xff\xcc\x2b\x00" if version == 2 else b"\xff\xcc\x2c\x00"
        for form in report.get("forms") or []:
            blob = blobs.get(form.get("rcdata_id"))
            controls = []
            pictures = []
            appearance = form.get("appearance")
            if blob and blob[:4] == magic:
                recs, _anoms, _s, _a, _e = _fp_parse_vb23_record_list(blob)
                names = form.get("controls") or []
                for rec in recs:
                    if rec["index"] is None:
                        continue
                    info = _fp_parse_control_stream(
                        rec["stream"], form.get("geometry"))
                    idx = rec["index"]
                    controls.append({
                        "index": idx,
                        "name": (names[idx - 1]
                                 if 1 <= idx <= len(names) else None),
                        "array_index": rec.get("array_index"),
                        "caption": info.get("caption"),
                        "class_name": info.get("class_name"),
                        "geometry": info.get("geometry"),
                        "line_points": info.get("line_points"),
                        "menu": info.get("menu"),
                        "pictures": _exp_stream_pictures(
                            rec["stream"], info.get("class_name"),
                            info.get("pictures")),
                        "appearance": info.get("appearance"),
                        "parent_pos": rec.get("parent_pos"),
                        "depth": rec.get("depth") or 0,
                        "pops_before": rec.get("pops_before") or 0})
                _menus = [c for c in controls
                          if c.get("class_name") == "Menu"]
                _levels, _parents = _fp_menu_levels([
                    {"has_children": bool((c.get("menu") or {})
                                          .get("has_children")),
                     "pops_before": c.get("pops_before") or 0}
                    for c in _menus])
                for c, lv in zip(_menus, _levels):
                    c["menu_level"] = lv
                head = blob[15:]
                pictures = _exp_stream_pictures(
                    blob[15:_s], "Form",
                    [_fp_picture_meta(p, with_payload=True)
                     for p in _fp_parse_form_head_pictures(head)])
                appearance = _fp_appearance(blob[15:_s], "Form")
                source = "exe 表單資源重解析"
            else:
                for rec in form.get("control_records") or []:
                    c = dict(rec)
                    c["class_name"] = _fp_clean_class(
                        rec.get("class_guess"))
                    c.setdefault("parent_pos", None)
                    c.setdefault("depth", 0)
                    controls.append(c)
                source = "report（exe 不可用，無 payload/容器樹）"
            forms.append({
                "name": form.get("name"), "caption": form.get("caption"),
                "geometry": form.get("geometry"),
                "appearance": appearance, "pictures": pictures,
                "controls": controls,
                "rcdata_id": form.get("rcdata_id"), "source": source})
        return forms
    # VB1 且 exe 不可用：report forms
    for form in report.get("forms") or []:
        forms.append({
            "name": form.get("name"), "caption": form.get("caption"),
            "geometry": form.get("geometry"),
            "appearance": form.get("appearance"),
            "pictures": form.get("pictures") or [],
            "controls": form.get("controls") or [],
            "rcdata_id": form.get("rcdata_id"),
            "source": "report（exe 不可用，無 payload）"})
    return forms


def _exp_code_lines(module, stats, declares_first=True):
    """模組偽 Basic -> 可匯出行。VB23 程序無 Sub 包裝者補生成包裝
    並明標；(init) 宣告段原樣保留加註解；Declare 簽名原樣/
    未解者註解保留。"""
    lines = []
    if declares_first:
        for decl in module.get("declares") or []:
            stats.declares += 1
            sig = decl.get("signature") or ""
            if sig.startswith("Declare ") and "Function/Sub" not in sig \
                    and "未解" not in sig:
                lines.append(sig)
            else:
                stats.declares_comment += 1
                lines.append(f"' [declare unresolved] {sig}")
        if module.get("declares"):
            lines.append("")
    for key, proc_lines in (module.get("pseudo_basic") or {}).items():
        stats.procs += 1
        body = list(proc_lines)
        if key == "(init)":
            lines.append("' [module init / declarations: pseudo-Basic,"
                         " not original source]")
            lines.extend(body)
            lines.append("")
            stats.procs_exported += 1
            continue
        first_code = next((ln.strip() for ln in body
                           if ln.strip() and not ln.strip()
                           .startswith("'")), "")
        wrapped = first_code.startswith(("Sub ", "Function ",
                                         "Private Sub", "Public Sub",
                                         "Private Function",
                                         "Public Function"))
        if not wrapped:
            name = _exp_sanitize(key, "Proc_")
            lines.append(f"Private Sub {name}()   ' [generated wrapper:"
                         " signature/params not recovered]")
            lines.extend(body)
            lines.append("End Sub")
        else:
            lines.extend(body)
            if not any(ln.strip() == "End Sub" or
                       ln.strip() == "End Function" for ln in body):
                lines.append("End Function" if "Function" in first_code
                             else "End Sub")
        lines.append("")
        stats.procs_exported += 1
    return lines


def _exp_render_form(version, form, module, stats, target_vb6,
                     frm_filename):
    """回 (frm_text, frx_bytes_or_None)。"""
    frx_name = os.path.splitext(frm_filename)[0] + \
        (".frx" if target_vb6 else ".FRX")
    frx = _ExpFrx(frx_name)
    form_name = form.get("name")
    generated_form = not form_name
    if generated_form:
        form_name = f"Form{form.get('rcdata_id') or 1}"
    form_name = _exp_sanitize(form_name, "Form")
    lines = ["VERSION 5.00" if target_vb6 else "VERSION 2.00",
             "' [exported by vb1_decoder v22-E: pseudo-recovery,"
             " not original source; see recovery report]"]
    if generated_form:
        lines.append("' [generated-name] form name not recovered")
    begin_cls = "VB.Form" if target_vb6 else "Form"
    lines.append(f"Begin {begin_cls} {form_name}")
    form_ctl = {"appearance": form.get("appearance"),
                "geometry": form.get("geometry"),
                "caption": form.get("caption"),
                "pictures": form.get("pictures") or [],
                "array_index": None, "menu": None}
    # 表單幾何在 props 內時已展開；Client* 與幾何重複仍照解析值匯出
    for ln in _exp_prop_lines(version, "Form", form_ctl, frx, stats,
                              target_vb6):
        lines.append("   " + ln)
    if target_vb6 and not any(ln.strip().startswith("LinkTopic")
                              for ln in lines):
        lines.append(f'   LinkTopic = "{form_name}"'
                     "   ' [generated]")
        stats.inferred_lines += 1
    controls = form.get("controls") or []
    stats.controls += len(controls)
    # 父子關係：一般控制項 parent_pos；選單以 menu_level 串接
    parents = []
    menu_stack = []
    for pos, ctl in enumerate(controls):
        cls = ctl.get("class_name") or ""
        if cls == "Menu":
            level = ctl.get("menu_level") or 0
            while menu_stack and menu_stack[-1][0] >= level:
                menu_stack.pop()
            parents.append(menu_stack[-1][1] if menu_stack else None)
            menu_stack.append((level, pos))
        else:
            p = ctl.get("parent_pos")
            parents.append(p if isinstance(p, int) and 0 <= p < pos
                           else None)
    children = {}
    roots = []
    for pos, p in enumerate(parents):
        if p is None:
            roots.append(pos)
        else:
            children.setdefault(p, []).append(pos)

    def render(pos, depth):
        ctl = controls[pos]
        ind = "   " * depth
        cls_raw = ctl.get("class_name") or ""
        notes = []
        if cls_raw.startswith("VBX:"):
            cls = cls_raw[4:]
            stats.controls_vbx += 1
            notes.append(f"[VBX class {cls}: requires the original"
                         " .VBX; class name inferred from stream]")
            if target_vb6:
                notes.append("[VBX has no VB6 equivalent; kept as-is,"
                             " will not load in VB6 IDE]")
        elif cls_raw:
            cls = cls_raw
        else:
            cls = f"UnknownClass{ctl.get('index') or pos + 1}"
            stats.controls_unknown_class += 1
            notes.append("[generated-class] control class not recovered")
        name = ctl.get("name")
        if not name:
            name = f"ctl{ctl.get('index') or pos + 1}"
            stats.controls_generated_name += 1
            notes.append("[generated-name] original control name"
                         " empty/not recovered"
                         f" (index {ctl.get('index')})")
        name = _exp_sanitize(name, "ctl")
        for note in notes:
            lines.append(f"{ind}' {note}")
        begin_cls = ("VB." + cls) if target_vb6 and \
            not cls_raw.startswith("VBX:") and cls_raw else cls
        lines.append(f"{ind}Begin {begin_cls} {name}")
        for ln in _exp_prop_lines(version, cls_raw or cls, ctl, frx,
                                  stats, target_vb6):
            lines.append(ind + "   " + ln)
        for child in children.get(pos, []):
            render(child, depth + 1)
        lines.append(f"{ind}End")

    for pos in roots:
        render(pos, 1)
    lines.append("End")
    if target_vb6:
        lines += [f'Attribute VB_Name = "{form_name}"',
                  "Attribute VB_GlobalNameSpace = False",
                  "Attribute VB_Creatable = False",
                  "Attribute VB_PredeclaredId = True",
                  "Attribute VB_Exposed = False"]
    if module is not None:
        lines.append("")
        lines.extend(_exp_code_lines(module, stats))
    stats.forms += 1
    stats.frx_entries.extend(
        dict(e, form=form_name, frx=frx_name) for e in frx.entries)
    return "\n".join(lines) + "\n", (bytes(frx.data) if frx.data else None)


def export_project(exe_path, report, out_dir):
    """專案匯出：VB2/VB3 -> .MAK+文字.FRM+.FRX+.BAS；
    VB1 -> VB6 .vbp/.frm/.frx/.bas。附復原報告.md 與
    export_stats.json。回 stats dict。"""
    version = report.get("vb_version")
    if version not in (1, 2, 3):
        raise ValueError(f"不支援的 VB 版本：{version}")
    target_vb6 = version == 1
    os.makedirs(out_dir, exist_ok=True)
    stats = _ExpStats()
    forms = _exp_collect_forms(exe_path, report)
    modules = report.get("modules") or []
    # 表單 <-> 模組配對：VB23 rcdata_id 相同；VB1 名稱相同
    used_modules = set()
    form_files = []
    used_names = set()
    for form in forms:
        module = None
        for i, m in enumerate(modules):
            if i in used_modules:
                continue
            if version in (2, 3) and m.get("rcdata_id") is not None \
                    and m.get("rcdata_id") == form.get("rcdata_id"):
                module = m
                used_modules.add(i)
                break
            if version == 1 and m.get("is_form") \
                    and m.get("name") and m.get("name") == form.get("name"):
                module = m
                used_modules.add(i)
                break
        base = _exp_sanitize(form.get("name")
                             or f"Form{form.get('rcdata_id') or 1}",
                             "Form")
        fname = base + (".frm" if target_vb6 else ".FRM")
        n = 2
        while fname.lower() in used_names:
            fname = f"{base}{n}" + (".frm" if target_vb6 else ".FRM")
            n += 1
        used_names.add(fname.lower())
        text, frx_data = _exp_render_form(version, form, module, stats,
                                          target_vb6, fname)
        with open(os.path.join(out_dir, fname), "wb") as fh:
            fh.write(text.encode("latin1", "replace"))
        frx_file = None
        if frx_data:
            frx_file = os.path.splitext(fname)[0] + \
                (".frx" if target_vb6 else ".FRX")
            with open(os.path.join(out_dir, frx_file), "wb") as fh:
                fh.write(frx_data)
        form_files.append({"form": form.get("name"), "file": fname,
                           "frx": frx_file, "source": form.get("source"),
                           "controls": len(form.get("controls") or []),
                           "module_matched": module is not None})
    # 其餘模組 -> BAS
    _all_declare_keys = {(d.get("name"), d.get("dll"),
                          d.get("signature"))
                         for m in modules
                         for d in m.get("declares") or []}
    _extra_declares = [d for d in report.get("declares") or []
                       if (d.get("name"), d.get("dll"),
                           d.get("signature"))
                       not in _all_declare_keys] \
        if version in (2, 3) else []
    bas_files = []
    for i, m in enumerate(modules):
        if i in used_modules:
            continue
        raw_name = m.get("name")
        generated = not raw_name or re.fullmatch(r"seg\d+", str(raw_name))
        base = _exp_sanitize(raw_name if not generated
                             else f"Module{i + 1}", "Module")
        fname = base + (".bas" if target_vb6 else ".BAS")
        n = 2
        while fname.lower() in used_names:
            fname = f"{base}{n}" + (".bas" if target_vb6 else ".BAS")
            n += 1
        used_names.add(fname.lower())
        lines = ["' [exported by vb1_decoder v22-E: pseudo-Basic,"
                 " not original source]"]
        if generated:
            lines.append("' [generated-name] module name not recovered"
                         f" (segment/rcdata {m.get('segment')}"
                         f"/{m.get('rcdata_id')})")
        if target_vb6:
            lines.append(f'Attribute VB_Name = "{base}"')
        lines.append("")
        # VB23 Declare 在 report 頂層，未在任何模組出現者掛第一個 BAS
        mod_for_code = m
        if version in (2, 3) and not bas_files and _extra_declares:
            mod_for_code = dict(m)
            mod_for_code["declares"] = list(m.get("declares") or []) + \
                _extra_declares
        lines.extend(_exp_code_lines(mod_for_code, stats))
        with open(os.path.join(out_dir, fname), "w",
                  encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
        stats.modules_bas += 1
        bas_files.append({"module": raw_name, "file": fname,
                          "generated_name": bool(generated)})
    if _extra_declares and not bas_files:
        # 無 BAS 模組可掛：另建 Declares.BAS，不遺失頂層 Declare
        fname = "Declares.BAS"
        lines = ["' [exported by vb1_decoder v22-E: Declare pool]",
                 ""]
        lines.extend(_exp_code_lines(
            {"declares": _extra_declares, "pseudo_basic": {}}, stats))
        with open(os.path.join(out_dir, fname), "w",
                  encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
        stats.modules_bas += 1
        bas_files.append({"module": None, "file": fname,
                          "generated_name": True})
    proj = _exp_sanitize(os.path.splitext(
        os.path.basename(exe_path or "project"))[0], "Project")
    if target_vb6:
        vbp = ["Type=Exe"]
        vbp += [f"Form={f['file']}" for f in form_files]
        vbp += [f"Module={os.path.splitext(b['file'])[0]}; {b['file']}"
                for b in bas_files]
        if form_files:
            vbp.append('Startup="%s"' % os.path.splitext(
                form_files[0]["file"])[0])
        vbp += [f'Name="{proj}"', 'HelpContextID="0"',
                'CompatibleMode="0"', "MajorVer=1", "MinorVer=0",
                "RevisionVer=0", "AutoIncrementVer=0"]
        proj_file = proj + ".vbp"
        with open(os.path.join(out_dir, proj_file), "wb") as fh:
            fh.write(("\r\n".join(vbp) + "\r\n").encode("latin1"))
    else:
        mak = [f["file"] for f in form_files]
        mak += [b["file"] for b in bas_files]
        mak += [f'ExeName="{os.path.basename(exe_path or proj)}"',
                f'Name="{proj}"']
        proj_file = proj + ".MAK"
        with open(os.path.join(out_dir, proj_file), "wb") as fh:
            fh.write(("\r\n".join(mak) + "\r\n").encode("latin1"))
    result = stats.as_dict()
    result.update({"vb_version": version, "target": "VB6" if target_vb6
                   else f"VB{version} text (VERSION 2.00)",
                   "project_file": proj_file, "form_files": form_files,
                   "bas_files": bas_files,
                   "original_project_files":
                       (report.get("project") or {}).get("files") or [],
                   "totals": {k: (report.get("totals") or {}).get(k)
                              for k in ("procs", "pseudo_statements",
                                        "pseudo_restored", "forms")}})
    with open(os.path.join(out_dir, "export_stats.json"), "w",
              encoding="utf-8") as fh:
        json.dump(result, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(out_dir, "復原報告.md"), "w",
              encoding="utf-8") as fh:
        fh.write(_exp_recovery_report(exe_path, report, result))
    return result


def _exp_recovery_report(exe_path, report, st):
    ver = st["vb_version"]
    lines = [
        "# 復原報告（vb1_decoder v22-E 專案匯出）", "",
        f"- 來源：`{os.path.basename(exe_path or '')}`（VB{ver}，"
        "只靜態分析，未執行）",
        f"- 匯出目標：{st['target']}；專案檔 `{st['project_file']}`",
        "- 原始專案檔案清單（exe 內專案資訊）：" +
        (", ".join(st["original_project_files"]) or "（無）"),
        "",
        "## 量化（真值 / 生成 / 遺失）", "",
        f"- 表單 {st['forms']}、BAS 模組 {st['modules_bas']}、"
        f"控制項 {st['controls']}"
        f"（生成名 {st['controls_generated_name']}、"
        f"VBX 類別 {st['controls_vbx']}、"
        f"未知類別 {st['controls_unknown_class']}）",
        f"- 解析屬性值 {st['parsed_props']}：以真屬性名匯出 "
        f"{st['exported_named']}、以註解保留原始值 "
        f"{st['exported_comment']}、遺失 {st['lost_props']}"
        f"（匯出率 {st['prop_export_ratio']}、"
        f"真名率 {st['prop_named_ratio']}）",
        f"- 推定行 {st['inferred_lines']}（幾何/caption 掃描值、"
        "Index、LinkTopic 等，非屬性串流原值，FRM 內註解明標）",
        f"- 事件尾段註解 {st['tail_comments']}"
        "（ff<n> 事件參照原始位元組，非設計屬性）",
        f"- 圖片 {st['pictures']} 張 / {st['picture_bytes']} B 寫入 FRX"
        f"（原始 payload 串接）；無圖哨兵 {st['picture_sentinel']}",
        f"- 程序 {st['procs_exported']}/{st['procs']} 匯出"
        "（偽 Basic；VB2/VB3 程序名除事件處理器外為生成名，"
        "簽名/參數未還原，包裝 Sub 明標 generated）",
        f"- Declare {st['declares']}：其中註解保留 "
        f"{st['declares_comment']}（簽名未解）",
        f"- 偽 Basic 敘述 restored "
        f"{st['totals'].get('pseudo_restored')}/"
        f"{st['totals'].get('pseudo_statements')}（解碼器口徑）",
        "",
        "## 檔案", "",
    ]
    for f in st["form_files"]:
        lines.append(f"- `{f['file']}`"
                     + (f" + `{f['frx']}`" if f["frx"] else "")
                     + f"（表單 {f['form']}，控制項 {f['controls']}，"
                     f"來源 {f['source']}，模組配對 "
                     f"{'是' if f['module_matched'] else '否'}）")
    for b in st["bas_files"]:
        lines.append(f"- `{b['file']}`（模組 {b['module']}"
                     + ("，生成名" if b["generated_name"] else "") + "）")
    lines += [
        "",
        "## 明標與未解", "",
        "- FRM 內 `[generated-name]`/`[generated-class]`/`[inferred]`/"
        "`[unresolved]`/`[runtime-only]`/`[lost]` 註解即生成/推定/遺失"
        "標記；未標記者為解析值 + runtime propmap 屬性名"
        + ("（VB1 屬性名借 VB2 propmap，推定）。" if ver == 1
           else "（VB2/VB3 propmap 證實）。"),
        "- FRX 為原始圖片 payload 串接 + `\"file.frx\":OFFSET` 參照，"
        "非 StdPicture 序列化；未實測 VB3/VB6 IDE 載入，不宣稱可直接"
        "開啟。VBX 控制項需原 .VBX" +
        ("，VB6 無 VBX 對應，匯出僅保留類別名。" if ver == 1 else "。"),
        "- 程序本體為偽 Basic（restored 口徑見上），非原原始碼；"
        "變數/屬性描述子名（var_segN/prop_nn 等）為身分名非原名。",
        "- 專案檔未含 VBX/OCX Reference 行（格式未驗證，不捏造）；"
        "原專案引用的 .VBX/.DLL 見上方原始檔案清單。",
        "- FRM/MAK/VBP 以 latin1 寫出以保留原字串位元組，FRM 內偽"
        " Basic 中文註解因此降為 '?'；BAS 為 UTF-8（含中文註解），"
        "進 IDE 前可能需轉 ANSI。",
    ]
    return "\n".join(lines) + "\n"


def parse_text_frm(text):
    """文字 FRM 回讀解析（匯出驗證用）：Begin/End 樹 + 屬性計數。
    回 {version, root, controls, props_named, props_comment,
    begin_property}。"""
    root = None
    stack = []
    controls = 0
    props_named = 0
    props_comment = 0
    begin_property = 0
    version = None
    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("VERSION"):
            version = line.split()[-1]
            continue
        m = re.match(r"Begin\s+(\S+)\s+(\S+)$", line)
        if m:
            node = {"class": m.group(1), "name": m.group(2),
                    "props": {}, "children": []}
            if stack:
                stack[-1]["children"].append(node)
            elif root is None:
                root = node
            stack.append(node)
            controls += 1
            continue
        if line.startswith("BeginProperty"):
            begin_property += 1
            stack.append({"class": "BeginProperty",
                          "name": line.split()[-1], "props": {},
                          "children": []})
            continue
        if line in ("End", "EndProperty"):
            if stack:
                stack.pop()
            continue
        if not stack:
            continue
        if line.startswith("'"):
            if any(tag in line for tag in
                   ("[unresolved]", "[runtime-only]", "[lost]",
                    "[no-picture]")):
                props_comment += 1
            continue
        m = re.match(r"([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)$", line)
        if m and stack[-1]["class"] != "BeginProperty":
            stack[-1]["props"][m.group(1)] = m.group(2)
            props_named += 1
    return {"version": version, "root": root, "controls": controls,
            "props_named": props_named, "props_comment": props_comment,
            "begin_property": begin_property,
            "unclosed": len(stack)}


def detect_binary_frm(data):
    """散裝二進位表單偵測：回 VB 版本 1/2/3 或 None。
    魔數與 exe 內表單資源相同（VB1 23cc、VB2 ffcc2b00、
    VB3 ffcc2c00）；真散裝 .FRM 未實測，僅以 exe 表單段切出驗證。"""
    if data[:2] == b"\x23\xcc" and len(data) > 15:
        return 1
    if data[:4] == b"\xff\xcc\x2b\x00":
        return 2
    if data[:4] == b"\xff\xcc\x2c\x00":
        return 3
    return None


def convert_binary_frm(data, out_dir, base_name="FORM"):
    """散裝二進位 .FRM（VB1-3）轉文字 .FRM+.FRX+復原報告。
    無名稱清單（VB2/VB3 散裝檔不含 exe 的名稱 RCDATA 時）控制項名
    以生成名明標；無程式碼段（表單 blob 僅設計資料）。"""
    version = detect_binary_frm(data)
    if version is None:
        raise ValueError("不是 VB1-3 二進位表單（魔數不符）")
    os.makedirs(out_dir, exist_ok=True)
    stats = _ExpStats()
    if version == 1:
        parsed = _fp_parse_vb1_form(data)
        form = {"name": parsed.get("name"),
                "caption": parsed.get("caption"),
                "geometry": parsed.get("geometry"),
                "appearance": parsed.get("appearance"),
                "pictures": parsed.get("pictures") or [],
                "controls": parsed.get("controls") or [],
                "rcdata_id": None, "source": "散裝二進位 FRM"}
    else:
        recs, _a, _s, _act, _e = _fp_parse_vb23_record_list(data)
        head_cap, head_geom = _fp_parse_form_head(data[15:])
        appearance = _fp_appearance(data[15:_s], "Form")
        link_topic = (appearance.get("props") or {}).get("36")
        controls = []
        for rec in recs:
            if rec["index"] is None:
                continue
            info = _fp_parse_control_stream(rec["stream"], head_geom)
            controls.append({
                "index": rec["index"], "name": None,
                "array_index": rec.get("array_index"),
                "caption": info.get("caption"),
                "class_name": info.get("class_name"),
                "geometry": info.get("geometry"),
                "line_points": info.get("line_points"),
                "menu": info.get("menu"),
                "pictures": _exp_stream_pictures(
                    rec["stream"], info.get("class_name"),
                    info.get("pictures")),
                "appearance": info.get("appearance"),
                "parent_pos": rec.get("parent_pos"),
                "depth": rec.get("depth") or 0,
                "pops_before": rec.get("pops_before") or 0})
        _menus = [c for c in controls if c.get("class_name") == "Menu"]
        _levels, _p = _fp_menu_levels([
            {"has_children": bool((c.get("menu") or {})
                                  .get("has_children")),
             "pops_before": c.get("pops_before") or 0} for c in _menus])
        for c, lv in zip(_menus, _levels):
            c["menu_level"] = lv
        form = {"name": link_topic if isinstance(link_topic, str)
                and link_topic else None,
                "caption": head_cap, "geometry": head_geom,
                "appearance": appearance,
                "pictures": _exp_stream_pictures(
                    data[15:_s], "Form",
                    [_fp_picture_meta(p, with_payload=True)
                     for p in _fp_parse_form_head_pictures(data[15:])]),
                "controls": controls, "rcdata_id": None,
                "source": "散裝二進位 FRM（無名稱清單，控制項名生成）"}
    base = _exp_sanitize(form.get("name") or base_name, "Form")
    fname = base + (".frm" if version == 1 else ".FRM")
    text, frx_data = _exp_render_form(version, form, None, stats,
                                      version == 1, fname)
    with open(os.path.join(out_dir, fname), "wb") as fh:
        fh.write(text.encode("latin1", "replace"))
    frx_file = None
    if frx_data:
        frx_file = os.path.splitext(fname)[0] + \
            (".frx" if version == 1 else ".FRX")
        with open(os.path.join(out_dir, frx_file), "wb") as fh:
            fh.write(frx_data)
    result = stats.as_dict()
    result.update({"vb_version": version, "file": fname,
                   "frx": frx_file, "form": form.get("name"),
                   "source": form["source"]})
    with open(os.path.join(out_dir, "復原報告.md"), "w",
              encoding="utf-8") as fh:
        fh.write("# 復原報告（散裝二進位 FRM 轉文字）\n\n"
                 f"- VB{version} 二進位表單 -> `{fname}`"
                 + (f" + `{frx_file}`" if frx_file else "") + "\n"
                 f"- 來源：{form['source']}\n"
                 f"- 控制項 {result['controls']}"
                 f"（生成名 {result['controls_generated_name']}）\n"
                 f"- 解析屬性 {result['parsed_props']}：真名匯出 "
                 f"{result['exported_named']}、註解保留 "
                 f"{result['exported_comment']}、遺失 "
                 f"{result['lost_props']}\n"
                 "- 無程式碼段：表單 blob 僅設計資料，事件程序不在"
                 "散裝表單內。\n"
                 "- FRX 為原始 payload 串接，IDE 載入未實測。\n")
    return result


# --- 格式掃描器 -------------------------------------------------------------
def _scan_pe(data):
    """PE 表頭/區段/import DLL 名（靜態）。回 dict 或 None。"""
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
    imports = []

    def rva_to_off(rva):
        for s in sections:
            if s["vaddr"] <= rva < s["vaddr"] + max(s["vsize"],
                                                    s["raw_size"]):
                return s["raw_ptr"] + (rva - s["vaddr"])
        return None

    if dd_base + 16 <= len(data):
        imp_rva, _imp_size = struct.unpack_from("<II", data, dd_base + 8)
        p = rva_to_off(imp_rva) if imp_rva else None
        guard = 0
        while p is not None and p + 20 <= len(data) and guard < 256:
            guard += 1
            fields = struct.unpack_from("<IIIII", data, p)
            if not any(fields):
                break
            name_off = rva_to_off(fields[3])
            if name_off is not None:
                end = data.find(b"\x00", name_off)
                if end > name_off:
                    imports.append(data[name_off:end].decode(
                        "latin1", "replace"))
            p += 20
    return {"machine": machine, "is_dll": bool(characteristics & 0x2000),
            "is64": is64, "sections": [s["name"] for s in sections],
            "imports": imports}


def scan_format_bytes(data, filename=""):
    """格式掃描：VB 版本/p-code/native/非 VB/UPX/DLL-OCX-VBX（NE/PE）。
    只靜態讀表頭/import/特徵，不執行。native/p-code 僅 VB1-3
    （NE+VBRUN 架構即 p-code）與 VB5/6 import 層級判定；VB5/6
    native vs p-code 無樣本驗證，明標未判定。"""
    ext = os.path.splitext(filename)[1].lower()
    out = {"file": filename, "size": len(data), "format": "unknown",
           "vb_version": None, "code_kind": None, "is_dll": False,
           "is_vbx": False, "is_ocx": False, "upx": False,
           "imports": [], "evidence": []}
    # UPX 特徵（PE/ELF 通用標記；UPX 不支援 NE/Win16 封裝）
    if b"UPX!" in data[:4096] or \
            b"This file is packed with the UPX" in data:
        out["upx"] = True
        out["evidence"].append("UPX 標記（UPX!/packed 字串）")
    frm_ver = detect_binary_frm(data)
    if frm_ver:
        out.update(format="binary-frm", vb_version=frm_ver,
                   code_kind="form-design-only")
        out["evidence"].append(f"二進位表單魔數 VB{frm_ver}")
        return out
    head = data[:64].decode("latin1", "replace")
    if head.lstrip().startswith("VERSION") and "Begin " in \
            data[:4096].decode("latin1", "replace"):
        out.update(format="text-frm", code_kind="form-design-only")
        out["evidence"].append("文字 FRM（VERSION/Begin）")
        return out
    if data[:4] == b"\x7fELF":
        out["format"] = "ELF"
        out["evidence"].append("ELF 魔數（非 VB）")
        return out
    if data[:2] != b"MZ":
        out["evidence"].append("非 MZ/FRM/ELF（非 VB 或未知）")
        return out
    pe = _scan_pe(data)
    if pe:
        out.update(format="PE", is_dll=pe["is_dll"],
                   imports=pe["imports"])
        out["evidence"].append(
            f"PE{'64' if pe['is64'] else '32'} 區段 {pe['sections']}")
        if any(s.upper().startswith("UPX") for s in pe["sections"]):
            out["upx"] = True
            out["evidence"].append("UPX 區段名")
        upper = [s.upper() for s in pe["imports"]]
        for dll, ver in (("MSVBVM60.DLL", 6), ("MSVBVM50.DLL", 5),
                         ("VB40032.DLL", 4), ("VB40016.DLL", 4)):
            if dll in upper:
                out["vb_version"] = ver
                out["code_kind"] = "vb5/6 未判定 native/p-code（無樣本）" \
                    if ver >= 5 else "p-code（VB4 runtime 架構）"
                out["evidence"].append(f"import {dll}")
                break
        if ext == ".ocx":
            out["is_ocx"] = True
            out["evidence"].append("副檔名 .ocx（PE DLL）")
        if out["vb_version"] is None:
            out["evidence"].append("PE 無 VB runtime import（非 VB）")
        return out
    # NE / DOS
    try:
        ne = NEFile(data, filename)
    except Exception as exc:
        out["format"] = "MZ/DOS"
        out["evidence"].append(f"MZ 但非 NE/PE（{exc}）")
        return out
    out["format"] = "NE"
    out["is_dll"] = bool(ne.flags & 0x8000)
    out["imports"] = list(ne.imported_modules)
    out["evidence"].append(
        f"NE flags={ne.flags:04x} resident={ne.resident_name}")
    ver, runtime = detect_vb_version(ne.imported_modules)
    if ver:
        out["vb_version"] = ver
        out["code_kind"] = "p-code"
        out["evidence"].append(f"import {runtime}")
    elif runtime:
        out["evidence"].append(f"import {runtime}（其他 VB 版，未支援）")
    if ext == ".vbx":
        out["is_vbx"] = True
        out["evidence"].append("副檔名 .vbx（NE DLL 自訂控制項）")
    if ne.resident_name.upper() in ("VBRUN100", "VBRUN200", "VBRUN300"):
        out["vb_version"] = int(ne.resident_name[-3]) \
            if ne.resident_name[-3].isdigit() else None
        out["code_kind"] = "runtime-dll"
        out["evidence"].append("VB runtime 本體（非使用者程式）")
    if out["vb_version"] is None and not out["is_vbx"]:
        out["evidence"].append("NE 無 VBRUN import（非 VB）")
    return out


def scan_format(path):
    with open(path, "rb") as fh:
        return scan_format_bytes(fh.read(), os.path.basename(path))


def render_scan(scan):
    lines = [f"檔案：{scan['file']}（{scan['size']} B）",
             f"格式：{scan['format']}"
             + (" DLL" if scan["is_dll"] else "")
             + (" VBX" if scan["is_vbx"] else "")
             + (" OCX" if scan["is_ocx"] else ""),
             f"VB 版本：{scan['vb_version'] or '非 VB/未判定'}",
             f"程式碼型態：{scan['code_kind'] or '—'}",
             f"UPX：{'是（偵測到特徵；靜態解包未實作，見報告）' if scan['upx'] else '否'}"]
    if scan["imports"]:
        lines.append("imports：" + ", ".join(scan["imports"][:20]))
    lines.append("證據：" + "；".join(scan["evidence"]))
    return "\n".join(lines)

