#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D probe1: 剩餘 parse_fail/幾何推定 VBX 的 MODEL+PROPINFO 靜態 dump。
樣本/VBX 只靜態分析絕不執行。"""
import os, re, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_decoder as D
COMMON = {-1: "Name", -2: "Index", -3: "hWnd", -4: "BackColor",
          -5: "ForeColor", -6: "Left", -7: "Top", -8: "Width",
          -9: "Height", -10: "Enabled", -11: "Visible",
          -12: "MousePointer", -13: "Caption", -14: "FontName",
          -15: "FontBold", -16: "FontItalic", -17: "FontStrikethru",
          -18: "FontUnderline", -19: "FontSize", -20: "TabIndex",
          -21: "Parent", -22: "DragMode", -23: "DragIcon",
          -26: "Tag", -29: "BorderStyle", -32: "HelpContextID"}

def find_models(path):
    data = open(path, "rb").read(); ne = D.NEFile(data)
    d = ne.segment_bytes(ne.segments[ne.autodata - 1])
    strings = {m.start(): m.group().decode("latin1")
               for m in re.finditer(rb"[\x20-\x7e]{2,}", d)}
    def parse_pprops(pp):
        if not (0 < pp < len(d) - 4):
            return None
        out = []
        for k in range(200):
            if pp + 2 * k + 2 > len(d):
                return None
            v = struct.unpack_from("<H", d, pp + 2 * k)[0]
            if v == 0:
                return out if len(out) >= 4 else None
            if v >= 0xFF00:
                out.append((k, COMMON.get(v - 0x10000,
                                          "common%d" % (v - 0x10000)), None))
            elif v + 2 <= len(d):
                np = struct.unpack_from("<H", d, v)[0]
                name = strings.get(np)
                if not name or not re.fullmatch(r"\(?[A-Za-z][\w ]*\)?", name):
                    return None
                out.append((k, name, v))
            else:
                return None
        return None
    models = []
    for off in range(0, len(d) - 10, 2):
        defname_ptr, class_ptr, parent_ptr, pp, pe = \
            struct.unpack_from("<5H", d, off)
        cls = strings.get(class_ptr)
        if not cls or not re.fullmatch(r"[A-Za-z][\w]*", cls):
            continue
        if defname_ptr and defname_ptr not in strings:
            continue
        if parent_ptr and parent_ptr not in strings:
            continue
        props = parse_pprops(pp)
        if not props:
            continue
        models.append({"class": cls, "defname": strings.get(defname_ptr),
                       "parent": strings.get(parent_ptr), "props": props})
    best = {}
    for m in models:
        if m["class"] not in best or \
                len(m["props"]) > len(best[m["class"]]["props"]):
            best[m["class"]] = m
    return d, strings, list(best.values())

def dump(files, want):
    for rel in files:
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p):
            print("\n== MISSING", rel); continue
        try:
            d, strings, models = find_models(p)
        except Exception as e:
            print("\n==", rel, "ERR", repr(e)); continue
        print("\n==", rel, [m["class"] for m in models])
        for m in models:
            if want and m["class"] not in want:
                continue
            print(f"-- {m['class']} parent={m['parent']} nprops={len(m['props'])}")
            for pid, name, ptr in m["props"]:
                if ptr is None:
                    print(f"  {pid:3d} {name:20s} common")
                else:
                    words = struct.unpack_from("<8H", d, ptr)
                    print(f"  {pid:3d} {name:20s} type={words[1] & 0xff} flags={words[1] >> 8:#04x} w2={words[2]:#06x} idx={words[3]} default={words[4] | (words[5] << 16):#010x}")

FILES = [
    "work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTAT1.VBX",
    "work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTAT2.VBX",
    "work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTAT3.VBX",
    "work_v16/blind_vb2/samples/TYPEFAC2_ZIP/extracted/MHAD200.VBX",
    "work_v16/blind_vb2/samples/VES10_ZIP/extracted/VBASCROL.VBX",
    "work_v15/blind/samples/QDLR207_ZIP/extracted/QPRO200.DLL",
    "work_v15/blind/samples/QDLR207_ZIP/extracted/GS.VBX",
    "work_v15/blind/samples/QDLR207_ZIP/extracted/GSV.VBX",
    "work_v16/blind_vb3/samples/PSW30_ZIP/extracted/VBMSG.VBX",
]
WANT = {"MhSpread", "MHChart", "MhTool", "MhInput", "VBAScroll",
        "VideoSoftAwk", "CurTimeCtl", "vsInForm", "vsPrinter", "VBMsg",
        "CommonDialog"}
if __name__ == "__main__":
    dump(FILES, WANT)
