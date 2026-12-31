#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v37D probe13: 長尾 VBX PROPINFO 型別/預設 dump (靜態)。"""
import os, re, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_decoder as D
COMMON = {-1: "Name", -2: "Index", -3: "hWnd", -4: "BackColor",
          -5: "ForeColor", -6: "Left", -7: "Top", -8: "Width",
          -9: "Height", -10: "Enabled", -11: "Visible",
          -12: "MousePointer", -13: "Caption", -14: "FontName",
          -20: "TabIndex", -21: "Parent", -22: "DragMode",
          -23: "DragIcon", -26: "Tag", -29: "BorderStyle",
          -37: "Left37", -38: "Top38"}

def find_models(path):
    data = open(path, "rb").read(); ne = D.NEFile(data)
    d = ne.segment_bytes(ne.segments[ne.autodata - 1])
    strings = {m.start(): m.group().decode("latin1")
               for m in re.finditer(rb"[\x20-\x7e]{2,}", d)}
    def parse_pprops(pp):
        if not (0 < pp < len(d) - 4):
            return None
        out = []
        for k in range(160):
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

FILES = [
    "work_v16/blind_vb2/samples/WINWAL_ZIP/extracted/MHIN200.VBX",
    "work_v16/blind_vb2/samples/VES10_ZIP/extracted/MHGCAL.VBX",
    "work_v16/blind_vb3/samples/PSW30_ZIP/extracted/VBMSG.VBX",
    "work_v15/blind/samples/QDLR207_ZIP/extracted/GS.VBX",
    "work_v15/blind/samples/QDLR207_ZIP/extracted/GSV.VBX",
]
WANT = {"MhInput", "Mh3dCalendar", "VBMsg", "VideoSoftIndexTab",
        "vsPrinter", "vsInForm"}
for rel in FILES:
    d, strings, models = find_models(os.path.join(ROOT, rel))
    print("\n==", rel, [m["class"] for m in models])
    for m in models:
        if m["class"] not in WANT:
            continue
        print(f"-- {m['class']} parent={m['parent']} nprops={len(m['props'])}")
        for pid, name, ptr in m["props"]:
            if ptr is None:
                print(f"  {pid:3d} {name:20s} common")
            else:
                words = struct.unpack_from("<8H", d, ptr)
                print(f"  {pid:3d} {name:20s} type={words[1] & 0xff} "
                      f"flags={words[1] >> 8:#04x} w2={words[2]:#06x} "
                      f"idx={words[3]} default={words[4] | (words[5] << 16):#010x}")
