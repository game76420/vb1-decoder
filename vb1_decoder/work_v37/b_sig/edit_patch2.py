#!/usr/bin/env python3
"""v37 B 路 patch2: 陣列描述子後處理/無 tile 標記/轉傳證實。"""
import os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "vb1_decoder.py")
s = open(P, encoding="utf-8").read()
orig = s

def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (s.count(old), old[:80])
    s = s.replace(old, new)

# --- 陣列描述子 + 無 tile 標記 (推定層之前) ---
anchor = '''            _sig["nargs_consistent"] = bool('''
block = '''            # 第三十七輪 B: 陣列參數描述子 tag 後處理
            # (tile-only/掃描未分類/無 tile 全陣列參數)。
            # 描述子 operand 以模板 [frame,dims,0xC5xx]
            # 唯一對應參數 frame, tag 低 byte 型別碼
            # (證據見 _VB37_ARRAY_ELEM_TAG), typed 陣列
            # 存取型別須一致。無 tile 者須 nparam 證實+
            # 引數框 4*nparam 且全槽皆陣列分類才建 tile。
            if (ev is None and desc and _sig.get("nparam")
                    and not _sig.get("types_proven")):
                _imgs37 = (_vb28_tpls.get(desc["words"][10], [])
                           if len(desc["words"]) > 10 else [])
                if _imgs37:
                    _img37 = _imgs37[0]
                    _w37 = [struct.unpack_from("<h", _img37, _o)[0]
                            for _o in range(0, len(_img37) - 1, 2)]
                    _arr37 = {}
                    for _ins37 in proc["insns"]:
                        _m37 = _ins37.get("mnemonic") or ""
                        _o37 = _ins37.get("operands") or []
                        if "ARRAY" not in _m37 or len(_o37) < 2 \\
                                or _o37[1] < 4 or _o37[1] >= 0x8000:
                            continue
                        _wi37 = (_o37[1] - 4) // 2
                        if _wi37 + 2 >= len(_w37):
                            continue
                        _fr37, _dims37, _tag37 = (
                            _w37[_wi37], _w37[_wi37 + 1],
                            _w37[_wi37 + 2] & 0xFFFF)
                        if not (6 <= _fr37 <= 400
                                and _fr37 % 2 == 0
                                and 1 <= _dims37 <= 8
                                and (_tag37 & 0xFF00) == 0xC500):
                            continue
                        _ent37 = _arr37.setdefault(
                            _fr37, {"ops": set(), "vals": set(),
                                    "typed": set()})
                        _ent37["ops"].add(_o37[1])
                        _ent37["vals"].add((_dims37, _tag37 & 0xFF))
                        if _m37 in _VB35_ARRAY_ELEM:
                            _ent37["typed"].add(
                                _VB35_ARRAY_ELEM[_m37])
                    _n37 = _sig["nparam"]
                    _fb37 = (desc["words"][7] >> 8) * 2
                    _exp37 = [6 + 4 * (_n37 - 1 - _j)
                              for _j in range(_n37)]
                    _cls37 = {}
                    for _j, _prm in enumerate(_sig["params"]):
                        if _prm.get("proven"):
                            continue
                        _fr37 = _prm.get("frame_offset")
                        if _fr37 is None and _fb37 == 4 * _n37:
                            _fr37 = _exp37[_j]
                        _ent37 = _arr37.get(_fr37)
                        if not _ent37 or len(_ent37["ops"]) != 1 \\
                                or len(_ent37["vals"]) != 1:
                            continue
                        _dims37, _low37 = next(
                            iter(_ent37["vals"]))
                        _t37 = _VB37_ARRAY_ELEM_TAG.get(_low37)
                        if not _t37 or (_ent37["typed"]
                                        and _ent37["typed"]
                                        != {_t37}):
                            continue
                        _cls37[_j] = (_t37, _dims37, _fr37)
                    _tile37 = bool(_sig.get("param_desc_tile"))
                    if _cls37 and (_tile37 or (
                            _sig.get("nparam_proven")
                            and _fb37 == 4 * _n37
                            and len(_cls37) + sum(
                                1 for _p in _sig["params"]
                                if _p.get("proven")) == _n37)):
                        for _j, (_t37, _dims37, _fr37) in \\
                                _cls37.items():
                            _prm = _sig["params"][_j]
                            _prm["type"] = _t37
                            _prm["byref"] = True
                            _prm["proven"] = True
                            _prm["frame_offset"] = _fr37
                            _prm["array_dims"] = _dims37
                            _prm["array_tag_proven"] = True
                        if not _tile37:
                            for _j, _prm in enumerate(
                                    _sig["params"]):
                                _prm.setdefault("frame_offset",
                                                _exp37[_j])
                                _prm.setdefault("slot", 4)
                            _sig["param_desc_tile"] = True
                        _sig["types_proven"] = all(
                            _p["proven"] for _p in _sig["params"])
                        _sig["source"] += (
                            f"；陣列參數描述子 tag 型別碼分類 "
                            f"{len(_cls37)} 槽（證實）")
            # 第三十七輪 B: 無 tile 呼叫端標記嚴格升級。
            # nparam 證實+呼叫 nargs 相符+引數框 4*nparam
            # (槽寬 4)+標記型別唯一+參數存取形一致
            # (預期 frame 存取; 無存取不否決)。標記由
            # 編譯器依宣告型別產生, GT 同 v35 嚴格條件
            # (681/681 等); 無 tile 全程序 GT 0 支可驗,
            # 條件不放寬槽寬/存取。
            if (ev is None and desc
                    and not _sig.get("param_desc_tile")
                    and _sig.get("nparam_proven")
                    and not _sig.get("types_proven")
                    and _sig.get("nparam")
                    and _call_nargs == _sig["nparam"]
                    and (desc["words"][7] >> 8) * 2
                    == 4 * _sig["nparam"]):
                _mks37 = caller_markers32_by_desc.get(
                    desc["desc_off"], [])
                _by37 = _vb28_param_access(
                    proc["insns"],
                    _vb28_tpls.get(desc["words"][10], [])
                    if len(desc["words"]) > 10 else [],
                    _shared_all)
                _acc37 = {
                    "Integer": {"LOAD_LOCAL_LONG",
                                "LOAD_LOCAL_FAR_DWORD"},
                    "String": {"LOAD_LOCAL_LONG"},
                    "Long": {"LOAD_LOCAL_LONG",
                             "LOAD_LOCAL_FAR_DWORD"},
                    "Object": {"LOAD_LOCAL_LONG"},
                    "Single": {"LOAD_LOCAL_SINGLE_B",
                               "STORE_LOCAL_SINGLE_C"},
                    "Variant": {"LOAD_LOCAL_LONG",
                                "LOAD_LOCAL_VARIANT_C"}}
                _up37 = 0
                for _j, _prm in enumerate(_sig["params"]):
                    if _prm.get("proven"):
                        continue
                    _vals37 = {_m[_j] for _m in _mks37
                               if len(_m) == _sig["nparam"]
                               and _m[_j][0]}
                    if len(_vals37) != 1:
                        continue
                    _t37, _b37 = next(iter(_vals37))
                    if (_t37, _b37) not in (
                            ("Integer", True), ("String", False),
                            ("Single", False), ("Object", None),
                            ("Long", False), ("Variant", True)):
                        continue
                    _fr37 = 6 + 4 * (_sig["nparam"] - 1 - _j)
                    _ent37 = _by37.get(_fr37)
                    if _ent37 and not _ent37["mn"] <= \\
                            _acc37.get(_t37, set()):
                        continue
                    _prm["type"] = _t37
                    _prm["byref"] = _b37
                    _prm["proven"] = True
                    _prm["frame_offset"] = _fr37
                    _prm["slot"] = 4
                    _prm["caller_strict_proven"] = True
                    _up37 += 1
                if _up37:
                    _sig["types_proven"] = all(
                        _p["proven"] for _p in _sig["params"])
                    _sig["source"] += (
                        f"；無 tile 呼叫端標記嚴格升級 "
                        f"{_up37} 槽（證實）")
'''
rep(anchor, block + anchor)

