#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D probe19: Form ScaleMode0 區塊長度整鏈試走。"""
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
orig = gui._fp_appearance
CAP = []
def wrap(stream, class_name):
    out = orig(stream, class_name)
    if class_name == "Form" and not out.get("parse_ok"):
        CAP.append(bytes(stream))
    return out
gui._fp_appearance = wrap

def walk(s, block):
    # 以 _fp_parse_props_once 為基, 手工跳過 pid25 區塊:
    # 先找 pid25 位置由循序解析失敗點前 props 推: 直接掃描
    # 19 00 00 後接 block bytes, 再以假串流續走其餘 props。
    # 假串流: 0d + 前段(props 至 25) + 後段, 前段以原解析 props
    # 無法重建, 改全手工走: 用型別表逐 prop, 25 特殊。
    pos = 1
    props = {}
    while pos < len(s):
        if s[pos] == 0xFF and pos + 2 + 2 * s[pos + 1] == len(s):
            props["TAIL"] = s[pos + 1]
            return props, True, None
        ff = s[pos] == 0xFF
        pid = s[pos + 1] if ff else s[pos]
        pos += 2 if ff else 1
        if pid == 25:
            val = struct.unpack_from("<H", s, pos)[0]; pos += 2
            if val == 0:
                blk = s[pos:pos + block]; pos += block
                props[pid] = (val, blk.hex())
            else:
                props[pid] = val
            continue
        typ = gui._FP_PROP_TYPES.get(("Form", pid))
        if typ is None:
            return props, False, f"unknown {pid} @{pos} {s[pos:pos+12].hex()}"
        try:
            if typ in ("u8", "bool"):
                val = s[pos]; pos += 1
            elif typ == "u16":
                val = struct.unpack_from("<H", s, pos)[0]; pos += 2
            elif typ in ("i32", "color"):
                val = struct.unpack_from("<i", s, pos)[0]; pos += 4
            elif typ == "geom16":
                val = list(struct.unpack_from("<4i", s, pos)); pos += 16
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
            else:
                return props, False, f"badtype {typ}"
        except Exception as exc:
            return props, False, f"trunc {pid} {exc}"
        props[pid] = val
    return props, True, None

for name in ("MeasurePleasure", "InvestorsToolkit", "LottoWin",
             "TimeKeeper", "NetChess", "MapDraw", "WingDir",
             "TurboThought"):
    CAP.clear()
    exe, ver = plan[name]
    rep = gui.decode_file(exe, os.path.join(ROOT, RT[ver]))
    gui.form_preview_data(rep, exe)
    print("\n===", name, len(CAP))
    for s in CAP:
        for block in (18, 17, 16):
            props, ok, err = walk(s, block)
            if ok:
                print(" len", len(s), "block", block, "OK",
                      {k: v for k, v in props.items()
                       if k in (0, 3, 25, 35, 36, "TAIL")})
                break
        else:
            print(" len", len(s), "FAIL",
                  [walk(s, b)[2] for b in (18, 17, 16)])
