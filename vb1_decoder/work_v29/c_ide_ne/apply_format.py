#!/usr/bin/env python3
"""v29-C 匯出格式偏差修正（只改同目錄副本）。
1. 負尺寸（Width/Height/ScaleWidth/ScaleHeight<0）：原串流證據值
   （PDHPRO97 picMask Width=-1）改註解行保留值，設計屬性不輸出
   無效尺寸（IDE 載入容忍度未實測，格式層級修復）。
2. 程式碼長行 >1000 字元：以 VB 續行 " _" 在字串外運算子處折行
   （tri-yach YachtHlp.FRM 單行 1127 byte 超 VB 1023 上限）；
   無運算子可折時拆字串字面值以 & 串接。語意不變。"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "vb1_decoder.py")
s = open(P, encoding="utf-8").read()

old = """    def _emit(name, line):
        if name in emitted:"""
new = """    def _emit(name, line):
        # 第二十九輪 C：負尺寸為原串流證據值（PDHPRO97
        # picMask Width=-1），設計屬性輸出無效尺寸恐礙 IDE
        # 載入；改註解保留值（格式層級，IDE 未實測）。
        if name in ("Width", "Height", "ScaleWidth",
                    "ScaleHeight"):
            _m = re.match(r"(\\w+) = (-[\\d.]+)(.*)$", line)
            if _m and float(_m.group(2)) < 0:
                if name in emitted:
                    return False
                emitted[name] = line
                stats.exported_comment += 1
                lines.append(f"' [invalid-size] {line} (negative "
                             "size in original stream; commented "
                             "for IDE load, value preserved)")
                return True
        if name in emitted:"""
assert s.count(old) == 1
s = s.replace(old, new)

helper = '''

def _exp_wrap_code_line(line, limit=1000):
    """VB 程式碼長行折行（第二十九輪 C）：>limit 字元以續行
    " _" 折在字串外運算子（& + , (）處；無可折點時拆字串
    字面值。VB 單行上限 1023 byte（公開文件），tri-yach
    匯出曾達 1127 byte。回行清單。"""
    if len(line) <= limit:
        return [line]
    # 找字串外、limit 內最靠右的折點
    in_str = False
    cut = None
    i = 0
    while i < min(len(line), limit):
        c = line[i]
        if c == '"':
            if in_str and i + 1 < len(line) and line[i + 1] == '"':
                i += 2
                continue
            in_str = not in_str
        elif not in_str and line.startswith((" & ", " + ", ", "), i):
            cut = i + 3
        i += 1
    if cut and cut > 40:
        head, tail = line[:cut].rstrip(), line[cut:]
        return [head + " _"] + _exp_wrap_code_line(
            "    " + tail, limit)
    # 拆字串字面值：limit 內找字串內位置
    in_str = False
    i = 0
    pos = None
    while i < min(len(line), limit - 10):
        c = line[i]
        if c == '"':
            if in_str and i + 1 < len(line) and line[i + 1] == '"':
                i += 2
                continue
            in_str = not in_str
        elif in_str:
            pos = i
        i += 1
    if pos and pos > 40:
        head = line[:pos] + '" & _'
        tail = '    "' + line[pos:]
        return [head] + _exp_wrap_code_line(tail, limit)
    return [line]  # 無可折點：原樣保留（strict 會抓，明標）
'''
anchor = "\n\ndef _exp_code_lines(module, stats, declares_first=True):"
assert s.count(anchor) == 1
s = s.replace(anchor, helper + anchor)

old = '    return [_exp_sanitize_code_line(ln) for ln in lines]'
new = """    out = []
    for ln in lines:
        out.extend(_exp_wrap_code_line(
            _exp_sanitize_code_line(ln)))
    return out"""
assert s.count(old) == 1
s = s.replace(old, new)
open(P, "w", encoding="utf-8").write(s)
print("ok")

# 往返檢查器識別續行（v29-C 折行產出 " & _"）
s2 = open(P, encoding="utf-8").read()
old = """                    chk("frm_string_value_format", _closed and (
                        not _rest or _rest.startswith("'")
                        or _rest.startswith(":")))"""
new = """                    chk("frm_string_value_format", _closed and (
                        not _rest or _rest.startswith("'")
                        or _rest.startswith(":")
                        or _rest in ("& _", "_")))"""
assert s2.count(old) == 1
s2 = s2.replace(old, new)
open(P, "w", encoding="utf-8").write(s2)
print("ok2")
