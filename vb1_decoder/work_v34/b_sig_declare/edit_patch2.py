#!/usr/bin/env python3
"""v34 B 編輯 part2: 描述子掃描整合 + 轉傳傳播 + F 層 Mh 兩支。"""
import os
P = os.path.join(os.path.dirname(__file__), "vb1_decoder.py")
s = open(P, encoding="utf-8").read()

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:80])
    s = s.replace(old, new)

# --- 描述子掃描預算 (同 w10 群程序序區間) ---
rep('''    # 第二十八輪 A：heap 模板（w10 鍵）供參數描述子 tiling
    _vb28_tpls = _vb28_heap_templates(global_blob)
    event_named_count = 0''',
'''    # 第二十八輪 A：heap 模板（w10 鍵）供參數描述子 tiling
    _vb28_tpls = _vb28_heap_templates(global_blob)
    # 第三十四輪 B：參數描述子掃描預算（同 w10 群程序序，
    # operand 區間夾住搜尋；GT 735/735，見 _vb34_desc_scan）
    _vb34_scan = {}
    _vb34_groups = {}
    for _d in seg_data:
        _seg = _d["seg"]["index"]
        _descs = (seg3info["modules"].get(_seg) or {}).get(
            "procs") or []
        _dmap = {x["code_off"]: x for x in _descs}
        _shared = collections.Counter()
        for _pr in _d["procs"]:
            _shared.update({
                _ins["operands"][0] for _ins in _pr["insns"]
                if _ins.get("mnemonic")
                and "LOCAL" in _ins["mnemonic"]
                and _ins.get("operands")
                and _ins["operands"][0] < 0x8000})
        for _i, _pr in enumerate(_d["procs"]):
            _desc = _dmap.get(_pr["start"])
            if not _desc or len(_desc["words"]) <= 10:
                continue
            _ops = sorted({
                _ins["operands"][0] for _ins in _pr["insns"]
                if _ins.get("mnemonic")
                and "LOCAL" in _ins["mnemonic"]
                and _ins.get("operands")
                and _ins["operands"][0] < 0x8000
                and _shared.get(_ins["operands"][0], 0) == 1})
            _vb34_groups.setdefault(_desc["words"][10], []).append(
                (_seg, _i, _desc["words"], _ops))
    for _w10, _items in _vb34_groups.items():
        _imgs = _vb28_tpls.get(_w10, [])
        if not _imgs:
            continue
        _img = _imgs[0]
        _words = [struct.unpack_from("<h", _img, _o)[0]
                  for _o in range(0, len(_img) - 1, 2)]
        _ranges = []
        for _seg, _i, _dw, _ops in _items:
            _wo = [(_o - 4) // 2 for _o in _ops if _o >= 4]
            _ranges.append((min(_wo), max(_wo)) if _wo else None)
        for _idx, (_seg, _i, _dw, _ops) in enumerate(_items):
            _frame = (_dw[7] >> 8) * 2
            if not _frame:
                continue
            _anchors = []
            for _o in _ops:
                if _o >= 4 and (_o - 4) // 2 < len(_words):
                    _fr = _words[(_o - 4) // 2]
                    if 6 <= _fr <= 400 and _fr % 2 == 0:
                        _anchors.append(((_o - 4) // 2, _fr))
            _anchors = sorted(set(_anchors))
            _lo = 0
            for _k in range(_idx - 1, -1, -1):
                if _ranges[_k]:
                    _lo = _ranges[_k][1] + 1
                    break
            _hi = len(_words)
            for _k in range(_idx + 1, len(_items)):
                if _ranges[_k]:
                    _hi = _ranges[_k][0]
                    break
            _got = _vb34_desc_scan(_words, _lo, _hi, _frame,
                                   _anchors)
            if _got:
                _vb34_scan[(_seg, _i)] = _got
    event_named_count = 0''')

# --- tile 失敗時套用掃描 ---
rep('''                elif ((desc["words"][7] >> 8) > 0
                        and _call_nargs != _sig.get("nparam")):
                    _sig["nparam_proven"] = False
                    _sig["source"] += (
                        "；w7 為引數框 word 數，參數數未證實（推定）")''',
'''                elif ((desc["words"][7] >> 8) > 0
                        and _call_nargs != _sig.get("nparam")):
                    _sig["nparam_proven"] = False
                    _sig["source"] += (
                        "；w7 為引數框 word 數，參數數未證實（推定）")
            # 第三十四輪 B：描述子掃描（tile 失敗時；唯一 seq
            # 且呼叫 nargs 不矛盾、既有 nparam 證實不衝突才採；
            # nparam/順序/槽寬證實，型別依存取形分類）
            _sig["param_desc_scan"] = False
            if ev is None and desc and not _sig["param_desc_tile"]:
                _scan = _vb34_scan.get((seg_idx, i))
                if _scan and (_call_nargs is None
                              or _call_nargs == len(_scan[0])) and \\
                        not (_sig.get("nparam_proven")
                             and _sig.get("nparam") != len(_scan[0])):
                    _seq, _slots = _scan
                    _by_frame = _vb28_param_access(
                        proc["insns"],
                        _vb28_tpls.get(desc["words"][10], [])
                        if len(desc["words"]) > 10 else [],
                        _shared_all)
                    _params = []
                    for _j, (_fr, _slot) in enumerate(
                            zip(_seq, _slots)):
                        _ent = _by_frame.get(_fr)
                        _cls = (_vb28_classify_param(
                            _ent["mn"], _slot, _ent["nexts"],
                            _ent.get("nexts4")) if _ent else None)
                        if _cls:
                            _params.append({
                                "name": f"arg{_j + 1}",
                                "type": _cls[0], "byref": _cls[1],
                                "proven": True,
                                "frame_offset": _fr})
                        else:
                            _params.append({
                                "name": f"arg{_j + 1}",
                                "type": "Variant", "byref": None,
                                "proven": False,
                                "frame_offset": _fr})
                    _sig["nparam"] = len(_seq)
                    _sig["nparam_proven"] = True
                    _sig["params"] = _params
                    _sig["types_proven"] = all(
                        _p["proven"] for _p in _params)
                    _sig["param_desc_tile"] = True
                    _sig["param_desc_scan"] = True
                    _sig["source"] = (
                        "程序描述子 w6/w7+heap 模板參數描述子掃描"
                        "（唯一 seq，參數數/順序/槽寬證實"
                        + ("；型別存取形分類證實）"
                           if _sig["types_proven"] else
                           "；部分型別未分類，Variant 推定明標）"))''')

open(P, "w", encoding="utf-8").write(s)
print("part2 ok")
