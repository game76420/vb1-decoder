import pathlib
p=pathlib.Path("work_v35/b_sig/vb1_decoder.py"); s=p.read_text(encoding="utf-8")
def rep(old,new):
    global s
    assert old in s, old[:100]
    s=s.replace(old,new,1)
rep("    _vb35_scan = {}\n","    _vb35_ctx = {}\n")
rep('''            _cn35 = call_nargs_by_desc.get(_doff)
            _got35 = _vb35_desc_scan(
                _words, _lo, _hi, _frame, _anchors, _acc35,
                _arr35,
                next(iter(_cn35)) if _cn35 and len(_cn35) == 1
                else None)
            if _got35:
                _vb35_scan[(_seg, _i)] = _got35''',
'''            # v2 掃描改 lazy：僅 tile 失敗或型別未證實時算
            # （全程序預算 placeholder 分支成本過高，量化
            # 逾時實測後改此；結果不變）
            _cn35 = call_nargs_by_desc.get(_doff)
            _vb35_ctx[(_seg, _i)] = (
                _words, _lo, _hi, _frame, _anchors, _acc35,
                _arr35,
                next(iter(_cn35)) if _cn35 and len(_cn35) == 1
                else None)''')
rep('''            _scan35 = _vb35_scan.get((seg_idx, i)) \\
                if ev is None and desc else None''',
'''            _scan35 = None
            if ev is None and desc and (
                    not _sig["param_desc_tile"]
                    or not _sig.get("types_proven")):
                _ctx35 = _vb35_ctx.get((seg_idx, i))
                if _ctx35:
                    _scan35 = _vb35_desc_scan(*_ctx35)''')
p.write_text(s,encoding="utf-8"); print("part4 ok")
