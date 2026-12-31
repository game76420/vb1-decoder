#!/usr/bin/env python3
"""v41C apply2: (1) 模組跨 code segment 時 w10 群描述子以
code_off/next 精確 tiling [0,seg_len] 且筆數=cnt、路徑唯一才採
(WINGEN seg7/8 同模組 md8040 cnt32, 描述子交錯於全域 chain,
連續表退回錯配); (2) id2 模板值先 exact 命中已知描述子,
再 &~7 tag 遮罩 (溢出段描述子 id 低位 bit1/2 為段編碼,
遮罩誤殺 WINGEN seg40 slot26-32)。"""
src = open('vb1_decoder.py', encoding='utf-8').read()

old = '''            if (_w and _w[0][12] == 0
                    and all(_w[i][12] < _w[i + 1][12]
                            and _w[i][18] == _w[i + 1][12]
                            for i in range(len(_w) - 1))
                    and (_seg_len is None
                         or _w[-1][18] <= _seg_len)):
                offs = _cand
'''
new = '''            if (_w and _w[0][12] == 0
                    and all(_w[i][12] < _w[i + 1][12]
                            and _w[i][18] == _w[i + 1][12]
                            for i in range(len(_w) - 1))
                    and (_seg_len is None
                         or _w[-1][18] <= _seg_len)):
                offs = _cand
            elif _seg_len:
                # v41C: 模組跨多個 code segment 時同 w10 群含
                # 其他 segment 的描述子 (code_off 重疊), 排序
                # 相接守衛必敗而退回連續表錯配。改以精確 tiling
                # 選子集: code_off->next_code_off 恰覆蓋
                # [0, seg_len]、筆數 == 程序數、路徑唯一才採
                # (WINGEN seg7: w10=8040 群 32 筆含 seg8 一筆,
                # 唯一 tiling 31 筆覆蓋 seg7 全長)。
                _edges = {}
                for _c in _cand:
                    _cw = read_rec(_c)
                    if 0 <= _cw[12] < _cw[18] <= _seg_len:
                        _edges.setdefault(_cw[12], []).append(
                            (_cw[18], _c))
                # DP: offset -> {筆數: (路徑數上限2, 前驅)}
                _dp = {0: {0: (1, None)}}
                for _off in sorted(_edges):
                    if _off not in _dp:
                        continue
                    for _nxt, _c in _edges[_off]:
                        _slot = _dp.setdefault(_nxt, {})
                        for _n, (_ways, _prev) in list(
                                _dp[_off].items()):
                            if _n + 1 > cnt:
                                continue
                            _old = _slot.get(_n + 1)
                            if _old is None:
                                _slot[_n + 1] = (_ways, (_off, _c))
                            else:
                                _slot[_n + 1] = (
                                    min(2, _old[0] + _ways),
                                    _old[1])
                _fin = _dp.get(_seg_len, {}).get(cnt)
                if _fin is not None and _fin[0] == 1:
                    _path, _cur_off, _n = [], _seg_len, cnt
                    while _n > 0:
                        _prev_off, _c = _dp[_cur_off][_n][1]
                        _path.append(_c)
                        _cur_off, _n = _prev_off, _n - 1
                    offs = _path[::-1]
'''
assert src.count(old) == 1; src = src.replace(old, new)

old = '''                val = struct.unpack_from("<H", blob, data_off + slot)[0]
                if not val or (val & ~7) not in known:
                    continue
                desc = val & ~7'''
new = '''                val = struct.unpack_from("<H", blob, data_off + slot)[0]
                # v41C: 溢出描述子段 id = off+2k, 低位 bit1/2
                # 為段編碼非 tag, 先 exact 命中再 &~7 遮罩
                # (WINGEN seg40 模板值 26370/27266 皆 exact
                # ext/proc 描述子, 遮罩後皆非已知而誤殺)。
                if val in known:
                    desc = val
                elif val and (val & ~7) in known:
                    desc = val & ~7
                else:
                    continue'''
assert src.count(old) == 1; src = src.replace(old, new)
open('vb1_decoder.py', 'w', encoding='utf-8').write(src)
print('ok')
