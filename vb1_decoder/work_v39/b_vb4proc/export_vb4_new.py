def _export_vb4_project(exe_path, report, out_dir):
    """VB4 匯出：VERSION 4.00 文字 FRM + FRX(lt 圖片) + .vbp
    + BAS（Declare/公開成員）+ 事件 proc 骨架。程序體未解以
    註解明標，不冒充可編譯完整專案（IDE 實開未測）。
    第三十九輪 B：巢狀控制項、命名屬性、Font、FRX 圖片、
    VBX class255、strict 自檢（檔案/VBP 引用/FRM Begin-End
    平衡/控制項數/FRX offset 可解析）。"""
    os.makedirs(out_dir, exist_ok=True)
    used = set()
    form_files, form_texts = [], []
    strict = {"checks": 0, "passed": 0, "failures": []}

    def _check(cond, label):
        strict["checks"] += 1
        if cond:
            strict["passed"] += 1
        else:
            strict["failures"].append(label)

    def _pic_lines(pictures, frx_name, frx_data, indent):
        lines = []
        for pic in pictures or []:
            if not pic.get("payload_b64"):
                continue
            payload = _vb4_b64.b64decode(pic["payload_b64"])
            offset = len(frx_data)
            record, _kind = _exp_frx_record_picture(payload, True)
            frx_data.extend(record)
            pname = pic.get("prop_name") or "Picture"
            if pname not in ("Picture", "Icon"):
                pname = "Picture"
            lines.append(
                f"{indent}{pname:<16}=   \"{frx_name}\":{offset:04X}"
                f"   ' {pic.get('format')} {len(payload)}B")
        return lines

    def _prop_lines(cls, appearance, indent, skip):
        lines = []
        for pid_s, val in sorted(
                ((appearance or {}).get("props") or {}).items(),
                key=lambda kv: int(kv[0])):
            pid = int(pid_s)
            if pid in skip:
                continue
            name = _vb4_prop_name(cls, pid)
            if not name or name in skip:
                continue
            if name == "Font" and isinstance(val, dict):
                lines.append(
                    f"{indent}BeginProperty Font "
                    f"{{0BE35204-8F91-11CE-9DE3-00AA004BB851}}")
                lines.append(f"{indent}   Name            =   "
                             f"{_exp_fmt_str(val.get('name', ''))}")
                lines.append(f"{indent}   Size            =   "
                             f"{val.get('size', 8.25)}")
                lines.append(f"{indent}   Weight          =   "
                             f"{val.get('weight', 400)}")
                lines.append(f"{indent}EndProperty")
            elif isinstance(val, str):
                lines.append(f"{indent}{name:<16}=   "
                             f"{_exp_fmt_str(val)}")
            elif isinstance(val, (int, float)):
                lines.append(f"{indent}{name:<16}=   {val}")
        return lines

    for form in report.get("forms") or []:
        base = _exp_sanitize(form["name"], "Form")
        fname = _exp_filename(base, ".frm", used, True)
        used.add(fname.lower())
        frx_name = os.path.splitext(fname)[0] + ".frx"
        frx_data = bytearray()
        lines = ["VERSION 4.00",
                 f"Begin VB.Form {form['name']}"]
        if form.get("caption") is not None:
            lines.append(f'   Caption         =   '
                         f'{_exp_fmt_str(form["caption"])}')
        else:
            lines.append("   ' Caption not stored in exe "
                         "(pid0 absent; default unresolved)")
        if form.get("geometry"):
            g = form["geometry"]
            lines += [f"   ClientHeight    =   {g[3]}",
                      f"   ClientLeft      =   {g[0]}",
                      f"   ClientTop       =   {g[1]}",
                      f"   ClientWidth     =   {g[2]}"]
        lines += _prop_lines("Form", form.get("appearance"), "   ",
                             {0, 5, 33, 35, 53, 54, 55, 56,
                              "Caption", "Picture", "Icon"})
        lines += _pic_lines(form.get("pictures"), frx_name,
                            frx_data, "   ")
        # 巢狀控制項：依 depth/parent_pos 以 stack 產生 Begin/End
        records = form["control_records"]
        open_stack = []   # (record_pos, indent_level)
        for pos, c in enumerate(records):
            depth = c.get("depth") or 0
            while open_stack and open_stack[-1][1] >= depth:
                lines.append("   " * (open_stack.pop()[1] + 1) + "End")
            indent = "   " * (depth + 1)
            cls = c["class_guess"] or "Label"
            if c.get("class_code") == 255:
                vbx = c.get("vbx") or {}
                lines.append(
                    f"{indent}' VBX custom control {c['name']} "
                    f"class={vbx.get('class_name')} "
                    "(class 255; propmap unresolved)")
                lines.append(f"{indent}Begin VB.PictureBox "
                             f"{c['name']}   ' placeholder for VBX")
            elif cls.startswith("未知"):
                lines.append(f"{indent}' unknown class control "
                             f"{c['name']} class_code="
                             f"{c['class_code']} (unresolved)")
                lines.append(f"{indent}Begin VB.Label {c['name']}")
            else:
                lines.append(f"{indent}Begin VB.{cls} {c['name']}")
            if c["caption"] is not None:
                lines.append(f'{indent}   Caption         =   '
                             f'{_exp_fmt_str(c["caption"])}')
            if c.get("text"):
                lines.append(f'{indent}   Text            =   '
                             f'{_exp_fmt_str(c["text"])}')
            if c["geometry"]:
                g = c["geometry"]
                lines += [f"{indent}   Height          =   {g[3]}",
                          f"{indent}   Left            =   {g[0]}",
                          f"{indent}   Top             =   {g[1]}",
                          f"{indent}   Width           =   {g[2]}"]
            if c.get("array_index") is not None:
                lines.append(f"{indent}   Index           =   "
                             f"{c['array_index']}")
            lines += _prop_lines(
                cls, c.get("appearance"), indent + "   ",
                {0, 2, 3, 4, 5, 11, "Caption", "Text", "Picture",
                 "Left", "Top", "Width", "Height", "Index"})
            lines += _pic_lines(c.get("pictures"), frx_name,
                                frx_data, indent + "   ")
            open_stack.append((pos, depth))
        while open_stack:
            lines.append("   " * (open_stack.pop()[1] + 1) + "End")
        lines.append("End")
        lines.append(f'Attribute VB_Name = "{form["name"]}"')
        # 事件 proc 骨架（綁定證據明標，程序體未解）
        for ev in form.get("events") or []:
            ename = ev.get("event") or f"Slot{ev.get('slot')}"
            lines.append(
                f"Private Sub {ev.get('control')}_{ename}()  "
                f"' stub seg{ev.get('seg')}@{ev.get('stub_off'):#x} "
                f"body@{ev.get('proc_body_off')} "
                f"{ev.get('event_grade') or 'event name unresolved'}"
                "; body not decoded")
            lines.append("End Sub")
        lines.append("' [exported by vb1_decoder v39-B: VB4 16-bit "
                     "form design + event binding recovered; "
                     "p-code procedure bodies not yet decoded]")
        text = "\r\n".join(lines) + "\r\n"
        form_texts.append((fname, text))
        with open(os.path.join(out_dir, fname), "wb") as fh:
            fh.write(_exp_encode_text(text)[0])
        frx_file = None
        if frx_data:
            with open(os.path.join(out_dir, frx_name), "wb") as fh:
                fh.write(bytes(frx_data))
            frx_file = frx_name
        form_files.append({"form": form["name"], "name": base,
                           "file": fname, "frx": frx_file,
                           "source": f"seg{form['segment']}",
                           "controls": len(records),
                           "events": len(form.get("events") or []),
                           "module_matched": True})
        # strict：Begin/End 平衡、控制項 Begin 數、FRX offset
        begins = sum(1 for ln in lines
                     if ln.strip().startswith("Begin VB."))
        ends = sum(1 for ln in lines if ln.strip() == "End")
        _check(begins == ends, f"{fname} Begin/End {begins}/{ends}")
        _check(begins == len(records) + 1,
               f"{fname} control Begin {begins} vs {len(records)+1}")
        for m in re.finditer(r'"[^"]+\.frx":([0-9A-Fa-f]+)', text):
            off = int(m.group(1), 16)
            try:
                parse_frx_record(bytes(frx_data), off,
                                 "vb6-picture-lt")
                _check(True, "")
            except Exception:
                _check(False, f"{fname} frx offset {off:#x}")
    bas_files = []
    if report.get("public_members") or report.get("declares"):
        lines = ['Attribute VB_Name = "Module1"',
                 "' [exported by vb1_decoder v39-B: VB4 public "
                 "members/Declares; signatures/bodies unresolved]"]
        for e in report.get("public_member_entries") or []:
            lines.append(f"' Public {e['name']} [{e['category']}] "
                         f"kind={e['kind']:#x}")
        for n in (report.get("project") or {}).get(
                "class_modules") or []:
            lines.append(f"' Class module {n} (members unresolved)")
        for d in report.get("declares") or []:
            lines.append(d.get("signature") or
                         f"' Declare {d['name']}")
            lines.append(f"'   {d.get('confidence')}")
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
    for f in form_files + bas_files:
        _check(os.path.exists(os.path.join(out_dir, f["file"])),
               f"missing {f['file']}")
        if f.get("frx"):
            _check(os.path.exists(os.path.join(out_dir, f["frx"])),
                   f"missing {f['frx']}")
    _check(os.path.exists(os.path.join(out_dir, proj_file)),
           "missing vbp")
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
        "strict": strict,
        "totals": {k: (report.get("totals") or {}).get(k)
                   for k in ("procs", "pseudo_statements",
                             "pseudo_restored", "forms",
                             "events_total", "pictures",
                             "declares_complete")},
        "note": "VB4 表單設計+事件綁定+FRX 圖片匯出；p-code "
                "程序體未解，IDE 實開未測，不宣稱可編譯完整專案",
    }
    with open(os.path.join(out_dir, "export_stats.json"), "w",
              encoding="utf-8") as fh:
        json.dump(result, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(out_dir, "復原報告.md"), "w",
              encoding="utf-8") as fh:
        t = report.get("totals") or {}
        fh.write("# 復原報告（vb1_decoder v39-B VB4 16-bit）\n\n"
                 f"- 來源：`{os.path.basename(exe_path or '')}`"
                 "（VB4 16-bit，只靜態分析，未執行）\n"
                 f"- 表單 {len(form_files)} 張、事件綁定 "
                 f"{t.get('events_bound_form', 0)}/"
                 f"{t.get('events_total', 0)}、proc stub "
                 f"{t.get('proc_stubs', 0)}、圖片 "
                 f"{t.get('pictures', 0)}、Declare 完整 "
                 f"{t.get('declares_complete', 0)}/"
                 f"{t.get('declare_candidates', 0)}\n"
                 f"- strict 自檢 {strict['passed']}/"
                 f"{strict['checks']}（失敗 "
                 f"{strict['failures']}）\n"
                 "- p-code 程序體未解（敘述解碼 0%），"
                 "匯出為設計 + 事件骨架，IDE 實開未測\n")
    return result


