#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D probe15: MODEL 文法整鏈試走 MhSpread/MHChart/Awk/CommonDialog。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_gui as gui

def trial(label, cls, hexs, overrides):
    s = bytes.fromhex(hexs)
    props, ok, err = gui._fp_parse_props_once(s, cls, False, overrides)
    print(label, cls, "len", len(s), "ok", ok, err)
    print("   ", props)

# Awk MODEL: FS10 str, MatchQuotes20 bool, FilterQuotes22 bool,
# ConvInfo25 vsblob; 2/3 std-37/38 i32
trial("awk-model", "VBX:VideoSoftAwk",
      "ff0c566964656f536f667441776bff026d1a0000032d0000000a012c14ff16ff191243545412545465781287ff0500009110211059100000",
      {2: "i32", 3: "i32", 7: "str", 8: "str", 9: "str", 10: "str",
       11: "u8", 12: "u8", 20: "bool", 21: "u8", 22: "bool",
       25: "vsblob11", 26: "str"})
# CommonDialog MODEL + 28 i32pair 以 i32 先測 (預期在 29 前錯位)
trial("commondialog-model", "VBX:CommonDialog",
      "ff0c436f6d6d6f6e4469616c6f67ff03000400050006000700080009000a000000000b000000000c000d000000000e08000f0010001100120013001400001500001600001700001800001a001b001c200d0000500a00001d00011f00200000210000220023ff",
      {3: "str", 4: "str", 5: "str", 6: "str", 7: "u8", 8: "str",
       9: "str", 10: "color", 11: "i32", 12: "str", 13: "i32",
       14: "u16", 15: "str", 16: "bool", 17: "bool", 18: "bool",
       19: "bool", 20: "u16", 21: "u16", 22: "u16", 23: "u16",
       24: "u16", 25: "u16", 26: "bool", 27: "str", 28: "i32",
       29: "u16", 30: "str", 31: "str", 32: "u16", 33: "u16",
       34: "str", 35: "bool"})
# MhSpread MODEL
spread_types = {2: "color", 3: "color", 4: "geom8", 8: "u8", 9: "u8",
                10: "font", 16: "u16", 17: "bool", 22: "str",
                23: "u16", 24: "u16", 25: "u16", 26: "u16",
                27: "u16", 28: "u16", 29: "u8", 30: "i32",
                31: "i32", 37: "u16", 38: "u16", 39: "color",
                40: "color", 41: "color", 42: "u8", 43: "color",
                44: "pic", 45: "color", 47: "u8", 48: "u8",
                49: "color", 56: "color", 58: "bool", 59: "u16",
                67: "u8", 70: "bool", 73: "u16", 74: "u8",
                75: "color", 76: "color", 79: "u8", 80: "bool",
                81: "bool", 82: "bool", 83: "bool", 84: "u8",
                85: "str", 86: "pic", 87: "bool", 88: "bool",
                89: "bool"}
trial("mhspread-model", "VBX:MhSpread",
      "ff084d68537072656164ff02ffffff0004000058021725471310000011001702001802001901001a01001d031e080000000f0000000f0000001f08000000250000005d0000002700000000288080800029ffffff002a002b10000000c0c0c000c0c0c000c0c0c000ffffff002d10000000000000000000000000000000000000002f003000318080800038ffffff003aff3b0a00430046ff490c004a0800000000000000000000004bffffff004cffffff004f0150ff55005600000000",
      spread_types)
# MHChart MODEL (full stream from probe6 head+tail reconstruction:
# head 220B + tail 80B, total 311; middle unknown -> only head trial
# via stream capture in probe16)
chart_types = {2: "color", 3: "u8", 4: "str", 7: "u8", 10: "font",
               14: "color", 16: "geom8", 21: "u8", 22: "bool",
               23: "u16", 25: "u8", 26: "bool", 27: "i32",
               28: "u8", 29: "u8", 30: "str", 31: "i32",
               32: "i32", 33: "u16", 34: "u16", 35: "u8",
               36: "u8", 37: "u16", 38: "str", 39: "i32",
               40: "u8", 41: "u8", 42: "str", 43: "u8",
               44: "u8", 45: "u8", 46: "u16", 47: "u16",
               48: "u16", 49: "u16", 50: "pic", 57: "bool",
               58: "bool", 59: "bool", 60: "bool", 61: "bool",
               62: "pic", 63: "u8", 64: "u8", 65: "color",
               66: "color", 67: "color", 68: "i32", 88: "u8",
               89: "color", 90: "color", 91: "color", 92: "color",
               93: "u8", 94: "i32", 95: "i32", 96: "pic",
               97: "bool"}
print("chart types prepared", len(chart_types))
