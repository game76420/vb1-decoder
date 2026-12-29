#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v26 C 探針：runtime 描述子段類別屬性陣列普查（不執行）。
描述子條目 [name_ptr][type][f3][f4]([default i32] 若 f3&0x8000
且非 font 群 0x9000)。類別陣列=u16 條目指標序列，負值=共通代碼
或特殊槽。掃描長>=8 且多數指標指向合法條目的陣列並 dump 名稱。"""
import os, re, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_decoder as D  # noqa: E402

def entry_name(d, off, strings):
    if off + 8 > len(d):
        return None
    name_p, typ, f3, f4 = struct.unpack_from("<HHHH", d, off)
    nm = strings.get(name_p)
    if not nm or not re.fullmatch(r"[A-Za-z][\w]*", nm):
        return None
    if typ & 0xFF == 0 or typ >> 8 == 0:
        return None
    return nm, typ, f3, f4

for label, rel in (("VB1", "work_v3/orig/vbrun100.dll"),
                   ("VB2", "work_v6/runtime/VBRUN200.DLL"),
                   ("VB3", "work_v6/runtime/VBRUN300.DLL")):
    ne = D.NEFile(open(os.path.join(ROOT, rel), "rb").read())
    # 描述子段 = 含 FontName 字串的段
    seg = None
    for s in ne.segments:
        data = ne.segment_bytes(s)
        if b"FontName\x00" in data and b"BorderStyle\x00" in data:
            seg, d = s, data
            break
    strings = {m.start(): m.group().decode("latin1")
               for m in re.finditer(rb"[\x20-\x7e]{2,}", d)}
    print(f"== {label} seg{seg['index']} len={len(d)}")
    # 條目集合：所有被 u16 指標指向且合法的位置
    arrays = []
    for off in range(0, len(d) - 16, 2):
        names, vals = [], []
        for k in range(80):
            v = struct.unpack_from("<H", d, off + 2 * k)[0]
            if v == 0:
                break
            e = entry_name(d, v, strings)
            if e:
                names.append(e[0]); vals.append(v)
            elif v >= 0xFF00:
                names.append(f"common{v-0x10000}"); vals.append(v)
            else:
                names = []
                break
        if len(names) >= 10 and "Caption" in names:
            arrays.append((off, names))
    # 去重：保留最長且不被其他陣列包含者
    arrays.sort(key=lambda x: -len(x[1]))
    kept = []
    for off, names in arrays:
        if any(off >= ko and off < ko + 2 * len(kn) for ko, kn in kept):
            continue
        kept.append((off, names))
    for off, names in sorted(kept):
        print(f" array@{off:#x} n={len(names)}: {' '.join(names)}")
