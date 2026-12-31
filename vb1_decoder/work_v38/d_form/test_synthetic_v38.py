#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D synthetic tests: 候選文法整鏈 + 反例。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "pkg_after"))
import vb1_gui as gui
PASS = FAIL = 0
def check(name, cond, extra=""):
    global PASS, FAIL
    if cond:
        PASS += 1; print("PASS", name)
    else:
        FAIL += 1; print("FAIL", name, extra)

def parse(cls, hexs):
    return gui._fp_parse_props(bytes.fromhex(hexs), cls)

# CurTimeCtl
p, ok, err = parse("VBX:CurTimeCtl",
    "ff0a43757254696d6543746cff02c0c0c00004d020e817470477010c00000d000e010f00100011001200")
check("curtime ok", ok and p[4] == [8400, 6120, 1095, 375]
      and p[14] == 1, (ok, err, p))
# MhInput Text28
p, ok, err = parse("VBX:MhInput",
    "ff074d68496e70757401011700220023ff2700ff0c000000000f5802f0003705ff001000110000120000130014013f1904001c0554657874331d2000000020002dfeff")
check("mhinput text", ok and p[28] == "Text3", (ok, err, p))
# vsPrinter font assembly
s = bytes.fromhex(
    "ff0976735072696e746572ff05130bc909a4013b0109000e0f54696d6573204e657720526f6d616e0f00003041130b436f7572696572204e6577140e0015ff21027c3b27072800591243545412545465781287ff00")
app = gui._fp_appearance(s, "VBX:vsPrinter")
check("vsprinter font", app["parse_ok"]
      and app["font"]["name"] == "Times New Roman"
      and app["font"]["size"] == 11.0, app["font"])
s99 = bytes.fromhex(
    "ff0976735072696e746572ff046300057404130b33095f0a09000b0d5072696e7420707265766965770e05417269616c0f000020421305417269616c140e0015ff16ff21027c3b290c7c5175696b204469616c65722a097c7c5061676520256431014a0000ff00530200591243545412545465781287ff130000000000000000000000000000000000000000000000000000000031260000000000000000")
ctl = gui._fp_parse_control_stream(s99, [2820, 4755, 2775, 885])
check("vsprinter99 geom/visible", ctl["geometry"] == [1140, 2835, 2355, 2655]
      and ctl["appearance"]["visible"] is False
      and ctl["appearance"]["props"]["4"] == 99, ctl["geometry"])
# Awk
p, ok, err = parse("VBX:VideoSoftAwk",
    "ff0c566964656f536f667441776bff026d1a0000032d0000000a012c14ff16ff191243545412545465781287ff0500009110211059100000")
check("awk ok", ok and p[10] == "," and p[20] == 255, (ok, err, p))
# MhSpread bytearr
p, ok, err = parse("VBX:MhSpread",
    "ff084d68537072656164ff02ffffff0004000058021725471310000011001702001802001901001a01001d031e080000000f0000000f0000001f08000000250000005d0000002700000000288080800029ffffff002a002b10000000c0c0c000c0c0c000c0c0c000ffffff002d10000000000000000000000000000000000000002f003000318080800038ffffff003aff3b0a00430046ff490c004a0800000000000000000000004bffffff004cffffff004f0150ff55005600000000")
check("spread ok", ok and p[4] == [0, 600, 9495, 4935]
      and p[30] == ("bytearr", 8) and p[79] == 1, (ok, err))
# bytearr overrun 反例
p, ok, err = parse("VBX:MhSpread",
    "ff084d68537072656164ff02ffffff00041effffff7f")
check("bytearr overrun rejected", not ok, (ok, err))
# CommonDialog i32pair
p, ok, err = parse("VBX:CommonDialog",
    "ff0c436f6d6d6f6e4469616c6f67ff03000400050006000700080009000a000000000b000000000c000d000000000e08000f0010001100120013001400001500001600001700001800001a001b001c200d0000500a00001d00011f00200000210000220023ff")
check("commondialog ok", ok and p[28] == [3360, 2640]
      and p[29] == 256 and p[35] == 255, (ok, err, p))
# Form scale block
_fs = (b"\x0d\x26\x00\x27\x00\x28\x00\xff\x00\x05Form1"
       b"\x05" + b"\x00" * 16
       + b"\x19\x00\x00" + b"\x00" * 8
       + bytes.fromhex("0000803f0000803f4300")
       + b"\x23\xff\xff\xff\xff\x24\x05Form1\x25\x01\xff\x00")
p, ok, err = gui._fp_parse_props(_fs, "Form")
check("formscale ok", ok and isinstance(p.get(25), list)
      and p[25][0] == 0, (ok, err, p))
# Form scale nonzero 無區塊不誤走
p, ok, err = parse("Form", "0d190100ff00")
check("formscale nonzero", ok and p[25] == 1, (ok, err, p))
# TextBox42 垃圾 variant 不再假走完 (variant str 仍在表,
# 整鏈應失敗而非證實)
p, ok, err = parse("TextBox",
    "02ff04701760095f0a770112090022012aff0c00000000000000000000e94f000000000000000000000000")
check("textbox42 not proven", not ok, (ok, err, p))
# MhTool picarr + bytearr (streams_v38.txt)
for line in open(os.path.join(HERE, "streams_v38.txt")):
    name, cls, idx, ln, hexs = line.split()
    if cls == "VBX:MhTool":
        p, ok, err = gui._fp_parse_props(bytes.fromhex(hexs), cls)
        check(f"mhtool{idx} ok", ok and p[32][0] == "picarr"
              and p[47] == 1, (ok, err, list(p)[:20]))
    if cls == "VBX:MHChart" and idx == "0":
        ctl = gui._fp_parse_control_stream(bytes.fromhex(hexs),
                                           [45, 690, 9480, 5340])
        check("mhchart geom", ctl["geometry"] == [120, 120, 6135, 4455]
              and ctl["appearance"]["parse_ok"], ctl["geometry"])
    if cls == "VBX:VBMsg":
        p, ok, err = gui._fp_parse_props(bytes.fromhex(hexs), cls)
        check("vbmsg ok", ok and p[13] == 2, (ok, err, p))
print(f"synthetic PASS={PASS} FAIL={FAIL}")
sys.exit(1 if FAIL else 0)
