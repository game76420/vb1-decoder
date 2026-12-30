#!/usr/bin/env python3
p = 'pkg_after_decoder.py'
s = open(p, encoding='utf-8').read()
old = '''    seg3 = ne.segment_bytes(ne.segments[2])
    chain, seen_md, md = [], set(), 72
    while md != 0xFFFF and md not in seen_md and md + 64 <= len(seg3):
        seen_md.add(md)
        w = list(struct.unpack_from("<32H", seg3, md))
        if w[0] != 22 or w[21] != 0xFFFD or w[29] != 256:
            break'''
new = '''    seg3 = ne.segment_bytes(ne.segments[2])
    # v31A: 鏈首由全域描述子（seg3+136）w15 指向，多數為 72，
    # WallpaperManager 為 760（760->3008->72->3520->4424，
    # w13 32/3/12/0/2 與 seg4-7 程序數 32/3/12/2 恰對應）；
    # 舊版固定 72 使該支模組對應全錯位。
    md = 72
    if len(seg3) >= 200:
        _gw = struct.unpack_from("<32H", seg3, 136)
        if _gw[0] == 22 and _gw[15] not in (0, 0xFFFF) \\
                and _gw[15] + 64 <= len(seg3):
            md = _gw[15]
    chain, seen_md = [], set()
    while md != 0xFFFF and md not in seen_md and md + 64 <= len(seg3):
        seen_md.add(md)
        w = list(struct.unpack_from("<32H", seg3, md))
        # v31A: w29 有 256 與 4352 兩型（FontMonster md39416、
        # WindowsMailManager md15768、circular md2104 皆 4352，
        # 其 w13 與對應 seg 程序數恰合、w15 續鏈完整）；
        # 舊版只認 256 使鏈在此斷裂、後續模組全無模板對應。
        if w[0] != 22 or w[21] != 0xFFFD or w[29] not in (256, 4352):
            break'''
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print('ok')
