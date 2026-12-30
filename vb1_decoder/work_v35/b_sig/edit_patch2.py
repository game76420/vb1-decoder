import pathlib
p=pathlib.Path("work_v35/b_sig/vb1_decoder.py"); s=p.read_text(encoding="utf-8")
def rep(old,new):
    global s
    assert old in s, old[:100]
    s=s.replace(old,new,1)
# precompute: group items carry desc_off + access/array maps; scan2 result
rep('''    _vb34_scan = {}
    _vb34_groups = {}''',
'''    _vb34_scan = {}
    _vb35_scan = {}
    _vb34_groups = {}''')
rep('''            _vb34_groups.setdefault(_desc["words"][10], []).append(
                (_seg, _i, _desc["words"], _ops))''',
'''            _access35, _array35 = {}, {}
            for _ins in _pr["insns"]:
                _m35 = _ins.get("mnemonic") or ""
                _o35 = _ins.get("operands") or []
                if "LOCAL" in _m35 and _o35 and _o35[0] >= 4 \\
                        and _shared.get(_o35[0], 0) == 1:
                    _access35.setdefault((_o35[0] - 4) // 2,
                                         set()).add(_m35)
                if "ARRAY" in _m35 and len(_o35) >= 2 \\
                        and _o35[1] >= 4:
                    _array35.setdefault((_o35[1] - 4) // 2,
                                        set()).add(_m35)
            _vb34_groups.setdefault(_desc["words"][10], []).append(
                (_seg, _i, _desc["words"], _ops, _desc["desc_off"],
                 _access35, _array35))''')
rep('''        for _seg, _i, _dw, _ops in _items:''',
'''        for _seg, _i, _dw, _ops, _doff, _acc35, _arr35 in _items:''')
rep('''        for _idx, (_seg, _i, _dw, _ops) in enumerate(_items):''',
'''        for _idx, (_seg, _i, _dw, _ops, _doff, _acc35,
                   _arr35) in enumerate(_items):''')
rep('''            _got = _vb34_desc_scan(_words, _lo, _hi, _frame,
                                   _anchors)
            if _got:
                _vb34_scan[(_seg, _i)] = _got''',
'''            _got = _vb34_desc_scan(_words, _lo, _hi, _frame,
                                   _anchors)
            if _got:
                _vb34_scan[(_seg, _i)] = _got
            _cn35 = call_nargs_by_desc.get(_doff)
            _got35 = _vb35_desc_scan(
                _words, _lo, _hi, _frame, _anchors, _acc35,
                _arr35,
                next(iter(_cn35)) if _cn35 and len(_cn35) == 1
                else None)
            if _got35:
                _vb35_scan[(_seg, _i)] = _got35''')
p.write_text(s,encoding="utf-8"); print("part2 ok")