# --- 轉傳證實 (v34 推定區塊之後) ---
anchor2 = '''    # 外部描述子呼叫目標名（link 對應者用函式名，其餘身分名）'''
fwd = '''    # 第三十七輪 B: 參數轉傳證實升級 (雙向)。
    # 呼叫敘述引數分段 (標記+LOAD_LOCAL_LONG 轉傳
    # 呼叫端參數描述子) 總數=nargs=被呼叫端 nparam
    # 證實時, 轉傳位置型別/ByRef 兩端相等 (編譯器
    # 型別不符會插轉換/temp, 無轉換直傳為證據)。
    # GT (sig34 直呼叫分段, analyze_gt.log): 呼叫端
    # 證實型別=被呼叫端證實型別 36/36 處 (Integer
    # ByRef 31/String 5), 事件參數轉傳 24 處型別
    # 一致。守衛: 槽寬 4、tag plain/placeholder、
    # 存取形一致、全部轉傳站候選唯一、標記證據
    # 不衝突; 迭代至不變 (鏈式轉傳)。
    def _fwd_frames37(_sig37, _desc37):
        _n37 = _sig37.get("nparam") or 0
        _fb37 = ((_desc37["words"][7] >> 8) * 2
                 if _desc37 and len(_desc37["words"]) > 7
                 else None)
        _out37 = []
        for _j, _prm in enumerate(_sig37.get("params", [])):
            _fr37 = _prm.get("frame_offset")
            if _fr37 is None and _fb37 == 4 * _n37 and _n37:
                _fr37 = 6 + 4 * (_n37 - 1 - _j)
            _out37.append(_fr37)
        return _out37

    def _fwd_slot_ok37(_sig37, _desc37, _j, _t37, _proc37,
                       _shared37):
        _prm = _sig37["params"][_j]
        if _prm.get("desc_tag") not in (None, "placeholder"):
            return False
        if _prm.get("array_dims"):
            return False
        _n37 = _sig37.get("nparam") or 0
        _fb37 = ((_desc37["words"][7] >> 8) * 2
                 if _desc37 and len(_desc37["words"]) > 7
                 else None)
        _fos37 = _fwd_frames37(_sig37, _desc37)
        if _fos37[_j] is None:
            return False
        if _prm.get("slot") not in (None, 4):
            return False
        if _fb37 is not None and _n37 and _fb37 != 4 * _n37 \\
                and _prm.get("slot") != 4:
            # 槽寬由 frame offset 差定
            _slot37 = ((_fb37 - (_fos37[0] - 6)) if _j == 0
                       else _fos37[_j - 1] - _fos37[_j])
            if _slot37 != 4:
                return False
        _acc37 = {
            "Integer": {"LOAD_LOCAL_LONG",
                        "LOAD_LOCAL_FAR_DWORD"},
            "String": {"LOAD_LOCAL_LONG"},
            "Long": {"LOAD_LOCAL_LONG",
                     "LOAD_LOCAL_FAR_DWORD"},
            "Object": {"LOAD_LOCAL_LONG"},
            "Single": {"LOAD_LOCAL_SINGLE_B",
                       "STORE_LOCAL_SINGLE_C"},
            "Variant": {"LOAD_LOCAL_LONG",
                        "LOAD_LOCAL_VARIANT_C"}}
        _imgs37 = (_vb28_tpls.get(_desc37["words"][10], [])
                   if _desc37 and len(_desc37["words"]) > 10
                   else [])
        _by37 = _vb28_param_access(_proc37["insns"], _imgs37,
                                   _shared37)
        _ent37 = _by37.get(_fos37[_j])
        return not _ent37 or _ent37["mn"] <= _acc37.get(
            _t37, set())

    _shared_cache37 = {}
    for _iter37 in range(6):
        _cand37 = {}
        _conf37 = set()
        for _d in seg_data:
            _seg = _d["seg"]["index"]
            _descs = (seg3info["modules"].get(_seg)
                      or {}).get("procs") or []
            _dmap = {x["code_off"]: x for x in _descs}
            _shared37 = collections.Counter()
            for _pr in _d["procs"]:
                _shared37.update({
                    _ins["operands"][0]
                    for _ins in _pr["insns"]
                    if _ins.get("mnemonic")
                    and "LOCAL" in _ins["mnemonic"]
                    and _ins.get("operands")
                    and _ins["operands"][0] < 0x8000})
            for _i, _proc in enumerate(_d["procs"]):
                _csig = proc_signature.get((_seg, _i))
                _cdesc = _dmap.get(_proc["start"])
                if not _csig or not _cdesc:
                    continue
                _cframes = _fwd_frames37(_csig, _cdesc)
                _cimgs = (_vb28_tpls.get(_cdesc["words"][10], [])
                          if len(_cdesc["words"]) > 10 else [])
                if not _cimgs:
                    continue
                _cimg = _cimgs[0]
                _ins = _proc["insns"]
                for _k, _insn in enumerate(_ins):
                    _tgt = _call_target36(_seg, _insn)
                    if _tgt is None or not _insn["operands"]:
                        continue
                    _nargs = _insn["operands"][0]
                    _owner = _desc_owner.get(_tgt)
                    if not _owner or not _nargs:
                        continue
                    _tsig = proc_signature.get(_owner)
                    if not _tsig or not _tsig.get(
                            "nparam_proven") \\
                            or _tsig.get("nparam") != _nargs:
                        continue
                    _tdesc = None
                    _tproc = None
                    _tshared = None
                    for _d2 in seg_data:
                        if _d2["seg"]["index"] != _owner[0]:
                            continue
                        _tdescs = (seg3info["modules"].get(
                            _owner[0]) or {}).get("procs") or []
                        _tdmap = {x["code_off"]: x
                                  for x in _tdescs}
                        _tproc = _d2["procs"][_owner[1]]
                        _tdesc = _tdmap.get(_tproc["start"])
                        if _owner[0] not in _shared_cache37:
                            _tc37 = collections.Counter()
                            for _pr in _d2["procs"]:
                                _tc37.update({
                                    _x["operands"][0]
                                    for _x in _pr["insns"]
                                    if _x.get("mnemonic")
                                    and "LOCAL" in _x["mnemonic"]
                                    and _x.get("operands")
                                    and _x["operands"][0] < 0x8000})
                            _shared_cache37[_owner[0]] = _tc37
                        _tshared = _shared_cache37[_owner[0]]
                        break
                    if not _tdesc:
                        continue
                    # 分段: BOS 後標記 + 轉傳 load
                    _seq37 = []
                    for _j in range(_k - 1,
                                    max(-1, _k - 80), -1):
                        _m37 = _ins[_j].get("mnemonic") or ""
                        if _m37.startswith("BOS"):
                            break
                        _seq37.append(_ins[_j])
                    _seq37.reverse()
                    _args37 = []
                    _ok37 = True
                    for _x in _seq37:
                        _m37 = _x.get("mnemonic") or ""
                        _o37 = _x.get("operands") or []
                        if _m37 == "LOAD_LOCAL_LONG" and _o37 \\
                                and 4 <= _o37[0] < 0x8000 \\
                                and _o37[0] - 4 + 2 <= len(_cimg):
                            _fr37 = struct.unpack_from(
                                "<h", _cimg, _o37[0] - 4)[0]
                            if _fr37 in _cframes:
                                _args37.append(
                                    ("fwd",
                                     _cframes.index(_fr37)))
                                continue
                        if _m37 == "ARG_FRAME_STORE_B":
                            _args37.append(("mk", (None, None)))
                        elif _m37 in _VB32_CALLER_MARKERS:
                            _args37.append(
                                ("mk",
                                 _VB32_CALLER_MARKERS[_m37]))
                        elif _m37.startswith(
                                ("LOAD_LOCAL_ADDR",
                                 "LOAD_GLOBAL_ADDR")) or \\
                                _m37 == "LOAD_ARRAY_ELEM_ADDR_B":
                            _args37.append(("mk", (None, None)))
                    if len(_args37) != _nargs or not any(
                            a[0] == "fwd" for a in _args37):
                        continue
                    # 標記與被呼叫端證實型別衝突: 分段不可靠
                    for _pos, _a in enumerate(_args37):
                        if _a[0] == "mk" and _a[1][0]:
                            _tp = _tsig["params"][_pos]
                            if _tp.get("proven") and \\
                                    _tp.get("type") != _a[1][0]:
                                _ok37 = False
                    if not _ok37:
                        continue
                    for _pos, _a in enumerate(_args37):
                        if _a[0] != "fwd":
                            continue
                        _cpos = _a[1]
                        _cprm = _csig["params"][_cpos]
                        _tprm = _tsig["params"][_pos]
                        # 標記證據衝突檢查 (被呼叫端槽)
                        _mkvals = {
                            _m[_pos] for _m in
                            caller_markers32_by_desc.get(
                                _tgt, [])
                            if len(_m) == _nargs
                            and _m[_pos][0]}
                        for _src, _dst, _dpos, _ddesc, _dproc, \\
                                _dshared, _dkey in (
                                (_cprm, _tprm, _pos, _tdesc,
                                 _tproc, _tshared,
                                 (_owner, _pos)),
                                (_tprm, _cprm, _cpos, _cdesc,
                                 _proc, _shared37,
                                 ((_seg, _i), _cpos))):
                            if _dst.get("proven") or \\
                                    not _src.get("proven") or \\
                                    not _src.get("type"):
                                continue
                            _val = (_src["type"],
                                    _src.get("byref"))
                            if _dkey[0] == _owner and _mkvals \\
                                    and _val not in _mkvals:
                                _conf37.add(_dkey)
                                continue
                            _dsig = (_tsig if _dkey[0] == _owner
                                     else _csig)
                            if not _fwd_slot_ok37(
                                    _dsig, _ddesc, _dpos,
                                    _val[0], _dproc, _dshared):
                                continue
                            if _dkey in _cand37 and \\
                                    _cand37[_dkey] != _val:
                                _conf37.add(_dkey)
                            else:
                                _cand37[_dkey] = _val
        _up37 = 0
        for (_owner37, _pos37), _val37 in _cand37.items():
            if (_owner37, _pos37) in _conf37:
                continue
            _sig37 = proc_signature.get(_owner37)
            if not _sig37:
                continue
            _prm = _sig37["params"][_pos37]
            if _prm.get("proven"):
                continue
            _prm["type"], _prm["byref"] = _val37
            _prm["proven"] = True
            _prm["forwarding_proven"] = True
            _up37 += 1
            if all(_p["proven"] for _p in _sig37["params"]):
                _sig37["types_proven"] = True
                _sig37["complete_inferred"] = False
                _sig37["complete_caller_inferred"] = False
                _sig37["complete_event_shape_inferred"] = False
                _sig37["complete_combined_inferred"] = False
            _sig37["source"] += (
                "；參數轉傳型別證實（分段=nargs、無轉換"
                "直傳兩端型別相等）")
        if not _up37:
            break
'''
rep(anchor2, fwd + anchor2)
assert s != orig
open(P, "w", encoding="utf-8").write(s)
print("patched2", len(orig), "->", len(s))
