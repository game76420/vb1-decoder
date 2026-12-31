def analyze_vb4(exe_path, data, ne, vb_runtime, handlers,
                runtime_info, runtime_warning,
                module_filter=None, proc_filter=None):
    """VB4 16-bit 容器/表單/控制項 + 程序切分/事件綁定/
    Declare/公開成員/屬性/圖片（p-code 敘述未解明標）。
    第三十九輪 B：描述子→handler slot→stub→proc body 鏈、
    Declare entry 定案、TYPELIB kind 分類、lt 圖片。"""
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
    typelib_members, project_name = _vb4_typelib_members(
        ne, named_res, form_names)
    if project_name is None:
        project_name = next((n for n in typelib_names
                             if n not in form_names), None)
    public_member_entries = [
        e for e in typelib_members
        if e["category"] not in ("IUnknown", "project",
                                 "form_or_class")]
    # 同名跨 typelib 去重（ctltk VBDriverInstance 兩份）
    _seen_pm, _pm_unique = set(), []
    for e in public_member_entries:
        if e["name"] not in _seen_pm:
            _seen_pm.add(e["name"])
            _pm_unique.append(e)
    public_member_entries = _pm_unique
    public_members = [e["name"] for e in public_member_entries]
    class_modules = [e["name"] for e in typelib_members
                     if e["category"] == "form_or_class"
                     and e["name"] not in form_names]
    # p-code segment 盤點 + Declare entry 定案
    pcode_segments, string_literals = [], []
    declares = _vb4_parse_declares(ne)
    for seg in ne.segments:
        if seg["flags"] != 0x1D10:
            continue
        blob = ne.segment_bytes(seg)
        lits = [m.group().decode("latin1")
                for m in re.finditer(rb"[ -~]{4,}", blob)]
        pcode_segments.append({
            "segment": seg["index"], "length": seg["length"],
            "string_literal_count": len(lits),
            "declare_candidates": sum(
                1 for d in declares if d["segment"] == seg["index"])})
        string_literals.extend(lits)
    for d in declares:
        d["signature"] = (
            f"' Declare {d['name']}"
            + (f" Lib \"{d['dll']}\"" if d["dll"] else "")
            + " (Sub/Function/params unresolved; "
              f"sig_field={d['sig_field']})")
        d["name_confidence"] = d["confidence"]
        d["signature_complete"] = False
    # 描述子 / stub / 事件綁定
    descriptors = _vb4_parse_descriptors(ne)
    stubs = _vb4_parse_stubs(ne)
    stub_by_off = collections.defaultdict(list)
    for s in stubs:
        stub_by_off[s["off"]].append(s)
    assigned, uniq_controls, ctl_by_key = _vb4_match_descriptors(
        forms, descriptors, stubs)
    events_all, procs_all = [], []
    stub_refs = collections.Counter()
    for r in descriptors:
        match = assigned.get(id(r))
        for h in r["handlers"]:
            cand_stubs = stub_by_off.get(h["stub_off"], [])
            stub = cand_stubs[0] if len(cand_stubs) == 1 else None
            if stub is not None:
                stub_refs[(stub["segment"], stub["off"])] += 1
            if match is not None:
                fi, ctl, grade = match
                form, cname, cls = forms[fi], ctl["name"], \
                    ctl["class_guess"]
            else:
                fi, form, cname, cls, grade = None, None, None, \
                    _FP_CLASS_NAMES.get(
                        (r["guid_byte"] - 0x1A) // 8
                        if r["guid_byte"] >= 0x1A else -1), "未解（同鍵多表單）"
            event_name, event_grade = None, None
            if h["slot"] == 10 and cls in _VB4_EVENT_SLOT10:
                event_name = _VB4_EVENT_SLOT10[cls]
                event_grade = "證實（slot10 首要事件）"
            elif (cls, h["slot"]) in _VB4_EVENT_CANDIDATES:
                event_name = _VB4_EVENT_CANDIDATES[(cls, h["slot"])]
                event_grade = "推定（slot 候選）"
            ev = {
                "form": form["name"] if form else None,
                "control": cname, "class_guess": cls,
                "control_index": r["index"],
                "descriptor_segment": r["segment"],
                "descriptor_off": r["off"],
                "guid_byte": r["guid_byte"],
                "slot": h["slot"], "event": event_name,
                "event_grade": event_grade,
                "match_grade": grade,
                "stub_off": h["stub_off"], "y": h["y"],
                "stub_segments": [s["segment"] for s in cand_stubs],
                "seg": stub["segment"] if stub else None,
                "proc_body_off": stub["body_off"] if stub else None,
                "proc_index": None,
            }
            events_all.append(ev)
            if form is not None:
                form["events"].append(ev)
    # proc 清單（stub 切分；簽名未解明標）
    for idx, s in enumerate(sorted(
            stubs, key=lambda x: (x["segment"], x["off"]))):
        refs = stub_refs.get((s["segment"], s["off"]), 0)
        procs_all.append({
            "index": idx, "segment": s["segment"],
            "stub_off": s["off"], "body_off": s["body_off"],
            "body_bytes": s["body_bytes"],
            "a_field": s["a_field"], "c_field": s["c_field"],
            "header_hex": s["header_hex"],
            "header_pattern": s["header_pattern"],
            "event_refs": refs,
            "kind": "event_handler" if refs else "non_event_or_ambiguous",
            "signature": None,
            "signature_grade": "未解（Sub/Function/參數/回傳）",
            "name": None})
    # 模組骨架：表單模組（含事件 proc 骨架）+ 標準模組
    modules = []
    for form in forms:
        lines = [f"' VB4 表單模組 {form['name']}（seg"
                 f"{form['segment']}@{form['segment_offset']:#x}，"
                 "控制項/幾何/caption 證實；事件綁定見下，"
                 "程序體 p-code 敘述未解，不猜）"]
        for c in form["control_records"]:
            lines.append(
                f"'   {c['class_guess']} {c['name']}"
                + (f" Caption={c['caption']!r}"
                   if c["caption"] is not None else "")
                + (f" 幾何={c['geometry']}" if c["geometry"] else ""))
        form_procs = []
        for ev in form["events"]:
            ename = ev["event"] or f"Slot{ev['slot']}"
            pname = f"{ev['control']}_{ename}"
            form_procs.append({
                "name": pname, "segment": ev["seg"],
                "stub_off": ev["stub_off"],
                "body_off": ev["proc_body_off"],
                "event": ev["event"], "slot": ev["slot"],
                "signature": None,
                "signature_grade": "未解（事件參數）"})
            lines.append(
                f"Private Sub {pname}()  ' stub seg{ev['seg']}"
                f"@{ev['stub_off']:#x} body@{ev['proc_body_off']} "
                f"slot{ev['slot']} {ev['event_grade'] or '事件名未解'}"
                "；程序體未解")
            lines.append("End Sub")
        modules.append({
            "name": form["name"], "segment": form["segment"],
            "rcdata_id": None, "is_form": True, "declares": [],
            "procs": form_procs,
            "pseudo_basic": {form["name"]: lines}})
    if public_members or declares or class_modules:
        lines = ["' VB4 標準模組/公開成員（TYPELIB 名稱證實存在，"
                 "分類/歸屬推定；程序體未解）"]
        for e in public_member_entries:
            lines.append(f"' Public {e['name']} "
                         f"[{e['category']}] kind={e['kind']:#x}"
                         "（簽名/程序體未解）")
        for n in class_modules:
            lines.append(f"' 類別模組 {n}（TYPELIB 證實存在，"
                         "成員/程序體未解）")
        for d in declares:
            lines.append(d["signature"] + f"  ' {d['confidence']}")
        modules.append({
            "name": project_name or "Module1", "segment": None,
            "rcdata_id": None, "is_form": False,
            "declares": declares,
            "procs": [{"name": e["name"], "signature": None,
                       "signature_grade": "未解",
                       "category": e["category"]}
                      for e in public_member_entries
                      if "proc" in e["category"]],
            "pseudo_basic": {"public": lines}})
    ctl_total = sum(len(f["control_records"]) for f in forms)
    props_total = props_ok = props_named = 0
    for form in forms:
        streams = [(form.get("appearance") or {}, "Form")] + [
            (c.get("appearance") or {}, c["class_guess"])
            for c in form["control_records"]]
        for app, cls in streams:
            if app.get("parse_ok"):
                props_ok += 1
            for pid in (app.get("props") or {}):
                props_total += 1
                if _vb4_prop_name(cls, int(pid)):
                    props_named += 1
    streams_total = len(forms) + ctl_total
    pictures_all = [p for f in forms for p in f.get("pictures", [])] + \
        [p for f in forms for c in f["control_records"]
         for p in c.get("pictures", [])]
    totals = {
        "forms": len(forms), "iid_forms": len(iid_forms),
        "controls_total": ctl_total,
        "controls_named": sum(1 for f in forms
                              for c in f["control_records"]
                              if c["name"]),
        "control_records": ctl_total,
        "control_count_total": ctl_total,
        "unique_controls": len(uniq_controls),
        "form_caption": sum(1 for f in forms if f["caption"]),
        "form_caption_not_stored": sum(
            1 for f in forms if not f["caption"]),
        "form_geometry": sum(1 for f in forms if f["geometry"]),
        "control_geometry": sum(1 for f in forms
                                for c in f["control_records"]
                                if c["geometry"]),
        "control_caption": sum(1 for f in forms
                               for c in f["control_records"]
                               if c["caption"] is not None),
        "menus": sum(1 for f in forms for c in f["control_records"]
                     if c["menu"]),
        "pictures": len(pictures_all),
        "pictures_decoded_format": sum(
            1 for p in pictures_all if p.get("format")),
        "pcode_segments": len(pcode_segments),
        "pcode_bytes": sum(s["length"] for s in pcode_segments),
        "string_literals": len(string_literals),
        "public_members": len(public_members),
        "public_procs": sum(1 for e in public_member_entries
                            if "proc" in e["category"]),
        "public_variables": sum(
            1 for e in public_member_entries
            if "variable" in e["category"]),
        "class_modules": len(class_modules),
        "declare_candidates": len(declares),
        "declares_complete": sum(1 for d in declares if d["complete"]),
        "declares_tail_inferred": sum(
            1 for d in declares if not d["complete"]),
        "descriptors": len(descriptors),
        "descriptors_matched_proven": sum(
            1 for v in assigned.values() if v[2] == "證實"),
        "descriptors_matched_inferred": sum(
            1 for v in assigned.values() if v[2] != "證實"),
        "descriptors_ambiguous": len(descriptors) - len(assigned),
        "procs": len(procs_all),
        "proc_stubs": len(stubs),
        "proc_body_in_segment": sum(
            1 for s in stubs if s["body_in_segment"]),
        "proc_header_pattern": sum(
            1 for s in stubs if s["header_pattern"]),
        "proc_event_refs": sum(1 for p in procs_all
                               if p["event_refs"]),
        "pseudo_statements": 0, "pseudo_restored": 0,
        "events_total": len(events_all),
        "events_bound_form": sum(1 for e in events_all if e["form"]),
        "events_stub_unique": sum(
            1 for e in events_all if len(e["stub_segments"]) == 1),
        "events_named_proven": sum(
            1 for e in events_all
            if e["event_grade"] and e["event_grade"].startswith("證實")),
        "events_named_inferred": sum(
            1 for e in events_all
            if e["event_grade"] and e["event_grade"].startswith("推定")),
        "prop_streams_total": streams_total,
        "prop_streams_parse_ok": props_ok,
        "props_total": props_total,
        "props_named": props_named,
    }
    # 完成度：程序切分/描述子/Declare 提升，token/敘述仍 0，
    # 明標不可與 VB1-3 敘述嚴格口徑直接比較。
    components = {
        "程序切分": {"weight": 0.15, "value": 0.7},
        "token 對齊解碼": {"weight": 0.20, "value": 0.0},
        "token 語意命名": {"weight": 0.15, "value": 0.0},
        "型別/BOS 分類": {"weight": 0.10, "value": 0.0},
        "描述子/符號對應": {"weight": 0.15, "value": 0.8},
        "呼叫/Declare": {"weight": 0.10, "value": 0.5},
        "偽 Basic 還原": {"weight": 0.15, "value": 0.2},
    }
    percent = round(100 * sum(c["weight"] * c["value"]
                              for c in components.values()), 1)
    return {
        "vb_version": 4, "vb_runtime_import": vb_runtime,
        "is_vb1": False, "supported": True, "partial": True,
        "runtime_warning": runtime_warning,
        "ne": ne.summary(),
        "project": {"name": project_name, "files": [],
                    "iid_forms": iid_forms,
                    "class_modules": class_modules},
        "runtime": runtime_info, "skipped_resources": [],
        "forms": forms, "modules": modules, "naming": None,
        "proc_names": {}, "totals": totals,
        "typelib_names": typelib_names,
        "typelib_members": typelib_members,
        "public_members": public_members,
        "public_member_entries": public_member_entries,
        "pcode_segments": pcode_segments,
        "string_literals": string_literals[:2000],
        "declares": declares,
        "descriptors": [{k: v for k, v in r.items()}
                        for r in descriptors],
        "proc_stubs": procs_all,
        "events": events_all,
        "named_resources": named_res,
        "completion": {"percent": percent,
                       "components": components,
                       "note": "VB4 容器/表單/程序切分完成度估計；"
                               "p-code 敘述解碼 0%，不可與 VB1-VB3 "
                               "敘述嚴格口徑比較"},
    }


