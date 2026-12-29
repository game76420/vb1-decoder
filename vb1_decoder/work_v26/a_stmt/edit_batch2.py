#!/usr/bin/env python3
"""v26A 批次二：seg3 w13 全域 chain 以 w10 模組識別過濾。"""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "vb1_decoder.py")
src = open(p, encoding="utf-8").read()
old = '''        others = {t for s, t in rel.items() if s != seg_idx}
        chain, cur, seen = [], table, set()
        while (cur is not None and cur != 0xFFFF and cur not in seen
               and cur + 56 <= len(seg3)):
            if chain and cur in others:
                break
            seen.add(cur)
            chain.append(cur)
            cur = struct.unpack_from("<28H", seg3, cur)[13]
        cand = [c for c in chain if c not in ext_recs]
        cand_w = [struct.unpack_from("<28H", seg3, c) for c in cand]
        chain_ok = (
            cnt > 0 and len(cand) == cnt and cand_w[0][12] == 0 and
            all(cand_w[i][12] < cand_w[i + 1][12] and
                cand_w[i][18] == cand_w[i + 1][12]
                for i in range(len(cand_w) - 1)))
        offs = cand if chain_ok else [table + i * 56 for i in range(cnt)]'''
new = '''        others = {t for s, t in rel.items() if s != seg_idx}
        chain, cur, seen = [], table, set()
        while (cur is not None and cur != 0xFFFF and cur not in seen
               and cur + 56 <= len(seg3)):
            if chain and cur in others:
                break
            seen.add(cur)
            chain.append(cur)
            cur = struct.unpack_from("<28H", seg3, cur)[13]
        cand = [c for c in chain if c not in ext_recs]
        cand_w = [struct.unpack_from("<28H", seg3, c) for c in cand]
        chain_ok = (
            cnt > 0 and len(cand) == cnt and cand_w[0][12] == 0 and
            all(cand_w[i][12] < cand_w[i + 1][12] and
                cand_w[i][18] == cand_w[i + 1][12]
                for i in range(len(cand_w) - 1)))
        offs = cand if chain_ok else [table + i * 56 for i in range(cnt)]
        if not chain_ok and cnt > 0 and table + 56 <= len(seg3):
            # 第二十六輪 A：w13 為全域 chain，交錯多模組描述子，
            # w10 為模組識別（同模組恆同值）。舊守衛全有全無失敗
            # 時退回連續表，desc 大量錯配（Spades27/TwoHandedSpades/
            # GradeBook302 call_unresolved 661）。改走全域 chain，
            # 以 table 首筆 w10 過濾、code_off 排序驗證（首筆 0、
            # 嚴格遞增、next 相接、末筆不越段長）後採用。
            _w10 = struct.unpack_from("<28H", seg3, table)[10]
            _chain, _cur, _seen = [], table, set()
            while (_cur is not None and _cur != 0xFFFF
                   and _cur not in _seen and _cur + 56 <= len(seg3)):
                _seen.add(_cur)
                _chain.append(_cur)
                _cur = struct.unpack_from("<28H", seg3, _cur)[13]
            _cand = [c for c in _chain if c not in ext_recs
                     and struct.unpack_from("<28H", seg3, c)[10] == _w10]
            _cand.sort(key=lambda c: struct.unpack_from(
                "<28H", seg3, c)[12])
            _w = [struct.unpack_from("<28H", seg3, c) for c in _cand]
            _seg_len = None
            for _sg in ne.segments:
                if _sg["index"] == seg_idx:
                    _seg_len = _sg["length"]
                    break
            if (_w and _w[0][12] == 0
                    and all(_w[i][12] < _w[i + 1][12]
                            and _w[i][18] == _w[i + 1][12]
                            for i in range(len(_w) - 1))
                    and (_seg_len is None
                         or _w[-1][18] <= _seg_len)):
                offs = _cand'''
assert src.count(old) == 1
src = src.replace(old, new)
open(p, "w", encoding="utf-8").write(src)
print("batch2 ok")
