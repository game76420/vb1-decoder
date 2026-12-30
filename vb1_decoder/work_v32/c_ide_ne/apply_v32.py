#!/usr/bin/env python3
"""v32-C 套用腳本：對 vb1_decoder.py 副本做兩處修正（冪等檢查）。"""
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "vb1_decoder.py"
t = open(p, encoding="utf-8").read()

# 1) 字串型屬性名 + 整數值：不具名匯出（比照圖片名+整數既有規則）。
#    證據：172 支匯出稽核 Caption=0 共 4 例（Vegas StatusBar VBX
#    推定名）；Caption/Text/Tag/LinkTopic/FontName 在 FRM 規格為
#    字串型，整數值具名匯出 IDE 型別不符；原始值註解保留。
old = '''        # List/ItemData 清單值 -> FRX 記錄'''
new = '''        # 字串型名稱但值為整數（sentinel/推定名可能有誤）：
        # 不具名匯出，避免 IDE 把整數當字串屬性設定；原始值
        # 註解保留（第三十二輪 C，Vegas StatusBar Caption=0
        # 4 例證據；比照上方圖片名+整數規則）。
        if isinstance(val, int) and name in (
                "Caption", "Text", "Tag", "LinkTopic", "FontName"):
            stats.exported_comment += 1
            lines.append(f"' [unresolved] prop_{pid} ({name})"
                         f" = {val!r} (string-like name, integer"
                         " value preserved)")
            if name == "Caption":
                caption_done = True
            continue
        # List/ItemData 清單值 -> FRX 記錄'''
assert t.count(old) == 1 and "string-like name" not in t
t = t.replace(old, new)

# 2) winlite_layout 每 segment 串流統計（熵/相異 byte/零比例）：
#    v32-C 假設檢驗證據欄位（seg3 小 byte 偏斜與純 LZ token
#    一致、週期 XOR/add keystream 假設否證，見 report）。
old2 = '''        segs.append({
            "index": seg["index"], "offset": seg["offset"],'''
new2 = '''        _stream = data[seg["offset"]:seg["offset"] + reloc[0]] \\
            if reloc else b""
        _stats = None
        if _stream:
            _cnt = {}
            for _b in _stream:
                _cnt[_b] = _cnt.get(_b, 0) + 1
            _n = len(_stream)
            _stats = {
                "bytes": _n,
                "entropy_bits": round(
                    -sum(c / _n * __import__("math").log2(c / _n)
                         for c in _cnt.values()), 3),
                "distinct_bytes": len(_cnt),
                "zero_frac": round(_cnt.get(0, 0) / _n, 4)}
        segs.append({
            "stream_stats": _stats,
            "index": seg["index"], "offset": seg["offset"],'''
assert t.count(old2) == 1 and "stream_stats" not in t
t = t.replace(old2, new2)
open(p, "w", encoding="utf-8").write(t)
print("applied v32-C to", p)
