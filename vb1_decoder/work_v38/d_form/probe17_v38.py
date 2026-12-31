#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D probe17: bytearr/picarr 原型走鏈 MHChart/VBMsg/MhTool。"""
import os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_gui as gui
streams = {}
for line in open(os.path.join(HERE, "streams_v38.txt")):
    name, cls, idx, ln, hexs = line.split()
    streams.setdefault((name, cls), []).append(bytes.fromhex(hexs))

def walk(cls, s, types, picarr_pids=()):
    pos = 2 + s[1] if cls.startswith("VBX:") else 1
    props = {}
    while pos < len(s):
        if s[pos] == 0xFF and pos + 2 + 2 * s[pos + 1] == len(s):
            props["TAIL"] = s[pos + 1]
            return props, True, None
        ff = s[pos] == 0xFF
        pid = s[pos + 1] if ff else s[pos]
        pos += 2 if ff else 1
        typ = types.get(pid)
        if typ is None:
            return props, False, f"unknown {pid} @{pos} next={s[pos:pos+16].hex()}"
        try:
            if typ in ("u8", "bool"):
                val = s[pos]; pos += 1
            elif typ == "u16":
                val = struct.unpack_from("<H", s, pos)[0]; pos += 2
            elif typ in ("i32", "color"):
                val = struct.unpack_from("<i", s, pos)[0]; pos += 4
            elif typ == "f32":
                val = struct.unpack_from("<f", s, pos)[0]; pos += 4
            elif typ == "geom8":
                val = list(struct.unpack_from("<4h", s, pos)); pos += 8
            elif typ == "str":
                if s[pos] == 0xFF:
                    ln = struct.unpack_from("<H", s, pos + 1)[0]; pos += 3
                else:
                    ln = s[pos]; pos += 1
                val = s[pos:pos + ln].decode("latin1"); pos += ln
            elif typ == "font":
                ln = s[pos]
                val = (s[pos+1:pos+1+ln].decode("latin1"),
                       struct.unpack_from("<f", s, pos+1+ln)[0],
                       s[pos+5+ln])
                pos += 6 + ln
            elif typ == "pic":
                ln = struct.unpack_from("<i", s, pos)[0]; pos += 4
                val = ("pic", ln); pos += max(ln, 0)
            elif typ == "bytearr":
                ln = struct.unpack_from("<i", s, pos)[0]; pos += 4
                val = ("bytearr", ln, s[pos:pos+min(ln, 32)].hex())
                pos += ln
            elif typ == "picarr":
                cnt = (props.get(15) or 1) * (props.get(16) or 1)
                lens = []
                for _ in range(cnt):
                    ln = struct.unpack_from("<i", s, pos)[0]
                    lens.append(ln); pos += 4 + max(ln, 0)
                val = ("picarr", cnt, lens)
            elif typ == "vsblob11":
                val = s[pos:pos+11].hex(); pos += 11
            else:
                return props, False, f"badtype {typ}"
        except Exception as exc:
            return props, False, f"trunc {pid} {exc} @{pos}"
        props[pid] = val
    return props, True, None

chart = {2: "color", 3: "u8", 4: "str", 7: "u8", 10: "font",
         14: "color", 16: "geom8", 21: "u8", 22: "bool", 23: "u16",
         25: "u8", 26: "bool", 27: "f32", 28: "u8", 29: "u8",
         30: "str", 31: "f32", 32: "f32", 33: "u16", 34: "u16",
         35: "u8", 36: "u8", 37: "u16", 38: "str", 39: "f32",
         40: "u8", 41: "u8", 42: "str", 43: "u8", 44: "u8",
         45: "u8", 46: "u16", 47: "u16", 48: "u16", 49: "u16",
         50: "pic", 57: "bool", 58: "bool", 59: "bool", 60: "bool",
         61: "bool", 62: "pic", 63: "u8", 64: "u8", 65: "color",
         66: "color", 67: "color", 68: "f32", 69: "bytearr",
         70: "u16", 71: "bytearr", 72: "bytearr", 73: "bytearr",
         74: "bytearr", 75: "bytearr", 76: "bytearr", 77: "bytearr",
         78: "bytearr", 79: "bytearr", 80: "bytearr", 81: "bytearr",
         82: "bytearr", 83: "bytearr", 84: "bytearr", 85: "bytearr",
         86: "bytearr", 87: "bytearr", 88: "u8", 89: "color",
         90: "color", 91: "color", 92: "color", 93: "u8",
         94: "f32", 95: "f32", 96: "pic", 97: "bool"}
for s in streams[("LabStats", "VBX:MHChart")][:1]:
    print("chart", walk("VBX:MHChart", s, chart))
spread = {2: "color", 3: "color", 4: "geom8", 8: "u8", 9: "u8",
          10: "font", 16: "u16", 17: "bool", 22: "str", 23: "u16",
          24: "u16", 25: "u16", 26: "u16", 27: "u16", 28: "u16",
          29: "u8", 30: "bytearr", 31: "bytearr", 39: "color",
          40: "color", 41: "color", 42: "u8", 43: "bytearr",
          44: "pic", 45: "bytearr", 47: "u8", 48: "u8", 49: "color",
          56: "color", 58: "bool", 59: "u16", 67: "u8", 70: "bool",
          73: "u16", 74: "bytearr", 75: "color", 76: "color",
          79: "u8", 80: "bool", 85: "str", 86: "pic", 87: "bool",
          88: "bool", 89: "bool"}
s = bytes.fromhex("ff084d68537072656164ff02ffffff0004000058021725471310000011001702001802001901001a01001d031e080000000f0000000f0000001f08000000250000005d0000002700000000288080800029ffffff002a002b10000000c0c0c000c0c0c000c0c0c000ffffff002d10000000000000000000000000000000000000002f003000318080800038ffffff003aff3b0a00430046ff490c004a0800000000000000000000004bffffff004cffffff004f0150ff55005600000000")
print("spread", walk("VBX:MhSpread", s, spread))
vbmsg = {2: "geom8", 9: "u8", 10: "str", 11: "u8", 12: "bytearr",
         13: "u16", 27: "bytearr", 28: "bool"}
for s in streams[("PrintSwitch", "VBX:VBMsg")]:
    print("vbmsg len", len(s), "nonzero",
          [i for i, b in enumerate(s) if b][:60])
    print("vbmsg bytearr", walk("VBX:VBMsg", s, vbmsg))
    print("vbmsg head", s[:80].hex(' '), "tail", s[-32:].hex(' '))
mhtool = {3: "geom8", 7: "u8", 8: "u8", 12: "u16", 13: "bool",
          15: "u16", 16: "u16", 19: "u8", 22: "color", 23: "u8",
          28: "u16", 29: "u16", 31: "bool", 32: "picarr",
          33: "picarr", 34: "picarr", 39: "u16", 40: "color",
          41: "color", 42: "bool", 43: "bool", 44: "bool",
          45: "bool", 46: "u8", 47: "u8", 48: "str", 49: "pic"}
for s in streams[("Typefacial", "VBX:MhTool")]:
    print("mhtool", walk("VBX:MhTool", s, mhtool))
