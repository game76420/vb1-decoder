#!/usr/bin/env python3
"""v41C apply1: 描述子統一 id 空間（溢出描述子段）。
證據: WINGEN seg3/4/5 皆 0x1d10 資料段; proc 記錄 w11=段內off+2k+1,
w10(模組)/w13(chain)/md w15(next)/呼叫 operand 皆 = off+2k;
全 344 支 VB2/3 自指記錄 id 無碰撞; WINGEN proc id 2493=程序總數,
FontMonster 1152=程序總數。連續表跨段: 前段恰填滿, 溢出段 off8 續接。
單描述子段(k=0)行為與舊版相同。"""
import re
src = open('vb1_decoder.py', encoding='utf-8').read()

new_block = '''def _vb23_descriptor_segments(ne):
    """描述子段清單 [(k, seg, blob)]: seg3 起連續資料段
    (flags & 0x100)。v41C: 描述子表超過 64K 時溢出至後續
    資料段 (WINGEN seg3/4/5、FontMonster seg3/4, 皆 seg3
    恰 65480B 填滿); 描述子 id 統一空間 = 段內 offset + 2k
    (k=溢出序號), 證據: proc w11=id+1、w10 模組 id、w13 chain
    次筆 id、模組描述子 w15 次模組 id、直接呼叫 operand 皆同
    編碼; 全 344 支 VB2/3 自指記錄 id 無碰撞, WINGEN proc id
    2493/FontMonster 1152 恰等程序總數。單段時 k=0 同舊版。"""
    out = []
    if len(ne.segments) < 3:
        return out
    for k, seg in enumerate(ne.segments[2:]):
        if k and not (seg["flags"] & 0x0100):
            break
        out.append((k, seg, ne.segment_bytes(seg)))
    return out


def _vb23_scan_seg3_records(seg3, version, base=0):
    """全掃描描述子段程序/外部描述子記錄。回傳 (proc_recs,
    ext_recs), 皆 {desc_id: words list}; base=2k (v41C 溢出段)。"""
    want20 = 0x0FFD if version == 2 else 0x0FFE
    proc_recs, ext_recs = {}, {}
    for off in range(0, len(seg3) - 55, 2):
        w = struct.unpack_from("<28H", seg3, off)
        if w[11] == off + base + 1 and (w[7] & 0xFF) == 0x34 \\
                and w[20] == want20:
            proc_recs[off + base] = list(w)
        elif (w[7] & 0xFF) == 0x0C and w[27] in (0x0100, 0x0102) \\
                and w[6] in _VB23_EXT_W6 and w[11] == w[10]:
            # 第二十四輪 B：w27=0x0102 變體（WallpaperManager 6 筆，
            # w18=6/w26=4；全 147 支放寬判準僅此 6 筆，無假陽性）
            ext_recs[off + base] = list(w)
    return proc_recs, ext_recs


def _vb23_parse_seg3(ne, version, proc_counts):
    """回傳 dict：modules {seg: {table, module_desc_off, module_ok,
    module_words, procs[{desc_off, code_off, next_code_off, words}]}},
    desc_owner {desc_off: (seg, proc_index)}, proc_records, ext_records。
    desc_off/table/module_desc_off 皆統一描述子 id (v41C, 見
    _vb23_descriptor_segments; 單段時等於 seg3 offset)。
    proc_counts: {segment: 程序數}。"""
    desc_segs = _vb23_descriptor_segments(ne)
    seg3 = desc_segs[0][2] if desc_segs else b""
    proc_recs, ext_recs, rec_words, md_words = {}, {}, {}, {}
    for k, _seg, blob in desc_segs:
        _p, _e = _vb23_scan_seg3_records(blob, version, base=2 * k)
        proc_recs.update(_p)
        ext_recs.update(_e)
        # chain 讀取映射: 自指記錄 (w11=id+1, 不限 w7 型) + ext;
        # 模組描述子映射: w0=0x16 且 w21=0xFFFD (全語料 id 無碰撞)
        for off in range(0, len(blob) - 55, 2):
            w = struct.unpack_from("<28H", blob, off)
            if w[11] == off + 2 * k + 1:
                rec_words[off + 2 * k] = list(w)
        for off in range(0, len(blob) - 63, 2):
            w = struct.unpack_from("<32H", blob, off)
            if w[0] == 0x16 and w[21] == 0xFFFD:
                md_words[off + 2 * k] = list(w)
    rec_words.update(ext_recs)

    def read_rec(desc_id):
        w = rec_words.get(desc_id)
        if w is not None:
            return w
        # 單段相容: 舊版直接讀 seg3 原始 words (非自指記錄)
        if len(desc_segs) == 1 and 0 <= desc_id \\
                and desc_id + 56 <= len(seg3):
            return list(struct.unpack_from("<28H", seg3, desc_id))
        return None

    rel = {}
    for k, seg, _blob in desc_segs:
        for r in _vb23_relocations(ne, seg):
            # 同 code seg 多筆重定位 = 程序表跨描述子段續接
            # (FontMonster seg18/WINGEN seg34: 首筆在 seg3,
            # 續接錨在溢出段 off8), 取首筆為表起點。
            if r["target_seg"] not in rel:
                rel[r["target_seg"]] = (r["off"] - 38 + 2 * k, k,
                                        r["off"] - 38)
    modules, desc_owner = {}, {}
    for seg_idx, (table, table_k, table_off) in sorted(rel.items()):
        cnt = proc_counts.get(seg_idx, 0)
        # 第十三輪：描述子以 w13 鏈串連全域清單，模組段 = 自其 table
        # 起至下一模組 table 之前；段內非 ext 記錄依鏈序即程序描述子
        # （code_off 遞增、首筆 0）。舊「table+i*56 連續」假設在描述子
        # 亂序時（PIM/KINGCORN/3DXWD）對錯程序，call_unresolved 誤報。
        # 守衛：段內候選數 == 程序數且 code_off 首筆 0、嚴格遞增、
        # next_code_off 與次筆 code_off 相接，才用鏈序；否則退回舊法。
        others = {t for s, (t, _k, _o) in rel.items() if s != seg_idx}
        chain, cur, seen = [], table, set()
        while (cur is not None and cur != 0xFFFF and cur not in seen
               and read_rec(cur) is not None):
            if chain and cur in others:
                break
            seen.add(cur)
            chain.append(cur)
            cur = read_rec(cur)[13]
        cand = [c for c in chain if c not in ext_recs]
        cand_w = [read_rec(c) for c in cand]
        chain_ok = (
            cnt > 0 and len(cand) == cnt and cand_w[0][12] == 0 and
            all(cand_w[i][12] < cand_w[i + 1][12] and
                cand_w[i][18] == cand_w[i + 1][12]
                for i in range(len(cand_w) - 1)))
        if chain_ok:
            offs = cand
        else:
            # 連續表退回法: 同段 56B 連續, 跨段時溢出段 off8
            # 續接 (v41C: 前段恰填滿、續接錨重定位 off46 佐證);
            # 單段時與舊 table+i*56 相同。
            offs, _k, _off = [], table_k, table_off
            while len(offs) < cnt and _k < len(desc_segs):
                _blob = desc_segs[_k][2]
                if _off + 56 > len(_blob):
                    _k += 1
                    _off = 8
                    continue
                offs.append(_off + 2 * _k)
                _off += 56
        if not chain_ok and cnt > 0 and read_rec(table) is not None:
            # 第二十六輪 A：w13 為全域 chain，交錯多模組描述子，
            # w10 為模組識別（同模組恆同值）。舊守衛全有全無失敗
            # 時退回連續表，desc 大量錯配（Spades27/TwoHandedSpades/
            # GradeBook302 call_unresolved 661）。改走全域 chain，
            # 以 table 首筆 w10 過濾、code_off 排序驗證（首筆 0、
            # 嚴格遞增、next 相接、末筆不越段長）後採用。
            _w10 = read_rec(table)[10]
            _chain, _cur, _seen = [], table, set()
            while (_cur is not None and _cur != 0xFFFF
                   and _cur not in _seen
                   and read_rec(_cur) is not None):
                _seen.add(_cur)
                _chain.append(_cur)
                _cur = read_rec(_cur)[13]
            _cand = [c for c in _chain if c not in ext_recs
                     and read_rec(c)[10] == _w10]
            _cand.sort(key=lambda c: read_rec(c)[12])
            _w = [read_rec(c) for c in _cand]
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
                offs = _cand
        procs = []
        for i, off in enumerate(offs):
            w = read_rec(off)
            if w is None:
                break
            procs.append({"desc_off": off, "words": list(w),
                          "code_off": w[12], "next_code_off": w[18]})
            desc_owner[off] = (seg_idx, i)
        mod_off = table - 64
        _mod_blob = desc_segs[table_k][2]
        mod_words = (list(struct.unpack_from(
            "<32H", _mod_blob, table_off - 64))
            if 0 <= table_off - 64
            and table_off - 64 + 64 <= len(_mod_blob) else None)
        # 模組描述子有效性：w0=0x16 且（w13=程序數或 w11 flags 型式）；
        # 少數模組前有額外描述子插入（VBX/UDT/Declare 推定），明標異常。
        mod_ok = bool(mod_words) and mod_words[0] == 0x16 and (
            mod_words[13] == cnt or (mod_words[11] & 0x80) != 0)
        modules[seg_idx] = {"table": table, "module_desc_off": mod_off,
                            "module_words": mod_words, "module_ok": mod_ok,
                            "procs": procs}
    return {"seg3_len": len(seg3), "modules": modules,
            "desc_owner": desc_owner, "proc_records": proc_recs,
            "ext_records": ext_recs, "md_records": md_words,
            "desc_segment_count": len(desc_segs)}


'''
pat = re.compile(r'def _vb23_scan_seg3_records\(.*?return \{"seg3_len".*?\n\n\n', re.S)
assert len(pat.findall(src)) == 1
src = pat.sub(lambda m: new_block, src, count=1)

