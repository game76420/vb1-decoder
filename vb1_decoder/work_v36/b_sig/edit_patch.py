#!/usr/bin/env python3
import pathlib
p=pathlib.Path('work_v36/b_sig/vb1_decoder.py'); s=p.read_text(encoding='utf-8')
def rep(old,new,n=1):
    global s
    assert s.count(old)==n,(s.count(old),old[:80])
    s=s.replace(old,new)

# 1. LONG+STORE_WORD_C classify
rep('''    if mn <= {"LOAD_LOCAL_FAR", "STORE_LOCAL_WORD_C"}:
        return ("Integer", True)''',
'''    if mn <= {"LOAD_LOCAL_FAR", "STORE_LOCAL_WORD_C"}:
        return ("Integer", True)
    # 第三十六輪 B: LOAD_LOCAL_LONG+STORE_LOCAL_WORD_C
    # (far 指標載入+word 解參照存入, 與 FAR+STORE 同形;
    #  sig34 GT 同形 STORE 類全 Integer ByRef, 見 report)
    if mn <= {"LOAD_LOCAL_LONG", "STORE_LOCAL_WORD_C"} \\
            and "STORE_LOCAL_WORD_C" in mn:
        return ("Integer", True)''')

# 2. DESC context classify helper after _vb28_classify_param (insert before _vb28_param_access)
rep('''def _vb28_param_access(insns, imgs, shared_ops):''',
'''# --- 第三十六輪 B: 參數描述子 DESC 存取上下文分類 ---
# 參數描述子 operand (掃描 pos*2+4) 亦以 DESC mnemonic 存取
# (LOAD_DESC_C 等, 非 LOCAL 形, v35 以前未納入)。sig34 GT
# (full 程序逐槽, work_v36/b_sig/analyze_desc_ctx.py):
# LOAD_DESC_C 後繼 LEN/LTRIM/PUSH_TYPE_8008 全 String、
# 後繼 CALL_PROC(_C)/LOAD_LOCAL_FAR/PUSH_IMM16/
# LOAD_LOCAL_ADDR_C 全 Integer ByRef; STORE_DESC_STRING
# 全 String。STORE_DESC_STRING_C 為字串描述子 store
# dispatch (handler 證據同 STORE_DESC_STRING 類)。
_VB36_DESC_STRING_NEXT = {"LEN_FN", "LTRIM_FN", "UCASE_FN",
                          "LCASE_FN", "RTRIM_FN", "STR_CONCAT",
                          "STR_EQ", "STR_NE", "TEXT_WIDTH_FN",
                          "TEXT_HEIGHT_FN", "VAL_FN", "ASC_FN",
                          "PRINT_ITEM_STRING_SEMI",
                          "PUSH_TYPE_8008", "INSTR_FN",
                          "DIR_FN", "SHELL_FN"}
_VB36_DESC_INT_NEXT = {"CALL_PROC", "CALL_PROC_C", "CALL_DESC",
                       "LOAD_LOCAL_FAR", "PUSH_IMM16",
                       "LOAD_LOCAL_ADDR_C", "PUSH_LOCAL_ADDR"}


def _vb36_desc_classify(desc_mn_nexts):
    """{(mn,next)} -> (type,byref) 或 None (證實分類)。"""
    types = set()
    for mn, nxt in desc_mn_nexts:
        if mn in ("STORE_DESC_STRING", "STORE_DESC_STRING_C",
                  "STORE_DESC_STRING_B"):
            types.add(("String", False))
        elif mn == "LOAD_DESC_C" and nxt in _VB36_DESC_STRING_NEXT:
            types.add(("String", False))
        elif mn == "LOAD_DESC_C" and nxt in _VB36_DESC_INT_NEXT:
            types.add(("Integer", True))
        elif mn == "LOAD_DESC_SINGLE":
            types.add(("Single", False))
        elif mn == "STORE_VARIANT_DESC":
            types.add(("Variant", True))
    return next(iter(types)) if len(types) == 1 else None


def _vb28_param_access(insns, imgs, shared_ops):''')

