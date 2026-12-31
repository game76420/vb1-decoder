#!/usr/bin/env python3
"""v41C apply7: pending_bare 單一 -> 多重佇列。
多引數呼叫的引數準備敘述連續多句 (WINGEN GEDImpt_Proc21
rs("Field") x37 後一併消費), 舊版只看下一敘述即降級。
改為佇列: 後續任一敘述最低深度跌破其結束深度 = 機械消費,
仍須 bare 文字出現在消費敘述渲染才算還原 (not_rendered
降級保留); partial 回滾截斷堆疊者降 unconsumed; 程序尾
未消費降 unconsumed。Select peek 只消費頂層 pending。"""
src = open('vb1_decoder.py', encoding='utf-8').read()

old = '''    pending_bare = None     # (record_idx, end_depth) 待下一敘述消費判定'''
new = '''    pending_bares = []      # v41C: [(record_idx, end_depth, text)]
    def _downgrade_bare(pidx, reason_key, note):
        if records[pidx]["partial"]:
            return
        records[pidx]["partial"] = True
        records[pidx]["notes"].append(note)
        stats["restored"] -= 1
        stats["partial"] += 1
        stats["bare_residual_downgraded"] += 1
        if not records[pidx].get("_bare_reason"):
            reasons[reason_key] += 1'''
assert src.count(old) == 1; src = src.replace(old, new)

# rollback truncation downgrade at loop top
old = '''        if prev_partial:
            del stack[prev_depth:]
            del widths[prev_depth:]
            gfx = None
            gfx_stack = []'''
new = '''        if prev_partial:
            del stack[prev_depth:]
            del widths[prev_depth:]
            gfx = None
            gfx_stack = []
            # v41C: 回滾截斷的 bare 殘留確定未消費
            _keep = []
            for _pb in pending_bares:
                if _pb[1] > len(stack):
                    _downgrade_bare(
                        _pb[0], "bare_residual_unconsumed",
                        "bare 殘留被 partial 回滾截斷，降 partial"
                        "（v41C 誠實降級）")
                else:
                    _keep.append(_pb)
            pending_bares = _keep'''
assert src.count(old) == 1; src = src.replace(old, new)

# consumption check: replace single pending block
start = src.index('        if pending_bare is not None:\n            pidx, pend_depth, bare_text = pending_bare')
end = src.index('        _bare_paren =', start)
new_block = '''        if pending_bares:
            peek = any((i["mnemonic"] or "") in
                       ("CMP_VARIANT_TEST", "STR_EQ_SELECT",
                        "DUP_SELECT", "DUP_SELECT_B", "DUP_SELECT_C")
                       or (i["mnemonic"] or "").startswith(
                           ("SELECT", "IF_BRANCH2"))
                       for i in stmt)
            _joined_parts = " ".join(parts)
            _keep = []
            for _pi, (pidx, pend_depth, bare_text) in \\
                    enumerate(pending_bares):
                consumed = (_min_depth[0] is not None
                            and _min_depth[0] < pend_depth)
                peeked = peek and _pi == len(pending_bares) - 1
                if not consumed and not peeked:
                    _keep.append((pidx, pend_depth, bare_text))
                    continue
                if records[pidx].get("_bare_reason"):
                    _br = records[pidx]["_bare_reason"]
                    reasons[_br] -= 1
                    if reasons[_br] <= 0:
                        del reasons[_br]
                    stats["bare_continuation_restored"] += 1
                _legit = bare_text.startswith(
                    ("Next", "Close", "Open ", "Print", "Line",
                     "PSet", "Circle", "Call ", "End", "Exit",
                     "Return", "GoTo", "If ", "Select", "Case",
                     "For ", "Do", "Loop", "While", "Wend",
                     "MsgBox", "SendKeys", "DoEvents"))
                if consumed and not peeked and not _legit and \\
                        bare_text not in _joined_parts:
                    _downgrade_bare(
                        pidx, "bare_residual_not_rendered",
                        "bare 殘留未出現在消費敘述渲染，降 partial"
                        "（v41C 誠實降級）")
            pending_bares = _keep
'''
src = src[:start] + new_block + src[end:]

old = '''        if (bare_residual or _bare_paren) and not partial:
            pending_bare = (len(records) - 1, len(stack), parts[0])
        elif not rendered_parts and len(parts) == 1 and partial and \\
                set(_delta_reasons) <= {"bare_array_fragment",
                                        "bare_var_ident"}:
            # v24A: 先暫記 restored，下一敘述未消費才回溯降級
            records[-1]["partial"] = False
            stats["restored"] += 1
            stats["partial"] -= 1
            pending_bare = (len(records) - 1, len(stack), parts[0])
            records[-1]["_bare_reason"] = next(iter(_delta_reasons))'''
new = '''        if (bare_residual or _bare_paren) and not partial:
            pending_bares.append(
                (len(records) - 1, len(stack), parts[0]))
        elif not rendered_parts and len(parts) == 1 and partial and \\
                set(_delta_reasons) <= {"bare_array_fragment",
                                        "bare_var_ident"}:
            # v24A: 先暫記 restored，未被後續敘述消費才回溯降級
            records[-1]["partial"] = False
            stats["restored"] += 1
            stats["partial"] -= 1
            pending_bares.append(
                (len(records) - 1, len(stack), parts[0]))
            records[-1]["_bare_reason"] = next(iter(_delta_reasons))'''
assert src.count(old) == 1; src = src.replace(old, new)

old = '''    if pending_bare is not None:
        pidx = pending_bare[0]
        if not records[pidx]["partial"]:
            records[pidx]["partial"] = True
            records[pidx]["notes"].append(
                "bare 殘留至程序尾未消費，降 partial（第十一輪 D）")
            stats["restored"] -= 1
            stats["partial"] += 1
            stats["bare_residual_downgraded"] += 1
            if not records[pidx].get("_bare_reason"):
                reasons["bare_residual_unconsumed"] += 1'''
new = '''    for pidx, _pd, _bt in pending_bares:
        _downgrade_bare(
            pidx, "bare_residual_unconsumed",
            "bare 殘留至程序尾未消費，降 partial（第十一輪 D）")'''
assert src.count(old) == 1; src = src.replace(old, new)
open('vb1_decoder.py', 'w', encoding='utf-8').write(src)
print('ok')
