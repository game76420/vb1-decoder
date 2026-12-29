#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v26 C 探針：VBX MODEL/PROPINFO 靜態 dump（不執行 VBX）。
MODEL: [defname_ptr][class_ptr][parent_ptr][pprops_ptr][pevents_ptr]
pprops u16 陣列 0 結尾，負值=共通代碼，正值=PROPINFO 指標。
PROPINFO 原始 20 bytes 全 dump，判讀 +8 預設欄。"""
import os, re, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_decoder as D  # noqa: E402
COMMON = {-1: "Name", -2: "Index", -4: "BackColor", -5: "ForeColor",
          -10: "Enabled", -11: "Visible", -13: "Caption",
          -14: "FontName", -15: "FontBold", -16: "FontItalic",
          -17: "FontStrikethru", -18: "FontUnderline",
          -19: "FontSize", -20: "TabIndex", -29: "BorderStyle"}

def strings_in(d):
    return {m.start(): m.group().decode("latin1")
            for m in re.finditer(rb"[\x20-\x7e]{2,}", d)}

def models(path):
    ne = D.NEFile(open(path, "rb").read())
    d = ne.segment_bytes(ne.segments[ne.autodata - 1])
    strings = strings_in(d)
    out = {}
    for off in range(0, len(d) - 10, 2):
        defn, cls_p, parent_p, pp, pe = struct.unpack_from("<5H", d, off)
        cls = strings.get(cls_p)
        if not cls or not re.fullmatch(r"[A-Za-z][\w]*", cls):
            continue
        if defn and defn not in strings:
            continue
        if not (0 < pp < len(d) - 4):
            continue
        props, ok = [], True
        for k in range(160):
            v = struct.unpack_from("<H", d, pp + 2 * k)[0]
            if v == 0:
                break
            if v >= 0xFF00:
                props.append((k, COMMON.get(v - 0x10000,
                                            f"common{v-0x10000}"), None))
            elif v + 2 <= len(d):
                np_ = struct.unpack_from("<H", d, v)[0]
                name = strings.get(np_)
                if not name or not re.fullmatch(r"\(?[A-Za-z][\w ]*\)?",
                                                name):
                    ok = False
                    break
                props.append((k, name, v))
            else:
                ok = False
                break
        if ok and len(props) >= 4:
            if cls not in out or len(props) > len(out[cls]["props"]):
                out[cls] = {"defname": strings.get(defn),
                            "parent": strings.get(parent_p),
                            "props": props, "data": d, "strings": strings}
    return out

for rel in sys.argv[1:]:
    print("==", rel)
    for cls, m in sorted(models(os.path.join(ROOT, rel)).items()):
        print(f" {cls} defname={m['defname']!r} parent={m['parent']!r} "
              f"nprops={len(m['props'])}")
        for pid, name, ptr in m["props"]:
            if ptr is None:
                print(f"   {pid:2d} {name} (common)")
            else:
                raw = m["data"][ptr:ptr + 20]
                words = struct.unpack("<10H", raw)
                dflt = struct.unpack("<i", raw[8:12])[0]
                print(f"   {pid:2d} {name} @{ptr:#x} "
                      f"words={[hex(w) for w in words]} "
                      f"+8default={dflt} ({dflt:#x})")
