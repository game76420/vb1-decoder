#!/usr/bin/env python3
"""v37 B patch3: Variant 陣列存取不作元素型別/ tag 收斂/效能快取。"""
import os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "vb1_decoder.py")
s = open(P, encoding="utf-8").read()
orig = s

def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (s.count(old), old[:80])
    s = s.replace(old, new)

# tag 只收有 GT 分類的 C501-C504+C507 (C505/6/8 形狀擴充
# 造成 GroceryManager202 seg4_Proc21 掃描候選退步)
rep("""_VB35_ARRAY_TAGS = (-15103, -15102, -15101, -15100, -15099,
                    -15098, -15097, -15096)""",
    "_VB35_ARRAY_TAGS = (-15103, -15102, -15101, -15100, -15097)")
rep("# 未完整主因)。C505/C506/C508 一併收 tag 形, 型別未有\n# GT 不分類。",
    "# 未完整主因)。C505/C506/C508 無 GT 分類不收。")

# scan typed: Variant 元素存取為泛用轉換, 不作元素型別證據
rep("""                            _ets = {_VB35_ARRAY_ELEM[_m]
                                    for _m in _arr_by_pos.get(
                                        _pos35[_j], [])
                                    if _m in _VB35_ARRAY_ELEM}""",
    """                            _ets = {_VB35_ARRAY_ELEM[_m]
                                    for _m in _arr_by_pos.get(
                                        _pos35[_j], [])
                                    if _m in _VB35_ARRAY_ELEM}
                            _ets.discard("Variant")""")
# 後處理 typed 同理
rep("""                        if _m37 in _VB35_ARRAY_ELEM:
                            _ent37["typed"].add(
                                _VB35_ARRAY_ELEM[_m37])""",
    """                        if _m37 in _VB35_ARRAY_ELEM and \\
                                _VB35_ARRAY_ELEM[_m37] != "Variant":
                            _ent37["typed"].add(
                                _VB35_ARRAY_ELEM[_m37])""")

# 模板 words 快取 (陣列後處理)
rep("""    _vb28_tpls = _vb28_heap_templates(global_blob)""",
    """    _vb28_tpls = _vb28_heap_templates(global_blob)
    _words37_cache = {}""")
rep("""                    _img37 = _imgs37[0]
                    _w37 = [struct.unpack_from("<h", _img37, _o)[0]
                            for _o in range(0, len(_img37) - 1, 2)]""",
    """                    _w10_37 = desc["words"][10]
                    _w37 = _words37_cache.get(_w10_37)
                    if _w37 is None:
                        _img37 = _imgs37[0]
                        _w37 = [struct.unpack_from(
                            "<h", _img37, _o)[0]
                            for _o in range(0, len(_img37) - 1, 2)]
                        _words37_cache[_w10_37] = _w37""")

# 轉傳: 預算 maps + param_access 快取
rep("""    _shared_cache37 = {}
    for _iter37 in range(6):""",
    """    _seg_maps37 = {}
    for _d in seg_data:
        _seg0 = _d["seg"]["index"]
        _descs0 = (seg3info["modules"].get(_seg0)
                   or {}).get("procs") or []
        _shared0 = collections.Counter()
        for _pr in _d["procs"]:
            _shared0.update({
                _ins["operands"][0] for _ins in _pr["insns"]
                if _ins.get("mnemonic")
                and "LOCAL" in _ins["mnemonic"]
                and _ins.get("operands")
                and _ins["operands"][0] < 0x8000})
        _seg_maps37[_seg0] = (
            {x["code_off"]: x for x in _descs0}, _shared0)
    _access_cache37 = {}
    for _iter37 in range(6):""")
rep("""            _descs = (seg3info["modules"].get(_seg)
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
                    and _ins["operands"][0] < 0x8000})""",
    """            _dmap, _shared37 = _seg_maps37[_seg]""")
rep("""                    _tdesc = None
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
                        break""",
    """                    _tdmap, _tshared = _seg_maps37[_owner[0]]
                    _tproc = None
                    for _d2 in seg_data:
                        if _d2["seg"]["index"] == _owner[0]:
                            _tproc = _d2["procs"][_owner[1]]
                            break
                    _tdesc = _tdmap.get(_tproc["start"]) \\
                        if _tproc else None""")
# _fwd_slot_ok 快取 param_access: 以 id(proc) 鍵
rep("""        _imgs37 = (_vb28_tpls.get(_desc37["words"][10], [])
                   if _desc37 and len(_desc37["words"]) > 10
                   else [])
        _by37 = _vb28_param_access(_proc37["insns"], _imgs37,
                                   _shared37)""",
    """        _ck37 = id(_proc37)
        _by37 = _access_cache37.get(_ck37)
        if _by37 is None:
            _imgs37 = (_vb28_tpls.get(_desc37["words"][10], [])
                       if _desc37 and len(_desc37["words"]) > 10
                       else [])
            _by37 = _vb28_param_access(_proc37["insns"],
                                       _imgs37, _shared37)
            _access_cache37[_ck37] = _by37""")
# _access_cache37 須在 _fwd_slot_ok 定義前存在
rep("""    def _fwd_frames37(_sig37, _desc37):""",
    """    _access_cache37 = {}

    def _fwd_frames37(_sig37, _desc37):""")
rep("""    _access_cache37 = {}
    for _iter37 in range(6):""",
    """    for _iter37 in range(6):""")

assert s != orig
open(P, "w", encoding="utf-8").write(s)
print("patched3", len(orig), "->", len(s))
