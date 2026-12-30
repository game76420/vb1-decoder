#!/usr/bin/env python3
"""v28-C 副本套用 2：匯出文字編碼 cp950 混合 + Shrinker/WinLite
unpack 明標 raise（修靜默 stored 假解包）。"""
import io, sys
path = sys.argv[1] if len(sys.argv) > 1 else "vb1_decoder.py"
src = io.open(path, encoding="utf-8").read()

HELPERS = '''
# 第二十八輪 C：匯出文字編碼。舊版 FRM latin1 replace 使偽 Basic
# 中文註解全降為 '?'（67 支語料 17,606 行 '????'），BAS UTF-8
# 進原生 ANSI IDE 亂碼。改 cp950（繁中 ANSI）混合編碼：中文/
# 全形以 cp950 寫出（zh-TW IDE 可讀），原字串 latin1 位元組
# （U+0080-U+00FF）以單 byte 原樣保留，cp950 無法表示者降
# '?' 並計數。IDE 實開未測；非繁中 ANSI 環境中文註解仍可能
# 亂碼（結構 ASCII 不受影響），明標於復原報告。

def _exp_encode_text(text):
    """回 (bytes, replaced_count)。"""
    out = bytearray()
    replaced = 0
    for ch in text:
        o = ord(ch)
        if o < 256:
            out.append(o)
        else:
            try:
                out += ch.encode("cp950")
            except UnicodeEncodeError:
                out.append(0x3F)
                replaced += 1
    return bytes(out), replaced


def _exp_decode_text(data):
    """_exp_encode_text 的容錯回讀：cp950 雙 byte 優先，
    無法組成 cp950 的高位 byte 以 latin1 字元保留。"""
    out = []
    i = 0
    while i < len(data):
        b = data[i]
        if b < 128:
            out.append(chr(b))
            i += 1
            continue
        if i + 1 < len(data):
            try:
                ch = data[i:i + 2].decode("cp950")
                if ord(ch) > 255:
                    out.append(ch)
                    i += 2
                    continue
            except UnicodeDecodeError:
                pass
        out.append(chr(b))
        i += 1
    return "".join(out)


'''

anchor = "\ndef export_project(exe_path, report, out_dir):"
assert src.count(anchor) == 1
src = src.replace(anchor, "\n" + HELPERS + "def export_project(exe_path, report, out_dir):")

# FRM 寫出（專案匯出 + 散裝 FRM 共 2 處相同型式）
old = '''            fh.write(text.replace("\\n", "\\r\\n")
                     .encode("latin1", "replace"))'''
new = '''            fh.write(_exp_encode_text(
                text.replace("\\n", "\\r\\n"))[0])'''
assert src.count(old) == 1, src.count(old)
src = src.replace(old, new)
old = '''        fh.write(text.replace("\\n", "\\r\\n")
                 .encode("latin1", "replace"))'''
new = '''        fh.write(_exp_encode_text(
            text.replace("\\n", "\\r\\n"))[0])'''
assert src.count(old) == 1, src.count(old)
src = src.replace(old, new)

# BAS 寫出（2 處 utf-8）
old = '''            fh.write(("\\r\\n".join(lines) + "\\r\\n")
                     .encode("utf-8"))'''
new = '''            fh.write(_exp_encode_text(
                "\\r\\n".join(lines) + "\\r\\n")[0])'''
assert src.count(old) == 2, src.count(old)
src = src.replace(old, new)

# 往返回讀解碼（BAS/FRM）
src = src.replace(
    '_bt = open(_bp, "rb").read().decode("latin1")',
    '_bt = _exp_decode_text(open(_bp, "rb").read())')
src = src.replace(
    'ftext = open(path, "rb").read().decode("latin1")',
    'ftext = _exp_decode_text(open(path, "rb").read())')

# 復原報告編碼說明
old = '''        "- FRM/MAK/VBP 以 latin1 寫出以保留原字串位元組，FRM 內偽"
        " Basic 中文註解因此降為 '?'；BAS 為 UTF-8（含中文註解），"
        "進 IDE 前可能需轉 ANSI。",'''
new = '''        "- 第二十八輪 C：FRM/BAS 以 cp950（繁中 ANSI）混合編碼"
        "寫出，中文註解在繁中 IDE 可讀、原字串 latin1 位元組原樣"
        "保留；MAK/VBP 為 ASCII。非繁中 ANSI 環境中文註解可能"
        "亂碼（結構不受影響）；IDE 實開未測。",'''
assert src.count(old) == 1
src = src.replace(old, new)

# Shrinker/WinLite 等僅偵測 packer：unpack_ne_packed 明標 raise，
# 不得走通用 stored 路徑靜默假解包（v27 行為，SHRINK16 實證）
old = '''    if det and det["name"] == "PKLite NE":
        return unpack_pklite_ne(data)'''
new = '''    if det and det["name"] == "PKLite NE":
        return unpack_pklite_ne(data)
    if det and not det.get("unpackable"):
        raise ValueError(f"{det['name']} segment 格式未解，"
                         "僅偵測未解包（明標）")'''
assert src.count(old) == 1
src = src.replace(old, new)

io.open(path, "w", encoding="utf-8").write(src)
print("patched2", path)
