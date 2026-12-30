#!/usr/bin/env python3
import os
D=os.path.dirname(__file__); path=os.path.join(D,'vb1_decoder.py')
src=open(path,encoding='utf-8').read()

# 1) caller marker helper after _vb28_param_tile (anchor signature_text)
helper = '''
# --- 第二十九輪 B：呼叫端引數框標記推定層（與證實分開計）---
# 證據：使用者程序呼叫前引數框建構標記 mnemonic 依宣告型別
# 由編譯器產生。主31+盲21 ground truth（完整簽名程序呼叫
# 點，標記數=nargs 可分段者 1,386 處）：String 標記
# LOAD_LOCAL_VARIANT_ADDR 346/346 String ByVal、Object
# 標記 DIM_LOCAL(_C) 343/343 Object、SINGLE_ARG_FRAME
# 44/44 Single ByVal、Variant 標記（ARG_FRAME_STORE_C/
# LOAD_DESC_INIT/ARG_FRAME_CALL_B）67/67 Variant ByRef、
# VARIANT_DISPATCH 30/30 Integer ByVal、Integer ByRef
# 標記（STORE_LOCAL_ADDR/ARG_FRAME_STORE/LOAD_DESC_
# FARREF）625/636 Integer ByRef（9 Integer ByVal、2
# Variant ByRef）。ByRef 位址標記（PUSH_LOCAL_ADDR/
# LOAD_LOCAL_ADDR*）與 LOAD_GLOBAL_ADDR 型別歧義不分類。
# 本層僅計 types_caller_inferred/complete_caller_
# inferred，不升級 types_proven/完整證實。
_VB29_CALLER_MARKERS = {
    "LOAD_LOCAL_VARIANT_ADDR": ("String", False),
    "DIM_LOCAL": ("Object", None),
    "DIM_LOCAL_C": ("Object", None),
    "SINGLE_ARG_FRAME": ("Single", False),
    "SINGLE_ARG_FRAME_B": ("Single", False),
    "DOUBLE_ARG_FRAME": ("Double", False),
    "STORE_LOCAL_ADDR": ("Integer", True),
    "ARG_FRAME_STORE": ("Integer", True),
    "LOAD_DESC_FARREF": ("Integer", True),
    "ARG_FRAME_STORE_C": ("Variant", True),
    "LOAD_DESC_INIT": ("Variant", True),
    "ARG_FRAME_CALL_B": ("Variant", True),
    "VARIANT_DISPATCH": ("Integer", False),
}


def _vb29_caller_markers(insns, idx):
    """呼叫指令 idx 前（同敘述 BOS 後）引數框標記序列；
    歧義標記以 (None, None) 佔位。"""
    out = []
    for j in range(idx - 1, max(-1, idx - 80), -1):
        m = insns[j].get("mnemonic") or ""
        if m.startswith("BOS"):
            break
        if m in _VB29_CALLER_MARKERS:
            out.append(_VB29_CALLER_MARKERS[m])
        elif m == "PUSH_LOCAL_ADDR" or \\
                m.startswith("LOAD_LOCAL_ADDR") or \\
                m.startswith("LOAD_GLOBAL_ADDR"):
            out.append((None, None))
    out.reverse()
    return out


'''
anchor='def _vb23_signature_text(name, sig):'
assert anchor in src and '_vb29_caller_markers' not in src
src=src.replace(anchor,helper.lstrip('\n')+anchor,1)

# 2) collect caller markers by desc
old='''    proc_label, proc_name_source, call_names = {}, {}, {}
    proc_signature = {}'''
new='''    # 第二十九輪 B：呼叫端標記序列（desc -> [標記 tuple]）
    caller_markers_by_desc = {}
    for d in seg_data:
        _ins = d["insns"]
        for _i, _insn in enumerate(_ins):
            if _insn["token"] in VB23_DIRECT_CALL_TOKENS[version] \\
                    and len(_insn["operands"]) >= 2 \\
                    and _insn["operands"][0] > 0:
                _mk = _vb29_caller_markers(_ins, _i)
                if len(_mk) == _insn["operands"][0]:
                    caller_markers_by_desc.setdefault(
                        _insn["operands"][1], []).append(tuple(_mk))
    proc_label, proc_name_source, call_names = {}, {}, {}
    proc_signature = {}'''
assert old in src; src=src.replace(old,new,1)

