#!/usr/bin/env python3
import os
HERE=os.path.dirname(os.path.abspath(__file__))
p=os.path.join(HERE,"vb1_decoder.py");src=open(p,encoding="utf-8").read()

old='''    event_by_proc = {}
    for form in forms:
        for e in form["events"]:
            event_by_proc.setdefault((e["seg"], e["proc_index"]), e)
    proc_label, proc_name_source, call_names = {}, {}, {}
    event_named_count = 0'''
new='''    event_by_proc = {}
    events_by_proc = {}
    for form in forms:
        for e in form["events"]:
            event_by_proc.setdefault((e["seg"], e["proc_index"]), e)
            events_by_proc.setdefault((e["seg"], e["proc_index"]),
                                      []).append(e)
    # 呼叫點 nargs（operand0）供簽名參數數交叉驗證
    call_nargs_by_desc = {}
    for d in seg_data:
        for insn in d["insns"]:
            if insn["token"] in VB23_DIRECT_CALL_TOKENS[version] \\
                    and len(insn["operands"]) >= 2:
                call_nargs_by_desc.setdefault(
                    insn["operands"][1], set()).add(insn["operands"][0])
    proc_label, proc_name_source, call_names = {}, {}, {}
    proc_signature = {}
    event_named_count = 0'''
assert old in src;src=src.replace(old,new)

old2='''            ev = event_by_proc.get((seg_idx, i))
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
                source = "推定（模組+序號；原名不在 exe 內）"'''
new2='''            ev = event_by_proc.get((seg_idx, i))
            if ev and ev.get("is_form"):
                # VB 慣例表單處理器名為 Form_<事件>（與表單名無關）
                label = f"Form_{ev['event']}"
                source = ("事件處理器證實（表單尾段 index + runtime "
                          "Form eventmap）；原名拼法 Form_ 為 VB 慣例"
                          "推定")
                event_named_count += 1
            elif ev and ev.get("control"):
                label = f"{ev['control']}_{ev['event']}"
                source = ("事件處理器證實：控制項真名（表單定義）+"
                          "事件名（尾段 index + 事件表）；原名拼法"
                          f"推定（{ev['class_guess']}，"
                          f"index {ev.get('event_index')}）")
                event_named_count += 1
            elif ev:
                label = f"{base}_Proc{i}"
                source = ("推定序號（事件處理器，控制項名未對到，"
                          f"index {ev.get('event_index')}）")
            else:
                label = f"{base}_Proc{i}"
                source = "推定（模組+序號；原名不在 exe 內）"'''
assert old2 in src;src=src.replace(old2,new2)

old3='''            proc_label[(seg_idx, i)] = label
            proc_name_source[(seg_idx, i)] = source
            desc = desc_map.get(proc["start"])
            if desc is not None:
                call_names[desc["desc_off"]] = label'''
new3='''            proc_label[(seg_idx, i)] = label
            proc_name_source[(seg_idx, i)] = source
            desc = desc_map.get(proc["start"])
            if desc is not None:
                call_names[desc["desc_off"]] = label
            _nargs_set = (call_nargs_by_desc.get(desc["desc_off"])
                          if desc else None)
            _call_nargs = (next(iter(_nargs_set))
                           if _nargs_set and len(_nargs_set) == 1
                           else None)
            _sig = _vb23_signature(
                desc["words"] if desc else None, event=ev,
                call_nargs=_call_nargs)
            _sig["call_nargs"] = sorted(_nargs_set) if _nargs_set else []
            _sig["nargs_consistent"] = bool(
                _call_nargs is not None
                and _sig.get("nparam") == _call_nargs)
            _sig["event_bindings"] = len(
                events_by_proc.get((seg_idx, i), []))
            _sig["text"] = _vb23_signature_text(label, _sig)
            proc_signature[(seg_idx, i)] = _sig'''
assert old3 in src;src=src.replace(old3,new3)

# pseudo proc signature header
old4='''def _vb23_pseudo_proc(version, proc_name, insns, call_names,
                      seg_idx=None, controls=None, form_name=None,
                      name_source=None, indirect_map=None):'''
new4='''def _vb23_pseudo_proc(version, proc_name, insns, call_names,
                      seg_idx=None, controls=None, form_name=None,
                      name_source=None, indirect_map=None,
                      signature=None):'''
assert old4 in src;src=src.replace(old4,new4)

old5='''    lines = [f"' === {proc_name}（{src}） ==="] + struct_lines
    return lines, stats'''
new5='''    if signature and signature.get("text"):
        lines = [signature["text"] + f"  ' {src}",
                 f"' 簽名：{signature.get('source', '')}"
                 + ("；參數名/ByVal-ByRef 為標準慣例推定"
                    if signature.get("types_proven")
                    and signature.get("params") else "")
                 ] + struct_lines + [f"End {signature['kind']}"]
    else:
        lines = [f"' === {proc_name}（{src}） ==="] + struct_lines
    return lines, stats'''
assert old5 in src;src=src.replace(old5,new5)

# pass signature at call site + store in proc report
old6='''            lines, pstats = _vb23_pseudo_proc(
                version, label, proc["insns"], call_names,
                seg_idx=seg_idx, controls=controls,
                form_name=form["name"] if form else None,
                name_source=proc_name_source[(seg_idx, i)],
                indirect_map=indirect_map)'''
new6='''            lines, pstats = _vb23_pseudo_proc(
                version, label, proc["insns"], call_names,
                seg_idx=seg_idx, controls=controls,
                form_name=form["name"] if form else None,
                name_source=proc_name_source[(seg_idx, i)],
                indirect_map=indirect_map,
                signature=proc_signature.get((seg_idx, i)))'''
assert old6 in src;src=src.replace(old6,new6)

old7='''                "event": ev,
                "is_init": False, "f3": None, "ff": None,'''
new7='''                "event": ev,
                "signature": proc_signature.get((seg_idx, i)),
                "is_init": False, "f3": None, "ff": None,'''
assert old7 in src;src=src.replace(old7,new7)

# totals: events named + signature stats
old8='''    total["events_total"] = sum(len(f["events"]) for f in forms)
    total["events_named_control"] = event_named_count'''
new8='''    total["events_total"] = sum(len(f["events"]) for f in forms)
    total["events_named"] = sum(
        1 for f in forms for e in f["events"]
        if not e["event"].startswith("event_idx"))
    total["events_named_control"] = event_named_count
    _sigs = list(proc_signature.values())
    total["sig_procs"] = len(_sigs)
    total["sig_kind_proven"] = sum(1 for s in _sigs
                                   if s.get("kind_proven"))
    total["sig_nparam_proven"] = sum(1 for s in _sigs
                                     if s.get("nparam_proven"))
    total["sig_types_proven"] = sum(1 for s in _sigs
                                    if s.get("types_proven"))
    total["sig_full_proven"] = sum(
        1 for s in _sigs if s.get("kind_proven")
        and s.get("nparam_proven") and s.get("types_proven")
        and (s.get("kind") == "Sub" or s.get("return_type")))
    total["sig_functions"] = sum(1 for s in _sigs
                                 if s.get("kind") == "Function")
    total["sig_subs"] = sum(1 for s in _sigs
                            if s.get("kind") == "Sub")'''
assert old8 in src;src=src.replace(old8,new8)
open(p,"w",encoding="utf-8").write(src);print("step3 ok")
