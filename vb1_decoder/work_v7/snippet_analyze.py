def analyze_vb23(exe_path, data, ne, version, vb_runtime, handler,
                 runtime_info, runtime_warning, module_filter=None,
                 proc_filter=None):
    """VB2/VB3 主流程（第七輪）：segment 模組 + seg3 描述子（重定位
    定錨）+ RCDATA 表單/名稱/事件參照 + Declare 池/外部描述子。
    完成度七元件權重同 VB1；描述子元件計身分對應（穩定 id 命名）
    並另報真名率；呼叫分母為真呼叫家族（第六輪 VB3 分母誤分類
    陣列存取，本輪修正，見 README 第七輪）。"""
    forms, project, global_blob, skipped = _vb23_parse_forms(ne, version)
    declare_pool = _vb23_parse_declare_pool(global_blob)
    declare_strings = _vb23_declare_strings(global_blob)
    code_segs = [s for s in ne.segments if s["index"] >= 4]
    if module_filter is not None:
        code_segs = [s for s in code_segs if s["index"] == module_filter]

    seg_data = []
    for seg in code_segs:
        code = ne.segment_bytes(seg)
        insns, desync = _vb23_decode_segment(code, handler, version)
        procs = _vb23_split_procs(insns, len(code))
        seg_data.append({"seg": seg, "code": code, "insns": insns,
                         "desync": desync, "procs": procs})

    # seg3 描述子（全部 code segment 程序數，module_filter 時仍全掃描
    # 以維持 desc_owner/事件投票正確）
    all_proc_counts = {}
    for seg in [s for s in ne.segments if s["index"] >= 4]:
        code = ne.segment_bytes(seg)
        insns, _d = _vb23_decode_segment(code, handler, version)
        all_proc_counts[seg["index"]] = len(_vb23_split_procs(insns,
                                                              len(code)))
    seg3info = _vb23_parse_seg3(ne, version, all_proc_counts)
    seg3 = ne.segment_bytes(ne.segments[2]) if len(ne.segments) >= 3 else b""
    forms = _vb23_parse_form_details(ne, version, forms,
                                     seg3info["desc_owner"])

    # 模組↔表單：事件參照投票（證實級）；無票模組標全域/BAS 推定
    votes = collections.defaultdict(collections.Counter)
    for form in forms:
        for e in form["events"]:
            votes[e["seg"]][form["name"]] += 1
    form_by_name = {f["name"]: f for f in forms}
    seg_form = {}
    for seg_idx, counter in votes.items():
        fname = counter.most_common(1)[0][0]
        seg_form[seg_idx] = {"form": form_by_name.get(fname),
                             "votes": dict(counter),
                             "source": "事件參照投票（證實）"}

    # Declare：池函式 + 外部描述子；link=w23 對應（非零 link 全數吻合
    # 已證實），其餘描述子→函式名對應未驗證，明標不冒充。
    ext_recs = seg3info["ext_records"]
    ext_by_w23 = {}
    for off, w in ext_recs.items():
        if w[23]:
            ext_by_w23.setdefault(w[23], off)
    declares = []
    declare_name_by_desc = {}
    link_matched = 0
    if declare_pool:
        for fn in declare_pool["functions"]:
            desc_off = None
            if fn["link"] not in (0, 0x48) and fn["link"] in ext_by_w23:
                desc_off = ext_by_w23[fn["link"]]
                declare_name_by_desc[desc_off] = fn["name"]
                link_matched += 1
            declares.append({
                "name": fn["name"], "dll": fn["dll"], "link": fn["link"],
                "desc_off": desc_off,
                "signature": f"Declare Function/Sub {fn['name']} "
                             f"Lib \"{fn['dll']}\""
                             "（參數型別/Alias 未解）",
                "name_confidence": (
                    "池記錄定案；描述子對應 link=w23 證實"
                    if desc_off is not None else
                    "池記錄定案；描述子對應未驗證（link=0）"),
                "is_function": False,
            })
    ext_descriptors = []
    for off in sorted(ext_recs):
        w = ext_recs[off]
        ext_descriptors.append({
            "desc_off": off, "w6": w[6], "w10_module_base": w[10],
            "w12": w[12], "w20": w[20], "w23": w[23],
            "return_type_code": (w[6] >> 8) if (w[6] & 0xFF) == 2 else None,
            "name": declare_name_by_desc.get(off),
            "name_source": ("link=w23 對應池函式名"
                            if off in declare_name_by_desc else
                            "未對應（函式名對應未驗證）"),
        })

    # 程序命名：事件參照且有控制項真名者「控制項_事件（推定）」；
    # 其餘推定序號明標。名稱本體不在 exe 邊界維持（直接還原 0%）。
    event_by_proc = {}
    for form in forms:
        for e in form["events"]:
            event_by_proc.setdefault((e["seg"], e["proc_index"]), e)
    proc_label, proc_name_source, call_names = {}, {}, {}
    event_named_count = 0
    for d in seg_data:
        seg_idx = d["seg"]["index"]
        finfo = seg_form.get(seg_idx)
        form = finfo["form"] if finfo else None
        base = form["name"] if form and form["name"] else f"seg{seg_idx}"
        descs = (seg3info["modules"].get(seg_idx) or {}).get("procs") or []
        desc_map = {x["code_off"]: x for x in descs}
        for i, proc in enumerate(d["procs"]):
            ev = event_by_proc.get((seg_idx, i))
            if ev and ev.get("control"):
                label = f"{ev['control']}_{ev['event']}"
                source = ("事件處理器：控制項真名（表單定義）+事件名推定"
                          f"（{ev['class_guess']}，ff{ev['ff']:02x}）")
                event_named_count += 1
            elif ev and ev.get("menu"):
                label = f"{base}_Proc{i}"
                source = (f"推定序號（選單事件處理器，caption="
                          f"{ev.get('caption')!r}，選單控制項名未對到）")
            elif ev:
                label = f"{base}_Proc{i}"
                source = ("推定序號（事件處理器，控制項名未對到，"
                          f"ff{ev['ff']:02x}）")
            else:
                label = f"{base}_Proc{i}"
                source = "推定（模組+序號；原名不在 exe 內）"
            # 同模組同名事件（控制項陣列同名）加序號避免 pseudo 鍵衝突
            if label in {v for (sg, _i), v in proc_label.items()
                         if sg == seg_idx}:
                label = f"{label}_{i}"
                source += "；同名加序號區分"
            proc_label[(seg_idx, i)] = label
            proc_name_source[(seg_idx, i)] = source
            desc = desc_map.get(proc["start"])
            if desc is not None:
                call_names[desc["desc_off"]] = label
    # 外部描述子呼叫目標名（link 對應者用函式名，其餘身分名）
    for off in ext_recs:
        call_names[off] = declare_name_by_desc.get(
            off, f"ext_desc_{off:04x}")

    direct_tokens = VB23_DIRECT_CALL_TOKENS[version]
    indirect_token = VB23_INDIRECT_CALL_TOKEN[version]
    module_reports = []
    total = collections.Counter()
    for d in seg_data:
        seg_idx = d["seg"]["index"]
        finfo = seg_form.get(seg_idx)
        form = finfo["form"] if finfo else None
        base = form["name"] if form and form["name"] else f"seg{seg_idx}"
        controls = form["controls"] if form else []
        descs = (seg3info["modules"].get(seg_idx) or {}).get("procs") or []
        desc_map = {x["code_off"]: x for x in descs}
        proc_reports, pseudo = [], {}
        pseudo_stats = collections.Counter()
        strings = []
        for i, proc in enumerate(d["procs"]):
            label = proc_label[(seg_idx, i)]
            desc = desc_map.get(proc["start"])
            lines, pstats = _vb23_pseudo_proc(
                version, label, proc["insns"], call_names,
                seg_idx=seg_idx, controls=controls,
                form_name=form["name"] if form else None,
                name_source=proc_name_source[(seg_idx, i)])
            pseudo[label] = lines
            pseudo_stats.update(pstats)
            for insn in proc["insns"]:
                if "string" in insn:
                    strings.append(insn["string"])
            ev = event_by_proc.get((seg_idx, i))
            proc_reports.append({
                "desc": desc["desc_off"] if desc else None,
                "name": label,
                "name_source": proc_name_source[(seg_idx, i)],
                "name_direct": None,
                "event": ev,
                "is_init": False, "f3": None, "ff": None,
                "code_start": proc["start"], "code_end": proc["end"],
                "code_len": proc["end"] - proc["start"],
                "endproc_ok": proc["endproc_ok"],
                "entry": {}, "token_count": len(proc["insns"]),
                "desync_off": None, "instructions": proc["insns"],
                "descriptor": ({"desc_off": desc["desc_off"],
                                "code_off": desc["code_off"],
                                "next_code_off": desc["next_code_off"],
                                "words": desc["words"]}
                               if desc else None),
            })
        if d["desync"] is not None and proc_reports:
            proc_reports[-1]["desync_off"] = d["desync"]
        all_insns = d["insns"]
        known = sum(1 for i in all_insns if i["mnemonic"])
        family = sum(1 for i in all_insns if i.get("family"))
        bos_range = VB2_BOS_RANGE if version == 2 else VB3_BOS_RANGE
        type_tokens = VB2_TYPE_TOKENS if version == 2 else VB3_TYPE_TOKENS
        type_toks = [i for i in all_insns
                     if bos_range[0] <= i["token"] <= bos_range[1]
                     or i["token"] in type_tokens]
        type_classified = sum(1 for i in type_toks
                              if i["mnemonic"] and not i.get("family"))
        # 真呼叫：直呼叫目標對到程序/外部描述子計對應；間接 slot
        # 執行期填入、靜態未對應。陣列家族另計，不入呼叫分母。
        calls_direct = calls_indirect = calls_resolved = 0
        calls_proc = calls_ext = calls_other = 0
        array_access = 0
        for insn in all_insns:
            tok, ops = insn["token"], insn["operands"]
            if tok in VB23_ARRAY_TOKENS:
                array_access += 1
            if tok in direct_tokens and len(ops) >= 2:
                calls_direct += 1
                if ops[1] in seg3info["proc_records"]:
                    calls_proc += 1
                    calls_resolved += 1
                elif ops[1] in ext_recs:
                    calls_ext += 1
                    calls_resolved += 1
                else:
                    calls_other += 1
            elif tok == indirect_token and len(ops) >= 2:
                calls_indirect += 1
        calls_total = calls_direct + calls_indirect
        # 描述子 operand：身分對應與真名對應分開計
        slot_ops = [i for i in all_insns
                    if _vb23_is_descriptor_op(i, version)]
        slot_identity = slot_true_named = 0
        operand_classes = collections.Counter()
        for insn in slot_ops:
            val = _vb23_descriptor_operand(insn)
            cls = _vb23_classify_operand(insn["mnemonic"] or "", val)
            operand_classes[cls] += 1
            if cls in ("heap_offset", "prop_id", "control_index",
                       "method_id_small"):
                slot_identity += 1
            if cls == "control_index" and form:
                idx = val - 0x8000
                if idx == 0 or (1 <= idx <= len(controls)
                                and controls[idx - 1]):
                    slot_true_named += 1
        desync_count = 1 if d["desync"] is not None else 0
        symbols = []
        if form:
            symbols = [{"name": c, "off": form["rcdata_id"],
                        "hash": None, "flag": None}
                       for c in form["controls"] if c]
            if proc_filter:
                symbols = [s for s in symbols
                           if proc_filter.lower() in s["name"].lower()]
        stats = {
            "proc_count": len(d["procs"]),
            "proc_endproc_ok": sum(1 for p in d["procs"] if p["endproc_ok"]),
            "token_count": len(all_insns),
            "distinct_tokens": len({i["token"] for i in all_insns}),
            "semantic_known": known,
            "semantic_family": family,
            "semantic_precise": known - family,
            "semantic_generic": 0,
            "semantic_coverage": round(known / len(all_insns), 4)
            if all_insns else 0,
            "type_token_count": len(type_toks),
            "type_classified": type_classified,
            "type_coverage": round(type_classified / len(type_toks), 4)
            if type_toks else 1.0,
            "call_count": calls_total,
            "call_named": calls_resolved,
            "calls_direct": calls_direct,
            "calls_indirect": calls_indirect,
            "calls_resolved": calls_resolved,
            "calls_proc_target": calls_proc,
            "calls_ext_target": calls_ext,
            "calls_other_target": calls_other,
            "array_access_count": array_access,
            "slot_operand_count": len(slot_ops),
            "slot_named": slot_identity,
            "slot_identity": slot_identity,
            "slot_true_named": slot_true_named,
            "slot_coverage": round(slot_identity / len(slot_ops), 4)
            if slot_ops else 1.0,
            "slot_true_name_coverage": round(
                slot_true_named / len(slot_ops), 4) if slot_ops else 0.0,
            "operand_classes": dict(operand_classes),
            "desync_count": desync_count,
            "pseudo": dict(pseudo_stats),
        }
        total.update({
            "procs": stats["proc_count"],
            "procs_ok": stats["proc_endproc_ok"],
            "tokens": stats["token_count"],
            "known": known, "family": family, "generic": 0,
            "precise": known - family,
            "type_toks": len(type_toks),
            "type_classified": type_classified,
            "calls": calls_total, "calls_named": calls_resolved,
            "calls_direct": calls_direct,
            "calls_indirect": calls_indirect,
            "calls_proc_target": calls_proc,
            "calls_ext_target": calls_ext,
            "calls_other_target": calls_other,
            "array_access": array_access,
            "slot_ops": len(slot_ops), "slot_named": slot_identity,
            "slot_identity": slot_identity,
            "slot_true_named": slot_true_named,
            "desyncs": desync_count,
            "pseudo_statements": pseudo_stats["statements"],
            "pseudo_restored": pseudo_stats["restored"],
            "pseudo_else_markers": pseudo_stats["else_markers"],
        })
        mod_info = seg3info["modules"].get(seg_idx) or {}
        module_reports.append({
            "rcdata_id": form["rcdata_id"] if form else None,
            "segment": seg_idx,
            "name": base,
            "name_source": (finfo["source"] if finfo else
                            "全域/BAS 模組（無事件投票，推定）"),
            "form_votes": finfo["votes"] if finfo else {},
            "form_caption": form["caption"] if form else None,
            "form_geometry": form["geometry"] if form else None,
            "control_records": form["control_records"] if form else [],
            "events": [e for e in (form["events"] if form else [])
                       if e["seg"] == seg_idx],
            "module_descriptor": {
                "table": mod_info.get("table"),
                "module_desc_off": mod_info.get("module_desc_off"),
                "module_ok": mod_info.get("module_ok"),
                "words": mod_info.get("module_words"),
            },
            "is_form": bool(form),
            "size": len(d["code"]), "file_off": d["seg"]["file_off"],
            "symbol_count": len(symbols), "symbols": symbols,
            "symbol_pools": [], "symbase": None, "symbase_hits": 0,
            "symbase_second_hits": 0, "code_start": 0,
            "global_chain": None, "slot_names": {}, "naming_v2": None,
            "form_strings": strings[:200],
            "controls": controls,
            "procs": proc_reports,
            "array_tables": {}, "array_assignment_details": [],
            "scalar_assignments": [
                {"name": f"Str_{j}", "value": s,
                 "kind": "string（inline 字串常數）", "slot": None}
                for j, s in enumerate(strings[:100])],
            "declares": declares if seg_idx == (
                seg_data[0]["seg"]["index"] if seg_data else None) else [],
            "pseudo_basic": pseudo,
            "stats": stats,
        })

    def ratio(a, b):
        return a / b if b else 1.0
    components = {
        "程序切分": (0.15, ratio(total["procs_ok"], total["procs"])),
        "token 對齊解碼": (0.20, 1.0 if total["desyncs"] == 0 else
                           ratio(total["procs"] - total["desyncs"],
                                 total["procs"])),
        "token 語意命名": (0.15, ratio(total["known"], total["tokens"])),
        "型別/BOS 分類": (0.10, ratio(total["type_classified"],
                                       total["type_toks"])),
        "描述子/符號對應": (0.15, ratio(total["slot_identity"],
                                         total["slot_ops"])),
        "呼叫/Declare": (0.10, ratio(total["calls_named"], total["calls"])),
        "偽 Basic 還原": (0.15, ratio(total["pseudo_restored"],
                                       total["pseudo_statements"])),
    }
    completion = sum(w * v for w, v in components.values())
    if not module_reports or total["procs"] == 0 or handler is None:
        if handler is None:
            completion = 0.0
            if not runtime_warning:
                runtime_warning = (
                    f"未找到/未指定 {VB_RUNTIME_FILES[version]}，"
                    "token 層未解碼，完成度歸零")
        elif not module_reports or total["procs"] == 0:
            completion = 0.0
    total["forms"] = len(forms)
    total["form_caption"] = sum(1 for f in forms if f["caption"])
    total["form_geometry"] = sum(1 for f in forms if f["geometry"])
    total["control_records"] = sum(len(f["control_records"]) for f in forms)
    total["control_count_total"] = sum(f["count_byte"] or 0 for f in forms)
    total["controls_total"] = sum(len(f["controls"]) for f in forms)
    total["controls_named"] = sum(
        sum(1 for c in f["controls"] if c) for f in forms)
    total["events_total"] = sum(len(f["events"]) for f in forms)
    total["events_named_control"] = event_named_count
    total["proc_name_direct"] = 0
    total["proc_name_total"] = total["procs"]
    total["declare_strings"] = len(declare_strings)
    total["declare_functions"] = len(declares)
    total["ext_descriptors"] = len(ext_descriptors)
    total["declare_link_matched"] = link_matched
    # 池記錄 link 非零（含 DLL 記錄）與外部描述子 w23 對照
    _pool_recs = declare_pool["records"] if declare_pool else []
    _link_nz = [r for r in _pool_recs if r["link"] not in (0, 0x48)]
    total["declare_link_records_nonzero"] = len(_link_nz)
    total["declare_link_records_matched"] = sum(
        1 for r in _link_nz if r["link"] in ext_by_w23)
    return {
        "vb_version": version,
        "vb_runtime_import": vb_runtime,
        "is_vb1": False,
        "supported": True,
        "runtime_warning": runtime_warning,
        "ne": ne.summary(), "project": project, "runtime": runtime_info,
        "skipped_resources": skipped,
        "modules": module_reports,
        "forms": forms,
        "declares": declares,
        "declare_pool": declare_pool,
        "ext_descriptors": ext_descriptors,
        "declare_strings": declare_strings,
        "seg3_length": seg3info["seg3_len"],
        "naming": None,
        "proc_names": {str(k): {"name": v,
                                "source": "直呼叫描述子對應（程序/外部）"}
                       for k, v in sorted(call_names.items())},
        "totals": dict(total),
        "completion": {"percent": round(completion * 100, 1),
                       "components": {k: {"weight": w, "value": round(v, 4)}
                                      for k, (w, v) in components.items()}},
    }


