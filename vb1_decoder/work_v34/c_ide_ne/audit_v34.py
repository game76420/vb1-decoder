#!/usr/bin/env python3
"""v34-C 稽核：214 支 v33 匯出逐欄統計，找新 strict 檢查候選。
只讀匯出文字，不執行樣本。"""
import collections, os, re, sys
from multiprocessing import Pool

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__),
                                    "..", "..", "work_v33", "c_ide_ne",
                                    "exports_v33"))
BOOL_PROPS = ("Visible", "Enabled", "Default", "Cancel", "AutoSize",
              "MultiLine", "Stretch", "ControlBox", "MinButton",
              "MaxButton", "ClipControls", "TabStop", "Checked",
              "WindowList", "NegotiatePosition", "Locked", "Sorted",
              "WordWrap", "IntegralHeight", "DragMode")
FONT_ORDER = ["Name", "Size", "Charset", "Weight", "Underline",
              "Italic", "Strikethrough"]


def decode(data):
    out = []
    i = 0
    while i < len(data):
        b = data[i]
        if b < 128:
            out.append(chr(b)); i += 1; continue
        if i + 1 < len(data):
            try:
                ch = data[i:i + 2].decode("cp950")
                if ord(ch) > 255:
                    out.append(ch); i += 2; continue
            except UnicodeDecodeError:
                pass
        out.append(chr(b)); i += 1
    return "".join(out)


def strings_closed(line):
    """VB 字串字面值在行內閉合（註解 ' 後不計，字串內 '' 跳脫）。"""
    in_str = False
    i = 0
    while i < len(line):
        c = line[i]
        if in_str:
            if c == '"':
                if line[i + 1:i + 2] == '"':
                    i += 2; continue
                in_str = False
        elif c == '"':
            in_str = True
        elif c == "'":
            break
        i += 1
    return not in_str


def one(d):
    c = collections.Counter()
    bad = collections.defaultdict(list)
    p = os.path.join(ROOT, d)
    for f in sorted(os.listdir(p)):
        ext = f.rsplit(".", 1)[-1].lower()
        if ext not in ("frm", "bas", "mak", "vbp"):
            continue
        text = decode(open(os.path.join(p, f), "rb").read())
        lines = text.split("\r\n")
        if ext in ("frm", "bas"):
            for ln in lines:
                if '"' in ln:
                    c["code_str_lines"] += 1
                    if not strings_closed(ln):
                        c["code_str_unclosed"] += 1
                        bad["unclosed"].append(f"{d}/{f}: {ln[:90]!r}")
        if ext == "frm":
            # Font 區塊欄位序
            for m in re.finditer(
                    r"BeginProperty Font[^\n]*\n(.*?)\n\s*EndProperty",
                    text, re.S):
                fields = re.findall(r"(?m)^\s*(\w+)\s*=", m.group(1))
                c["font_blocks"] += 1
                if fields == FONT_ORDER:
                    c["font_order_designer"] += 1
                else:
                    bad["font_order"].append(f"{d}/{f}: {fields}")
            # FRX 參照 offset 單調
            offs = [int(x, 16) for x in
                    re.findall(r'\.frx":([0-9A-Fa-f]+)', text, re.I)]
            offs += [int(x, 16) for x in
                     re.findall(r'\.FRX:([0-9A-Fa-f]+)', text)]
            if offs:
                c["frx_ref_files"] += 1
                if offs == sorted(offs):
                    c["frx_offset_monotonic"] += 1
                else:
                    bad["frx_mono"].append(f"{d}/{f}")
            for ln in lines:
                s = ln.strip()
                m = re.match(r"(Index|TabIndex)\s*=\s*(.*)$", s)
                if m:
                    c[f"{m.group(1)}_total"] += 1
                    v = m.group(2).split("'")[0].strip()
                    if re.fullmatch(r"-?\d+", v):
                        c[f"{m.group(1)}_int"] += 1
                    else:
                        bad[m.group(1)].append(f"{d}/{f}: {s[:70]}")
                m = re.match(r"(" + "|".join(BOOL_PROPS) +
                             r")\s*=\s*(.*)$", s)
                if m:
                    v = m.group(2).split("'")[0].strip()
                    c[f"bool_{m.group(1)}"] += 1
                    if v in ("-1", "0"):
                        c[f"bool_{m.group(1)}_ok"] += 1
                    else:
                        bad["bool"].append(f"{d}/{f}: {s[:70]}")
                m = re.match(r"Attribute\s+(\w+)\s*=\s*(.*)$", s)
                if m:
                    c[f"attr_{m.group(1)}"] += 1
                    c[f"attrval_{m.group(1)}={m.group(2).strip()}"] += 1
        if ext == "vbp":
            for ln in lines:
                m = re.match(r"(\w+(?:\(tm\))?)=(.*)$", ln.strip())
                if not m:
                    continue
                k, v = m.group(1), m.group(2)
                c[f"vbp_{k}"] += 1
                if v.startswith('"') and v.endswith('"'):
                    c[f"vbp_{k}_quoted"] += 1
                elif re.fullmatch(r"-?\d+", v):
                    c[f"vbp_{k}_int"] += 1
                else:
                    c[f"vbp_{k}_other"] += 1
                    bad["vbp"].append(f"{d}/{f}: {ln[:80]}")
        if ext == "mak":
            for ln in lines:
                m = re.match(r"(Title|ExeName|IconForm)=(.*)$",
                             ln.strip())
                if m:
                    c[f"mak_{m.group(1)}"] += 1
                    if m.group(2).startswith('"') and \
                            m.group(2).endswith('"'):
                        c[f"mak_{m.group(1)}_quoted"] += 1
                    else:
                        bad["mak"].append(f"{d}/{f}: {ln[:80]}")
    return c, dict(bad)


if __name__ == "__main__":
    dirs = sorted(os.listdir(ROOT))
    with Pool(4) as pool:
        res = pool.map(one, dirs)
    tot = collections.Counter()
    bad = collections.defaultdict(list)
    for c, b in res:
        tot.update(c)
        for k, v in b.items():
            bad[k].extend(v)
    for k in sorted(tot):
        print(k, tot[k])
    print("=== bad samples ===")
    for k in sorted(bad):
        print(k, len(bad[k]))
        for x in bad[k][:8]:
            print("  ", x)
