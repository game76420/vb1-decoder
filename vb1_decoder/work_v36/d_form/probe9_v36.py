#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v36D probe9: 字型模板函式呼叫者 + 已存預設型字型 vs 表單字型分布。"""
import collections, os, pickle, struct, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, "pkg_before")
import vb1_decoder as D
# 呼叫者搜尋: seg26 內 e8 -> 0x7cc; 全段 9a 7c c? far call offset 0x7cc
for rel, segn, fn in (("work_v3/orig/vbrun100.dll", 74, 0x844),
                      ("work_v6/runtime/VBRUN200.DLL", 26, 0x7cc),
                      ("work_v6/runtime/VBRUN300.DLL", 28, 0x840)):
    data = open(os.path.join(ROOT, rel), "rb").read()
    ne = D.NEFile(data)
    seg = [s for s in ne.segments if s["index"] == segn][0]
    blob = data[seg["file_off"]:seg["file_off"] + seg["length"]]
    # 函式起點確認: enter 20 00 00 在模板引用前
    print(rel, "seg", segn, "fn guess", hex(fn),
          blob[fn:fn+8].hex(" "))
    callers = []
    for i in range(len(blob) - 3):
        if blob[i] == 0xe8:
            rel16 = struct.unpack_from("<h", blob, i + 1)[0]
            if i + 3 + rel16 == fn:
                callers.append(i)
    print("  near callers in seg", [hex(c) for c in callers])
    far = []
    pat = b"\x9a" + struct.pack("<H", fn)
    for s in ne.segments:
        if not s["is_code"]:
            continue
        b = data[s["file_off"]:s["file_off"] + s["length"]]
        i = 0
        while True:
            i = b.find(pat, i)
            if i < 0:
                break
            far.append((s["index"], hex(i),
                        b[i:i+5].hex(" ")))
            i += 1
    print("  far call pat hits", far[:20], "total", len(far))

rows = pickle.load(open("../../work_v35/d_form/rows_after.pkl", "rb"))
combo = collections.Counter(); formfont = collections.Counter()
default_stored = collections.Counter()
for r in rows:
    for f in r["forms"]:
        fapp = f.get("appearance") or {}
        ff = fapp.get("font")
        formfont[(r["ver"], bool(ff), (ff or {}).get("name"),
                  (ff or {}).get("size"))] += 1
        for c in f["controls"]:
            app = c.get("appearance") or {}
            font = app.get("font")
            if font and font.get("style_bits") == 0 and \
                    (font.get("name"), font.get("size")) in (
                        ("MS Sans Serif", 8.25), ("Helv", 8.25),
                        ("System", 9.75), ("MS Sans Serif", 9.75)):
                default_stored[(r["ver"], font["name"], font["size"],
                                bool(ff), (ff or {}).get("name"),
                                (ff or {}).get("size"))] += 1
print("formfont top", formfont.most_common(20))
print("default-like stored vs formfont")
for k, v in default_stored.most_common(30):
    print(" ", v, k)
