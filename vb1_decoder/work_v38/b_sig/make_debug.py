#!/usr/bin/env python3
import os
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,"backup_v37_decoder.py"),encoding="utf-8").read()
anchor='    # 外部描述子呼叫目標名（link 對應者用函式名，其餘身分名）'
assert src.count(anchor)==1
block='''    # v38 B debug census (analysis only, not in patch)
    _dbg38 = {"procs": [], "templates": {},
              "indirect_map": {str(k): v for k, v in
                               indirect_map.items()},
              "desc_owner": {str(k): list(v) for k, v in
                             _desc_owner.items()},
              "caller_markers32": {str(k): [list(map(list, m))
                                            for m in v]
                                   for k, v in
                                   caller_markers32_by_desc.items()},
              "ext_offs": sorted(ext_recs)}
    for _d in seg_data:
        _seg = _d["seg"]["index"]
        _descs = (seg3info["modules"].get(_seg) or {}).get(
            "procs") or []
        _dmap = {x["code_off"]: x for x in _descs}
        for _i, _proc in enumerate(_d["procs"]):
            _desc = _dmap.get(_proc["start"])
            _sig = proc_signature.get((_seg, _i)) or {}
            _w10 = (_desc["words"][10] if _desc
                    and len(_desc["words"]) > 10 else None)
            if _w10 is not None and _w10 not in _dbg38["templates"]:
                _imgs = _vb28_tpls.get(_w10, [])
                _dbg38["templates"][_w10] = (
                    [struct.unpack_from("<h", _imgs[0], _o)[0]
                     for _o in range(0, len(_imgs[0]) - 1, 2)]
                    if _imgs else [])
            _dbg38["procs"].append({
                "seg": _seg, "idx": _i,
                "label": proc_label.get((_seg, _i)),
                "desc_off": _desc["desc_off"] if _desc else None,
                "words": _desc["words"] if _desc else None,
                "w10": _w10,
                "event": (event_by_proc.get((_seg, _i)) or {}).get(
                    "event"),
                "sig": {k: _sig.get(k) for k in (
                    "kind", "return_type", "nparam", "kind_proven",
                    "nparam_proven", "types_proven",
                    "param_desc_tile", "param_desc_scan",
                    "call_nargs")},
                "params": [dict(p) for p in _sig.get("params", [])],
                "insns": [[x.get("mnemonic"), x.get("operands"),
                           x.get("token")] for x in _proc["insns"]]})
    globals()["DEBUG38"] = _dbg38
'''
open(os.path.join(HERE,"debug_decoder.py"),"w",encoding="utf-8").write(
    src.replace(anchor, block+anchor))
print("ok")
