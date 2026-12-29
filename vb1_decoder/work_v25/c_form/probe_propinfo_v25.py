#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v25 C: VBX PROPINFO 原始欄位探針（靜態，不執行 VBX）。
MODEL pprops 正值=PROPINFO 指標（首字=name 指標）。dump 每 prop
PROPINFO 前 16 bytes，找預設值欄位（Caption/BackColor/BorderStyle/
Alignment/BevelOuter 等）。"""
import os, re, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_decoder as D

COMMON = {-1:"Name",-2:"Index",-3:"hWnd?",-4:"BackColor",-5:"ForeColor",
 -10:"Enabled",-11:"Visible",-13:"Caption",-14:"FontName",-15:"FontBold",
 -16:"FontItalic",-17:"FontStrikethru",-18:"FontUnderline",-19:"FontSize",
 -20:"TabIndex",-21:"Parent",-22:"DragMode",-23:"DragIcon",-26:"Tag",
 -29:"BorderStyle?"}

def strings_in(d):
    out = {}
    for m in re.finditer(rb"[\x20-\x7e]{2,}", d):
        out[m.start()] = m.group().decode("latin1")
    return out

def parse_pprops(d, pp, strings):
    if not (0 < pp < len(d) - 4): return None
    out = []
    for k in range(160):
        if pp + 2*k + 2 > len(d): return None
        v = struct.unpack_from("<H", d, pp + 2*k)[0]
        if v == 0:
            return out if len(out) >= 4 else None
        if v >= 0xFF00:
            code = v - 0x10000
            if code < -80: return None
            out.append((k, COMMON.get(code, "common%d" % code), None))
        elif v + 2 <= len(d):
            np = struct.unpack_from("<H", d, v)[0]
            name = strings.get(np)
            if not name or not re.fullmatch(r"\(?[A-Za-z][\w ]*\)?", name):
                return None
            out.append((k, name, v))
        else:
            return None
    return None

def find_models(path):
    data = open(path, "rb").read()
    ne = D.NEFile(data)
    d = ne.segment_bytes(ne.segments[ne.autodata - 1])
    strings = strings_in(d)
    models = []
    for off in range(0, len(d) - 10, 2):
        defname_ptr, class_ptr, parent_ptr, pp, pe = struct.unpack_from("<5H", d, off)
        cls = strings.get(class_ptr)
        if not cls or not re.fullmatch(r"[A-Za-z][\w]*", cls): continue
        if defname_ptr and defname_ptr not in strings: continue
        if parent_ptr and parent_ptr not in strings: continue
        props = parse_pprops(d, pp, strings)
        if not props: continue
        models.append({"class": cls, "defname": strings.get(defname_ptr),
                       "props": props, "model_off": off})
    best = {}
    for m in models:
        if m["class"] not in best or len(m["props"]) > len(best[m["class"]]["props"]):
            best[m["class"]] = m
    return d, strings, list(best.values())

FILES = ["work_v6/samples/vb2/four-seasons/THREED.VBX",
         "work_v6/samples/vb2/neural-ned/GRID.VBX",
         "work_v13/blind/samples/KBDOCK_ZIP/extracted/3DLABEL.VBX"]
for rel in FILES:
    path = os.path.join(ROOT, rel)
    if not os.path.isfile(path):
        print("missing", rel); continue
    d, strings, models = find_models(path)
    print(f"\n== {rel} autodata len={len(d)} models={[m['class'] for m in models]}")
    for m in models:
        print(f"-- {m['class']} defname={m['defname']!r} nprops={len(m['props'])}")
        for pid, name, ptr in m["props"]:
            if ptr is None:
                print(f"  {pid:3d} {name:16s} common")
            else:
                raw = d[ptr:ptr+16]
                words = struct.unpack_from("<8H", d, ptr)
                # 第3字起可能是 enum 字串表指標/預設
                extra = ""
                for wi in range(2, 6):
                    s = strings.get(words[wi])
                    if s: extra += f" w{wi}->str {s!r}"
                print(f"  {pid:3d} {name:16s} @{ptr:#06x} raw={raw.hex(' ')} "
                      f"words={[hex(w) for w in words]}{extra}")
