import pathlib, re
p=pathlib.Path("work_v35/b_sig/vb1_decoder.py"); s=p.read_text(encoding="utf-8")
start=s.index('            # 第三十四輪 B：描述子掃描（tile 失敗時')
end=s.index('            _sig["nargs_consistent"]',start)
new='''            # 第三十四/三十五輪 B：描述子掃描（tile 失敗時；
            # v2 tag/placeholder/槽16 唯一 seq，v1 為 fallback；
            # 呼叫 nargs 不矛盾、既有 nparam 證實不衝突才採；
            # nparam/順序/槽寬證實，型別依 tag/陣列元素存取/
            # 存取形分類，未分類不猜）
            _sig["param_desc_scan"] = False
            _scan35 = _vb35_scan.get((seg_idx, i)) \\
                if ev is None and desc else None
            if ev is None and desc and not _sig["param_desc_tile"]:
                _scan = None
                if _scan35 and (_call_nargs is None
                                or _call_nargs == len(_scan35[0])) \\
                        and not (_sig.get("nparam_proven")
                                 and _sig.get("nparam")
                                 != len(_scan35[0])):
                    _scan = _scan35
                elif _vb34_scan.get((seg_idx, i)):
                    _s34 = _vb34_scan[(seg_idx, i)]
                    if (_call_nargs is None
                            or _call_nargs == len(_s34[0])) and not (
                            _sig.get("nparam_proven")
                            and _sig.get("nparam") != len(_s34[0])):
                        _scan = (_s34[0], _s34[1],
                                 tuple([None] * len(_s34[0])),
                                 tuple([None] * len(_s34[0])))
                if _scan:
                    _seq, _slots, _tags, _pos35 = _scan
                    _by_frame = _vb28_param_access(
                        proc["insns"],
                        _vb28_tpls.get(desc["words"][10], [])
                        if len(desc["words"]) > 10 else [],
                        _shared_all)
                    _arr_by_pos = {}
                    for _ins35 in proc["insns"]:
                        _m35 = _ins35.get("mnemonic") or ""
                        _o35 = _ins35.get("operands") or []
                        if "ARRAY" in _m35 and len(_o35) >= 2 \\
                                and _o35[1] >= 4:
                            _arr_by_pos.setdefault(
                                (_o35[1] - 4) // 2, set()).add(_m35)
                    _params = []
                    for _j, (_fr, _slot, _tag) in enumerate(
                            zip(_seq, _slots, _tags)):
                        _ent = _by_frame.get(_fr)
                        _cls = None
                        _arr_dims = None
                        if _tag in ("variant",
                                    "variant_placeholder"):
                            _cls = ("Variant", _slot == 4)
                        elif _tag and _tag.startswith("array"):
                            _arr_dims = int(_tag.split(":")[1])
                            _ets = {_VB35_ARRAY_ELEM[_m]
                                    for _m in _arr_by_pos.get(
                                        _pos35[_j], [])
                                    if _m in _VB35_ARRAY_ELEM}
                            if len(_ets) == 1:
                                _cls = (next(iter(_ets)), True)
                        if _cls is None and _ent:
                            _cls = _vb28_classify_param(
                                _ent["mn"], _slot, _ent["nexts"],
                                _ent.get("nexts4"))
                        _prm = {
                            "name": f"arg{_j + 1}",
                            "type": _cls[0] if _cls else "Variant",
                            "byref": _cls[1] if _cls else None,
                            "proven": bool(_cls),
                            "frame_offset": _fr,
                            "desc_tag": _tag, "slot": _slot}
                        if _arr_dims is not None:
                            _prm["array_dims"] = _arr_dims
                        _params.append(_prm)
                    _sig["nparam"] = len(_seq)
                    _sig["nparam_proven"] = True
                    _sig["params"] = _params
                    _sig["types_proven"] = all(
                        _p["proven"] for _p in _params)
                    _sig["param_desc_tile"] = True
                    _sig["param_desc_scan"] = True
                    _sig["source"] = (
                        "程序描述子 w6/w7+heap 模板參數描述子掃描"
                        "v2（唯一 seq，參數數/順序/槽寬證實"
                        + ("；型別 tag/存取形分類證實）"
                           if _sig["types_proven"] else
                           "；部分型別未分類，Variant 推定明標）"))
            # 第三十五輪 B：呼叫端標記嚴格升級（證實層）。
            # 條件：描述子 seq 已證實（tile/scan）且該槽 tag
            # 為 plain（非 Variant/陣列/placeholder 描述子）、
            # 槽寬與標記型別相符、存取形一致或未存取、全部
            # 可分段呼叫點標記型別唯一。GT（sig34 full 程序
            # 逐呼叫點，嚴格條件下）：Integer ByRef 681/681、
            # String 495/495、Object 202/202、Single 42/42，
            # 0 例外（v29 Integer 標記例外為 Integer ByVal
            # 槽2/Variant ByRef 描述子，皆被嚴格條件排除）。
            # 不符嚴格條件者維持既有推定層，分開計。
            if (ev is None and desc and _sig.get("param_desc_tile")
                    and not _sig.get("types_proven")
                    and _sig.get("nparam")):
                _mks35 = caller_markers32_by_desc.get(
                    desc["desc_off"], [])
                _tags35 = None
                _slots35 = None
                if _scan35 and len(_scan35[0]) == _sig["nparam"] \\
                        and list(_scan35[0]) == [
                            _p.get("frame_offset")
                            for _p in _sig["params"]]:
                    _tags35, _slots35 = _scan35[2], _scan35[1]
                if _mks35 and _tags35 is not None:
                    _by_frame35 = _vb28_param_access(
                        proc["insns"],
                        _vb28_tpls.get(desc["words"][10], [])
                        if len(desc["words"]) > 10 else [],
                        _shared_all)
                    _slot_ok35 = {("Integer", True): 4,
                                  ("String", False): 4,
                                  ("Single", False): 4,
                                  ("Object", None): 4,
                                  ("Long", False): 4,
                                  ("Integer", False): 2}
                    _acc_ok35 = {
                        "Integer": {"LOAD_LOCAL_LONG",
                                    "LOAD_LOCAL_FAR_DWORD"},
                        "String": {"LOAD_LOCAL_LONG"},
                        "Long": {"LOAD_LOCAL_LONG",
                                 "LOAD_LOCAL_FAR_DWORD"},
                        "Object": {"LOAD_LOCAL_LONG"},
                        "Single": {"LOAD_LOCAL_SINGLE_B",
                                   "STORE_LOCAL_SINGLE_C"}}
                    _up35 = 0
                    for _j, _prm in enumerate(_sig["params"]):
                        if _prm.get("proven"):
                            continue
                        if _tags35[_j] is not None:
                            continue
                        _vals = {_m[_j] for _m in _mks35
                                 if len(_m) == _sig["nparam"]}
                        if len(_vals) != 1:
                            continue
                        _t35, _b35 = next(iter(_vals))
                        if not _t35 or _slot_ok35.get(
                                (_t35, _b35)) != _slots35[_j]:
                            continue
                        _ent35 = _by_frame35.get(
                            _prm.get("frame_offset"))
                        if _ent35 and not _ent35["mn"] <= \\
                                _acc_ok35.get(_t35, set()):
                            continue
                        _prm["type"] = _t35
                        _prm["byref"] = _b35
                        _prm["proven"] = True
                        _prm["caller_strict_proven"] = True
                        _up35 += 1
                    if _up35:
                        _sig["types_proven"] = all(
                            _p["proven"] for _p in _sig["params"])
                        _sig["source"] += (
                            f"；呼叫端標記嚴格升級 {_up35} 槽"
                            f"（{len(_mks35)} 處可分段呼叫點標記"
                            "唯一+plain 描述子+槽寬/存取一致，"
                            "證實）")
'''
s=s[:start]+new+s[end:]
p.write_text(s,encoding="utf-8"); print("part3 ok")