# 3) apply caller inferred in proc loop before text
old='''            _sig["text"] = _vb23_signature_text(label, _sig)'''
new='''            # 第二十九輪 B：呼叫端標記推定（推定分開計；
            # 全位置標記唯一、非歧義、與 tile 證實參數
            # 不衝突才採；nparam 須與呼叫 nargs 相符）
            _sig["types_caller_inferred"] = None
            _sig["complete_caller_inferred"] = False
            if (ev is None and desc and _sig.get("kind_proven")
                    and not _sig.get("types_proven")
                    and _sig.get("nparam")
                    and _call_nargs == _sig.get("nparam")):
                _mks = caller_markers_by_desc.get(
                    desc["desc_off"], [])
                _labs = []
                for _pos in range(_sig["nparam"]):
                    _vals = {_m[_pos] for _m in _mks
                             if len(_m) == _sig["nparam"]}
                    _labs.append(next(iter(_vals))
                                 if len(_vals) == 1 else None)
                if _mks and all(_labs) and all(
                        _t for _t, _b in _labs):
                    _ok = True
                    for _prm, (_t, _b) in zip(
                            _sig["params"], _labs):
                        if _prm.get("proven") and \\
                                _prm.get("type") != _t:
                            _ok = False
                    if _ok:
                        _sig["types_caller_inferred"] = [
                            _t for _t, _b in _labs]
                        _sig["complete_caller_inferred"] = bool(
                            _sig.get("kind") == "Sub"
                            or _sig.get("return_type"))
                        for _prm, (_t, _b) in zip(
                                _sig["params"], _labs):
                            _prm["type_caller_inferred"] = _t
                            _prm["byref_caller_inferred"] = _b
                        _sig["source"] += (
                            "；呼叫端引數框標記型別推定"
                            f"（{len(_mks)} 處可分段呼叫點，"
                            "推定明標，不計證實）")
            _sig["text"] = _vb23_signature_text(label, _sig)'''
assert old in src; src=src.replace(old,new,1)

# 4) totals caller inferred
old='''    total["sig_full_with_inferred"] = (
        total["sig_full_proven"] + total["sig_full_inferred"])'''
new='''    total["sig_full_with_inferred"] = (
        total["sig_full_proven"] + total["sig_full_inferred"])
    # 第二十九輪 B：呼叫端標記推定完整（分開計）
    total["sig_full_caller_inferred"] = sum(
        1 for s in _sigs if s.get("complete_caller_inferred"))
    total["sig_full_with_caller_inferred"] = (
        total["sig_full_proven"]
        + total["sig_full_caller_inferred"])'''
assert old in src; src=src.replace(old,new,1)

# 5) Cloner variant typed-complete
old='''            if nargs is not None and _solved_calls:
                arg_types, arg_stats = _vb23_declare_classify_args(
                    nargs, _solved_calls)'''
new='''            if nargs is not None and _solved_calls:
                arg_types, arg_stats = _vb23_declare_classify_args(
                    nargs, _solved_calls)
            # 第二十九輪 B：同符號多描述子 nargs 變體（不同
            # 模組宣告引數數不同，如 Cloner Tile/Cascade
            # ChildWindows 1/2 引數兩形）；各變體呼叫點證據
            # 皆 typed-complete 時計 typed-complete 並明標
            # 變體，nargs 本欄不捏造單一值。
            _nargs_variants = None
            if nargs is None and _solved_calls:
                _by_n = {}
                for _c in _solved_calls:
                    _by_n.setdefault(len(_c["widths"]),
                                     []).append(_c)
                if len(_by_n) > 1:
                    _var = {}
                    for _n, _cs in sorted(_by_n.items()):
                        _at, _as = _vb23_declare_classify_args(
                            _n, _cs)
                        _var[_n] = (_at, _as)
                    if all(_as["typed_complete"]
                           for _at, _as in _var.values()):
                        _nargs_variants = sorted(_var)
                        _max_n = max(_var)
                        arg_types, arg_stats = _var[_max_n]'''
assert old in src; src=src.replace(old,new,1)

# signature_typed_complete for variant: complete is False when nargs None.
# Adjust declare record fields via post-processing anchor.
old='''                "signature_typed_complete":
                    bool(complete and (arg_stats["typed_complete"]
                                       or nargs == 0)),
                "signature_typed_complete_strict":
                    bool(complete
                         and (arg_stats["typed_complete_strict"]
                              or nargs == 0)),'''
new='''                "signature_typed_complete":
                    bool((complete or _nargs_variants)
                         and (arg_stats["typed_complete"]
                              or nargs == 0)),
                "signature_typed_complete_strict":
                    bool((complete or _nargs_variants)
                         and (arg_stats["typed_complete_strict"]
                              or nargs == 0)),
                "nargs_variants": _nargs_variants,'''
assert old in src; src=src.replace(old,new,1)

open(path,'w',encoding='utf-8').write(src)
print('ok')
