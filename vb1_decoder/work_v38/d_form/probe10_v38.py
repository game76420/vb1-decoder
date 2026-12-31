#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D probe10: 候選文法整鏈測試（monkeypatch 型別表，靜態）。
只攔截串流後以候選型別重解析，不執行樣本。"""
import os, pickle, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_gui as gui
RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}
rows = pickle.load(open(os.path.join(HERE, "rows_before.pkl"), "rb"))
plan = {r["sample"]: (os.path.join(ROOT, r["rel"]), r["ver"])
        for r in rows}
orig = gui._fp_parse_control_stream
CAP = []
def wrap(stream, form_geom=None):
    out = orig(stream, form_geom)
    CAP.append((out.get("class_name"), bytes(stream)))
    return out
gui._fp_parse_control_stream = wrap
CASES = [("LottoWin", {"VBX:CurTimeCtl", "VBX:CommonDialog"}),
         ("LabStats", {"VBX:MhInput", "VBX:MhSpread", "VBX:MHChart"}),
         ("QDialer", {"VBX:vsPrinter", "VBX:VideoSoftAwk",
                      "VBX:CSFORM", "VBX:vsInForm"}),
         ("Typefacial", {"VBX:MhTool"}),
         ("PrintSwitch", {"VBX:VBMsg"}),
         ("MultiLabel", {"VBX:CSPict", "VBX:CommonDialog"}),
         ("SimpleLauncher", {"TextBox"})]
streams = {}
for name, want in CASES:
    CAP.clear()
    exe, ver = plan[name]
    rep = gui.decode_file(exe, os.path.join(ROOT, RT[ver]))
    gui.form_preview_data(rep, exe)
    for cls, s in CAP:
        if cls in want:
            streams.setdefault((name, cls), []).append(s)
gui._fp_parse_control_stream = orig

def trial(label, cls, s, overrides):
    props, ok, err = gui._fp_parse_props_once(s, cls, False, overrides)
    print(label, cls, "len", len(s), "ok", ok, err)
    print("   ", {k: (v if not isinstance(v, str) or len(v) < 40
                      else v[:40] + "...") for k, v in props.items()})

# CurTimeCtl MODEL 全表
for s in streams.get(("LottoWin", "VBX:CurTimeCtl"), []):
    trial("curtime", "VBX:CurTimeCtl", s,
          {2: "color", 3: "color", 4: "geom8", 9: "font",
           12: "u16", 13: "u8", 14: "u8", 15: "u8", 16: "str",
           17: "bool", 18: "u8"})
# MhInput 28 str
for s in streams.get(("LabStats", "VBX:MhInput"), []):
    trial("mhinput28", "VBX:MhInput", s, {28: "str"})
# vsPrinter MODEL: 4 u16,11 str,14 str,15 f32(new),19 str
# f32 以 i32 同寬先測整鏈（值另解）
for s in streams.get(("QDialer", "VBX:vsPrinter"), []):
    trial("vsprinter", "VBX:vsPrinter", s,
          {4: "u16", 11: "str", 14: "str", 15: "i32", 19: "str"})
# MhTool pic array 手工走
for s in streams.get(("Typefacial", "VBX:MhTool"), []):
    props, ok, err = gui._fp_parse_props_once(s, "VBX:MhTool")
    print("mhtool base", ok, err, props)
    # 找 pid32 位置: 循序重走至 32
    pos = 2 + s[1]
    seen = {}
    while pos < len(s):
        ff = s[pos] == 0xFF
        pid = s[pos + 1] if ff else s[pos]
        pos += 2 if ff else 1
        if pid in (32, 33, 34):
            cnt = (seen.get(15) or 1) * (seen.get(16) or 1)
            lens = []
            for _ in range(cnt):
                ln = struct.unpack_from("<i", s, pos)[0]
                lens.append(ln)
                pos += 4 + max(ln, 0)
            print("  picarr pid", pid, "cnt", cnt, "lens", lens,
                  "next bytes", s[pos:pos + 16].hex())
            seen[pid] = lens
            continue
        typ = gui._FP_PROP_TYPES.get(("VBX:MhTool", pid))
        if typ is None:
            print("  unknown pid", pid, "at", pos, s[pos:pos+16].hex())
            break
        # 用單 prop 假串流測寬度: 直接依型別跳
        if typ in ("u8", "bool"):
            seen[pid] = s[pos]; pos += 1
        elif typ == "u16":
            seen[pid] = struct.unpack_from("<H", s, pos)[0]; pos += 2
        elif typ == "color":
            seen[pid] = struct.unpack_from("<i", s, pos)[0]; pos += 4
        elif typ == "geom8":
            seen[pid] = list(struct.unpack_from("<4h", s, pos)); pos += 8
        elif typ == "str":
            ln = s[pos]; seen[pid] = s[pos+1:pos+1+ln]; pos += 1 + ln
        elif typ == "pic":
            ln = struct.unpack_from("<i", s, pos)[0]
            seen[pid] = ln; pos += 4 + max(ln, 0)
        else:
            print("  unhandled", pid, typ); break
        if s[pos:pos+1] == b"\xff" and pos + 2 + 2 * s[pos+1] == len(s):
            print("  TAIL at", pos, "seen", seen)
            break
# VBMsg: 12 陣列格式
for s in streams.get(("PrintSwitch", "VBX:VBMsg"), []):
    print("vbmsg len", len(s), s[:40].hex(), "tail", s[-24:].hex())
    nz = [i for i, b in enumerate(s) if b]
    print("  nonzero offsets", nz)
# CommonDialog 候選
for (name, cls), ss in streams.items():
    if cls == "VBX:CommonDialog":
        for s in ss[:2]:
            print("commondialog", name, len(s), s.hex())
# Awk / Spread / Chart / CSFORM / CSPict 原始
for key in [("QDialer", "VBX:VideoSoftAwk"),
            ("LabStats", "VBX:MhSpread"), ("LabStats", "VBX:MHChart"),
            ("QDialer", "VBX:CSFORM"), ("MultiLabel", "VBX:CSPict")]:
    for s in streams.get(key, [])[:3]:
        print(key, len(s), s[:200].hex())
# TextBox42
for s in streams.get(("SimpleLauncher", "TextBox"), []):
    if b"\x2a\xff\x0c" in s:
        print("textbox42 stream", s.hex())
        for ov in ({42: "str"}, {42: "u8"}, {42: "bool"}):
            trial("tb42", "TextBox", s, ov)
