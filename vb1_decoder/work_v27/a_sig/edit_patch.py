p='work_v27/a_sig/vb1_decoder.py'; s=open(p,encoding='utf-8').read()

helpers = '''
# --- 第二十七輪 A：非事件參數型別推定層（與證實分開計）---
# 證據：local operand 為模組描述子 heap 偏移，程序專屬 operand
# 區間依程序序分配（主31+盲21 普查 1617/1618 有序），參數
# 描述子在程序區塊首部、間距 2，區域變數在其後。typed 存取
# mnemonic 定型別類：Single/Double/Currency/Variant/Integer
# 為確定類；Long/String/Far/WordDeref 為 far 指標/字串把手
# 歧義類（事件 ground truth：Integer 參數常以 LOAD_LOCAL_LONG
# 載入 far 指標），不作確定推定。對齊候選（區塊起點）須使
# 全部參數皆有確定類且推定型別序列唯一才採。
# 事件 ground truth 驗證（597 支 nparam>0）：全推定 12 支、
# 正確 10 支（83%）；強型態（operand 數=nparam、間距2、
# 全確定類）8/8。推定不計入 types_proven/完整證實，
# 另存 types_inferred/complete_inferred 明標。
_VB27_DET_CLASSES = {"Single", "Double", "Currency", "Variant",
                     "Integer"}


def _vb27_local_class(mnemonic):
    m = mnemonic or ""
    if "STRING_DEREF" in m or m == "STORE_LOCAL_WORD_C":
        return "WordDeref"
    if "SINGLE" in m:
        return "Single"
    if "DOUBLE" in m:
        return "Double"
    if "CURRENCY" in m:
        return "Currency"
    if "LONG" in m:
        return "Long"
    if "VARIANT" in m:
        return "Variant"
    if "STRING" in m:
        return "String"
    if "INT" in m:
        return "Integer"
    if "TYPED" in m:
        return "Typed"
    if "FAR" in m:
        return "Far"
    if "ADDR" in m:
        return "Addr"
    if "DESC" in m:
        return "Desc"
    return m


def _vb27_proc_local_ops(insns):
    """程序 local operand -> 存取型別類集合（排除暫存/清理形）。"""
    out = {}
    for insn in insns:
        m = insn.get("mnemonic") or ""
        ops = insn.get("operands") or []
        if ("LOCAL" in m and ops and ops[0] < 0x8000
                and m not in ("LOCAL_CLEANUP",
                              "LOAD_LOCAL_VARIANT_ADDR",
                              "STORE_LOCAL_VARIANT")):
            out.setdefault(ops[0], set()).add(_vb27_local_class(m))
    return out


def _vb27_infer_param_types(nparam, uniq_ops, prev_max):
    """唯一全確定對齊才回傳型別 list，否則 None（推定，明標）。"""
    if not nparam or not uniq_ops:
        return None
    lo = min(uniq_ops)
    starts, start = [], lo
    floor = prev_max if prev_max is not None else lo - 2 * nparam
    while start > floor and start > lo - 2 * nparam:
        starts.append(start)
        start -= 2
    if prev_max is None:
        starts.append(lo - 2 * nparam + 2)
    full = set()
    for start in starts:
        if any(o < start for o in uniq_ops):
            continue
        pred = [None] * nparam
        for o, classes in uniq_ops.items():
            if start <= o < start + 2 * nparam and (o - start) % 2 == 0:
                det = classes & _VB27_DET_CLASSES
                if len(det) == 1:
                    pred[(o - start) // 2] = next(iter(det))
        if all(pred):
            full.add(tuple(pred))
    if len(full) == 1:
        return list(next(iter(full)))
    return None


'''
anchor = "def _vb23_signature_text(name, sig):"
assert anchor in s and "_vb27_infer_param_types" not in s
s = s.replace(anchor, helpers + anchor, 1)

# integration: per-seg shared/prev_max + inference in proc loop
old = """        descs = (seg3info["modules"].get(seg_idx) or {}).get("procs") or []
        desc_map = {x["code_off"]: x for x in descs}
        for i, proc in enumerate(d["procs"]):"""
new = """        descs = (seg3info["modules"].get(seg_idx) or {}).get("procs") or []
        desc_map = {x["code_off"]: x for x in descs}
        # 第二十七輪 A：程序專屬 local operand（排除模組共用全域）
        _seg_ops = [_vb27_proc_local_ops(pr["insns"])
                    for pr in d["procs"]]
        _shared_ops = collections.Counter()
        for _ops in _seg_ops:
            _shared_ops.update(_ops.keys())
        _prev_max_list, _pm = [], None
        for _ops in _seg_ops:
            _prev_max_list.append(_pm)
            _uniq = [o for o in _ops if _shared_ops[o] == 1]
            if _uniq:
                _pm = max(_pm or 0, max(_uniq))
        for i, proc in enumerate(d["procs"]):"""
assert old in s
s = s.replace(old, new, 1)

old2 = """            _sig["event_bindings"] = len(
                events_by_proc.get((seg_idx, i), []))
            _sig["text"] = _vb23_signature_text(label, _sig)"""
new2 = """            _sig["event_bindings"] = len(
                events_by_proc.get((seg_idx, i), []))
            # 第二十七輪 A：非事件參數型別推定層（證實分開計；
            # w7 高 byte 為引數框 word 數，奇數/小於 2*nparam
            # 顯示 ByVal Integer 類 1-word 參數，nparam 本身
            # 仍以 w7/呼叫點分級，不因推定升級證實）
            _sig["types_inferred"] = None
            _sig["complete_inferred"] = False
            if (ev is None and _sig.get("kind_proven")
                    and _sig.get("nparam_proven")
                    and not _sig.get("types_proven")):
                _uniq_ops = {o: c for o, c in _seg_ops[i].items()
                             if _shared_ops[o] == 1}
                _inferred = _vb27_infer_param_types(
                    _sig.get("nparam"), _uniq_ops, _prev_max_list[i])
                if _inferred:
                    _sig["types_inferred"] = _inferred
                    _sig["complete_inferred"] = bool(
                        _sig.get("kind") == "Sub"
                        or _sig.get("return_type"))
                    for _prm, _tp in zip(_sig["params"], _inferred):
                        _prm["type_inferred"] = _tp
            _sig["text"] = _vb23_signature_text(label, _sig)"""
assert old2 in s
s = s.replace(old2, new2, 1)

old3 = """    total["sig_functions"] = sum(1 for s in _sigs"""
new3 = """    # 第二十七輪 A：推定完整簽名（與 sig_full_proven 分開計）
    total["sig_full_inferred"] = sum(
        1 for s in _sigs if s.get("complete_inferred"))
    total["sig_full_with_inferred"] = (
        total["sig_full_proven"] + total["sig_full_inferred"])
    total["sig_functions"] = sum(1 for s in _sigs"""
assert old3 in s
s = s.replace(old3, new3, 1)
open(p, 'w', encoding='utf-8').write(s)
print('patched copy ok')