# 3. indirect calls + addr markers collection
rep('''    # 呼叫點 nargs（operand0）供簽名參數數交叉驗證
    call_nargs_by_desc = {}
    for d in seg_data:
        for insn in d["insns"]:
            if insn["token"] in VB23_DIRECT_CALL_TOKENS[version] \\
                    and len(insn["operands"]) >= 2:
                call_nargs_by_desc.setdefault(
                    insn["operands"][1], set()).add(insn["operands"][0])
    # 第二十九輪 B：呼叫端標記序列（desc -> [標記 tuple]）
    caller_markers_by_desc = {}
    # 第三十二輪 B：擴充標記序列（合併推定層專用，不改 v29 口徑）
    caller_markers32_by_desc = {}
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
                _mk32 = _vb32_caller_markers(_ins, _i)
                if len(_mk32) == _insn["operands"][0]:
                    caller_markers32_by_desc.setdefault(
                        _insn["operands"][1], []).append(tuple(_mk32))''',
'''    # 呼叫點 nargs（operand0）供簽名參數數交叉驗證
    # 第三十六輪 B: 間接呼叫 (CALL_PROC_C 等, indirect_map
    # 已解析目標描述子, w7 nargs 驗證見 _vb23_id2_indirect_map)
    # 一併納入 nargs/呼叫端標記; v35 以前僅直呼叫, 致間接
    # 呼叫者全漏 (sig34 未完整 99 支無直呼叫 nargs)。
    def _call_target36(_seg_idx, _insn):
        if len(_insn["operands"]) < 2:
            return None
        if _insn["token"] in VB23_DIRECT_CALL_TOKENS[version]:
            return _insn["operands"][1]
        if _insn["token"] in VB23_INDIRECT_CALL_TOKENS[version]:
            return indirect_map.get(
                (_seg_idx, _insn["operands"][1]))
        return None
    call_nargs_by_desc = {}
    for d in seg_data:
        for insn in d["insns"]:
            _tgt36 = _call_target36(d["seg"]["index"], insn)
            if _tgt36 is not None:
                call_nargs_by_desc.setdefault(
                    _tgt36, set()).add(insn["operands"][0])
    # 第二十九輪 B：呼叫端標記序列（desc -> [標記 tuple]）
    caller_markers_by_desc = {}
    # 第三十二輪 B：擴充標記序列（合併推定層專用，不改 v29 口徑）
    caller_markers32_by_desc = {}
    # 第三十六輪 B: 陣列元素位址標記 (desc -> [型別 tuple]);
    # LOAD_ARRAY_ELEM_ADDR_B operand[1] 陣列描述子 tag 低
    # byte 為元素型別碼 (1 Integer/2 Long/3 Single/7 String;
    # sig34 GT tag1 Integer 12/12、tag3 Single 8/8, typed
    # 元素存取對照 tag1/3/7 全一致見 report);
    # LOAD_ARRAY_ELEM_ADDR 恆 String 元素 (tag7 全例)。
    caller_addr_by_desc = {}
    _tpls36 = _vb28_heap_templates(global_blob)
    for d in seg_data:
        _ins = d["insns"]
        _seg36 = d["seg"]["index"]
        _descs36 = (seg3info["modules"].get(_seg36) or {}).get(
            "procs") or []
        _w10_36 = (_descs36[0]["words"][10]
                   if _descs36 and len(_descs36[0]["words"]) > 10
                   else None)
        _imgs36 = _tpls36.get(_w10_36, [])
        _words36 = ([struct.unpack_from("<h", _imgs36[0], _o)[0]
                     for _o in range(0, len(_imgs36[0]) - 1, 2)]
                    if _imgs36 else [])
        for _i, _insn in enumerate(_ins):
            _tgt36 = _call_target36(_seg36, _insn)
            if _tgt36 is not None and _insn["operands"][0] > 0:
                _mk = _vb29_caller_markers(_ins, _i)
                if len(_mk) == _insn["operands"][0]:
                    caller_markers_by_desc.setdefault(
                        _tgt36, []).append(tuple(_mk))
                _mk32 = _vb32_caller_markers(_ins, _i)
                if len(_mk32) == _insn["operands"][0]:
                    caller_markers32_by_desc.setdefault(
                        _tgt36, []).append(tuple(_mk32))
                # 陣列元素位址引數 (同敘述 BOS 後, 數=nargs)
                _addr36 = []
                for _j in range(_i - 1, max(-1, _i - 80), -1):
                    _m36 = _ins[_j].get("mnemonic") or ""
                    if _m36.startswith("BOS"):
                        break
                    if _m36 in ("LOAD_ARRAY_ELEM_ADDR_B",
                                "LOAD_ARRAY_ELEM_ADDR"):
                        _addr36.append((_m36, _ins[_j].get(
                            "operands") or []))
                _addr36.reverse()
                if len(_addr36) == _insn["operands"][0] and _words36:
                    _types36 = []
                    for _m36, _o36 in _addr36:
                        _t36 = None
                        if len(_o36) >= 2 and _o36[1] >= 4:
                            _wi36 = (_o36[1] - 4) // 2
                            if 0 <= _wi36 + 2 < len(_words36) and \\
                                    _words36[_wi36 + 1] in (1, 2, 3):
                                _tl36 = _words36[_wi36 + 2] & 0xFF
                                _t36 = {1: "Integer", 2: "Long",
                                        3: "Single",
                                        7: "String"}.get(_tl36)
                                if _m36 == "LOAD_ARRAY_ELEM_ADDR" \\
                                        and _tl36 != 7:
                                    _t36 = None
                        _types36.append(_t36)
                    if any(_types36):
                        caller_addr_by_desc.setdefault(
                            _tgt36, []).append(tuple(_types36))''')