# indirect map: md chain 統一 id
old = '''    seg3 = ne.segment_bytes(ne.segments[2])
    # v31A: 鏈首由全域描述子（seg3+136）w15 指向，多數為 72，'''
new = '''    seg3 = ne.segment_bytes(ne.segments[2])
    _md_words = seg3info.get("md_records") or {}
    # v31A: 鏈首由全域描述子（seg3+136）w15 指向，多數為 72，'''
assert src.count(old) == 1; src = src.replace(old, new)

old = '''    chain, seen_md = [], set()
    while md != 0xFFFF and md not in seen_md and md + 64 <= len(seg3):
        seen_md.add(md)
        w = list(struct.unpack_from("<32H", seg3, md))'''
new = '''    chain, seen_md = [], set()
    while md != 0xFFFF and md not in seen_md:
        # v41C: md 為統一描述子 id, 溢出段模組描述子由
        # md_records 查 (w15 跨段續鏈, 如 WINGEN 56288->2922);
        # 單段時 md_records 同 seg3 掃描結果。
        if md in _md_words:
            w = list(_md_words[md])
        elif md + 64 <= len(seg3):
            w = list(struct.unpack_from("<32H", seg3, md))
        else:
            break
        seen_md.add(md)'''
assert src.count(old) == 1; src = src.replace(old, new)
open('vb1_decoder.py', 'w', encoding='utf-8').write(src)
print('ok')
