#!/usr/bin/env python3
"""v27-C 第三批：新盲 21 支擴大往返發現的兩類偏差修正。
1) MAK VBX 行含垃圾前綴（#GGRID.VBX/.%GCMDIALOG.VBX，RCDATA
   清單偏移重複項）：非法檔名行不寫入 MAK（真 VBX 或已另列、
   或由類別對映推定補行），計數揭露。
2) 偽 Basic 字串字面值含控制位元組（FONTMAN ^A/^Z）：改寫為
   Chr$(n) 串接，FRM/BAS 不再含控制字元。"""
import os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vb1_decoder.py")
src = open(P, encoding="utf-8").read(); orig = src
def rep(old, new, n=1):
    global src
    c = src.count(old)
    assert c == n, f"count {c} != {n} for {old[:80]!r}"
    src = src.replace(old, new)

rep('''        self.forms = 0''',
    '''        self.vbx_invalid_dropped = 0  # v27-C 非法 VBX 檔名行丟棄數
        self.forms = 0''')

rep('''    for f in original_files:
        base_f = os.path.basename(str(f)).upper()
        if base_f.endswith(".VBX") and base_f not in vbx_files:
            vbx_files.append(base_f)''',
    '''    for f in original_files:
        base_f = os.path.basename(str(f)).upper()
        if base_f.endswith(".VBX") and base_f not in vbx_files:
            # 第二十七輪 C：垃圾前綴項（#GGRID.VBX 等清單偏移
            # 重複）不是合法檔名，寫入 MAK 只會讓 IDE 找不到
            # 檔案；丟棄並計數，真 VBX 由另列項/類別推定涵蓋。
            if re.fullmatch(r"[A-Z0-9_][A-Z0-9_ -]*\\.VBX", base_f):
                vbx_files.append(base_f)
            else:
                stats.vbx_invalid_dropped += 1''')

rep('''def _exp_code_lines(module, stats, declares_first=True):''',
    '''def _exp_sanitize_code_line(line):
    """偽 Basic 行控制位元組處理（v27-C）：字串字面值內的
    控制字元改 Chr$(n) 串接（語意保留），字串外改空白；
    tab 保留。FRM/BAS 為文字檔，控制位元組會破壞載入。"""
    if not any(ord(c) < 32 and c != "\\t" or ord(c) == 127
               for c in line):
        return line
    out = []
    in_str = False
    i = 0
    while i < len(line):
        c = line[i]
        if c == '"':
            if in_str and i + 1 < len(line) and line[i + 1] == '"':
                out.append('""')
                i += 2
                continue
            in_str = not in_str
            out.append(c)
        elif (ord(c) < 32 and c != "\\t") or ord(c) == 127:
            if in_str:
                out.append('" & Chr$(%d) & "' % ord(c))
            else:
                out.append(" ")
        else:
            out.append(c)
        i += 1
    return "".join(out)


def _exp_code_lines(module, stats, declares_first=True):''')

rep('''        lines.append("")
        stats.procs_exported += 1
    return lines''',
    '''        lines.append("")
        stats.procs_exported += 1
    return [_exp_sanitize_code_line(ln) for ln in lines]''')

open(P, "w", encoding="utf-8").write(src)
print("edits3 ok, delta", len(src) - len(orig))