# 4. scan path DESC classify: collect desc accesses, apply when cls None
rep('''                    _arr_by_pos = {}
                    for _ins35 in proc["insns"]:''',
'''                    _arr_by_pos = {}
                    # 第三十六輪 B: 描述子 operand DESC 存取
                    _desc_acc36 = {}
                    for _k36, _ins36 in enumerate(proc["insns"]):
                        _m36 = _ins36.get("mnemonic") or ""
                        _o36 = _ins36.get("operands") or []
                        if _o36 and _o36[0] >= 4 and \\
                                _o36[0] < 0x8000 and \\
                                ("DESC" in _m36 or
                                 _m36 == "LOAD_DESC_C"):
                            _nxt36 = (proc["insns"][_k36 + 1].get(
                                "mnemonic") or ""
                                if _k36 + 1 < len(proc["insns"])
                                else "")
                            _desc_acc36.setdefault(
                                (_o36[0] - 4) // 2, set()).add(
                                (_m36, _nxt36))
                    for _ins35 in proc["insns"]:''')
rep('''                        if _cls is None and _ent:
                            _cls = _vb28_classify_param(
                                _ent["mn"], _slot, _ent["nexts"],
                                _ent.get("nexts4"))''',
'''                        if _cls is None and _ent:
                            _cls = _vb28_classify_param(
                                _ent["mn"], _slot, _ent["nexts"],
                                _ent.get("nexts4"))
                        if _cls is None and _pos35[_j] is not None:
                            _cls = _vb36_desc_classify(
                                _desc_acc36.get(_pos35[_j], set()))''')

# 5. caller strict: relax ambiguous + tile-only slots + addr markers
rep('''                _tags35 = None
                _slots35 = None
                if _scan35 and len(_scan35[0]) == _sig["nparam"] \\
                        and list(_scan35[0]) == [
                            _p.get("frame_offset")
                            for _p in _sig["params"]]:
                    _tags35, _slots35 = _scan35[2], _scan35[1]
                if _mks35 and _tags35 is not None:''',
'''                _tags35 = None
                _slots35 = None
                if _scan35 and len(_scan35[0]) == _sig["nparam"] \\
                        and list(_scan35[0]) == [
                            _p.get("frame_offset")
                            for _p in _sig["params"]]:
                    _tags35, _slots35 = _scan35[2], _scan35[1]
                elif all(_p.get("frame_offset") is not None
                         for _p in _sig["params"]):
                    # 第三十六輪 B: tile-only (掃描未命中) 槽寬
                    # 由 frame offset 差定, tag plain (Variant/
                    # 陣列存取形已分類證實, 未分類槽存取形
                    # 為 LONG/FAR_DWORD 類 plain 描述子)
                    _fos36 = [_p["frame_offset"]
                              for _p in _sig["params"]]
                    _fb36 = (desc["words"][7] >> 8) * 2
                    _slots35 = [_fb36 - (_fos36[0] - 6)] + [
                        _fos36[_k - 1] - _fos36[_k]
                        for _k in range(1, len(_fos36))]
                    _tags35 = [None] * len(_fos36)
                _addr36 = caller_addr_by_desc.get(
                    desc["desc_off"], [])
                if (_mks35 or _addr36) and _tags35 is not None:''')
rep('''                        _vals = {_m[_j] for _m in _mks35
                                 if len(_m) == _sig["nparam"]}
                        if len(_vals) != 1:
                            continue
                        _t35, _b35 = next(iter(_vals))''',
'''                        _vals = {_m[_j] for _m in _mks35
                                 if len(_m) == _sig["nparam"]}
                        # 第三十六輪 B: 歧義標記 (None,None) 不
                        # 否決已分類標記一致者 (GT 26/26, 見
                        # report); 已分類標記須唯一且至少一處
                        _typed36 = {_v for _v in _vals if _v[0]}
                        if len(_typed36) == 1:
                            _t35, _b35 = next(iter(_typed36))
                        else:
                            # 陣列元素位址 tag 型別 (全站一致)
                            _avals36 = {_a[_j] for _a in _addr36
                                        if len(_a) == _sig["nparam"]
                                        and _a[_j]}
                            if len(_avals36) != 1:
                                continue
                            _t35 = next(iter(_avals36))
                            _b35 = True if _t35 == "Integer" \\
                                else None''')
# acc_ok for addr types: String/Single/Long already; Integer ok
p.write_text(s,encoding='utf-8')
print('patched')
