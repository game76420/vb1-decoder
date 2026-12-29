#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v25 C: 候選 VBX MODEL 代碼普查（靜態，不執行 VBX）。
每 prop: common 代碼或 custom PROPINFO（+8 default i32、+12 enum ptr、
+14 enum count-1）。關注 BackColor/ForeColor/Caption/FontName/
BorderStyle/Bevel*/Outline/Alignment/BorderState。"""
import os, re, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_decoder as D
COMMON = {-1:"Name",-2:"Index",-3:"hWnd",-4:"BackColor",-5:"ForeColor",
 -6:"Left",-7:"Top",-8:"Width",-9:"Height",-10:"Enabled",-11:"Visible",
 -12:"MousePointer",-13:"Caption",-14:"FontName",-15:"FontBold",
 -16:"FontItalic",-17:"FontStrikethru",-18:"FontUnderline",-19:"FontSize",
 -20:"TabIndex",-21:"Parent",-22:"DragMode",-23:"DragIcon",-25:"TabStop",
 -26:"Tag",-29:"BorderStyle?"}
WANT = {"BackColor","ForeColor","Caption","FontName","BorderStyle",
 "BevelOuter","BevelInner","BevelWidth","BorderWidth","Outline",
 "RoundedCorners","Alignment","BorderState","BorderThickness",
 "ShadowStyle","ShadowColor","Font3D","Value","Stretch","AutoSize","BorderStyle?"}
FILES = [
 "work_v6/samples/vb2/four-seasons/THREED.VBX",
 "work_v6/samples/vb2/neural-ned/GRID.VBX",
 "work_v13/blind/samples/KBDOCK_ZIP/extracted/3DLABEL.VBX",
 "work_v7/blind/benware/extracted/KIDGAMES/MHCD200.VBX",
 "work_v15/blind/samples/QDLR207_ZIP/extracted/GS.VBX",
 "work_v15/blind/samples/QDLR207_ZIP/extracted/GSV.VBX",
 "work_v16/blind_vb1/samples/WNRG11_ZIP/extracted/VBGP.VBX",
 "work_v15/blind/samples/GMW107_ZIP/extracted/SPIN.VBX",
 "work_v7/blind/slgolf10/extracted/MH3D200.VBX",
 "work_v16/blind_vb2/samples/ZIPIT21_ZIP/extracted/MHEN200.VBX",
 "work_v16/blind_vb2/samples/WINWAL_ZIP/extracted/MHCM200.VBX",
 "work_v16/blind_vb1/samples/win3_lotowin/extracted/KEYSTAT.VBX",
 "work_v16/blind_vb1/samples/go-figure/extracted/GAUGE.VBX",
 "work_v13/blind/samples/SL20_ZIP/extracted/HMETER.VBX",
 "work_v22/c_blind/samples/GroceryManager202/extracted/TOOLBUTN.VBX",
 "work_v6/samples/vb3/wintriv/GRAPH.VBX",
 "work_v15/blind/samples/EHI10_ZIP/extracted/MDICHILD.VBX",
 "work_v6/samples/vb2/double-match/MCI.VBX",
 "work_v16/blind_vb3/samples/FOTOLG10_ZIP/extracted/IMVB3.VBX",
 "work_v22/c_blind/samples/Solitaire09/extracted/MHGLBL.VBX",
 "work_v16/blind_vb2/samples/VES10_ZIP/extracted/SS3D2.VBX",
]
def strings_in(d):
    return {m.start(): m.group().decode("latin1")
            for m in re.finditer(rb"[\x20-\x7e]{2,}", d)}
def parse_pprops(d, pp, strings):
    if not (0 < pp < len(d) - 4): return None
    out = []
    for k in range(200):
        if pp + 2*k + 2 > len(d): return None
        v = struct.unpack_from("<H", d, pp + 2*k)[0]
        if v == 0:
            return out if len(out) >= 4 else None
        if v >= 0xFF00:
            code = v - 0x10000
            if code < -80: return None
            out.append((k, COMMON.get(code, "common%d" % code), code, None))
        elif v + 16 <= len(d):
            np = struct.unpack_from("<H", d, v)[0]
            name = strings.get(np)
            if not name or not re.fullmatch(r"\(?[A-Za-z][\w ]*\)?", name):
                return None
            out.append((k, name, None, v))
        else:
            return None
    return None
for rel in FILES:
    path = os.path.join(ROOT, rel)
    if not os.path.isfile(path):
        print("missing", rel); continue
    data = open(path, "rb").read()
    try:
        ne = D.NEFile(data)
        d = ne.segment_bytes(ne.segments[ne.autodata - 1])
    except Exception as e:
        print(rel, "NE fail", e); continue
    strings = strings_in(d)
    best = {}
    for off in range(0, len(d) - 10, 2):
        defname_ptr, class_ptr, parent_ptr, pp, pe = struct.unpack_from("<5H", d, off)
        cls = strings.get(class_ptr)
        if not cls or not re.fullmatch(r"[A-Za-z][\w]*", cls): continue
        if defname_ptr and defname_ptr not in strings: continue
        if parent_ptr and parent_ptr not in strings: continue
        props = parse_pprops(d, pp, strings)
        if not props: continue
        if cls not in best or len(props) > len(best[cls][1]):
            best[cls] = (strings.get(defname_ptr), props)
    print(f"\n== {rel}")
    for cls in sorted(best):
        defname, props = best[cls]
        print(f"-- {cls} defname={defname!r} nprops={len(props)}")
        for pid, name, code, ptr in props:
            if name not in WANT: continue
            if code is not None:
                print(f"   {pid:3d} {name:16s} common {code}")
            else:
                typ, f2, off_, default = struct.unpack_from("<HHHi", d[ptr+2:ptr+12]) \
                    if False else (struct.unpack_from("<H", d, ptr+2)[0],
                                   struct.unpack_from("<H", d, ptr+4)[0],
                                   struct.unpack_from("<H", d, ptr+6)[0],
                                   struct.unpack_from("<i", d, ptr+8)[0])
                enum_ptr, enum_n = struct.unpack_from("<HH", d, ptr+12)
                enums = []
                if enum_ptr and enum_n < 20:
                    for i in range(enum_n + 1):
                        sp = struct.unpack_from("<H", d, enum_ptr + 2*i)[0] \
                            if enum_ptr + 2*i + 2 <= len(d) else 0
                        enums.append(strings.get(sp, f"+{sp:#x}"))
                print(f"   {pid:3d} {name:16s} custom @{ptr:#06x} type={typ:#06x} "
                      f"f2={f2:#x} off={off_} default={default} "
                      f"({default & 0xffffffff:#010x}) enum={enums}")
