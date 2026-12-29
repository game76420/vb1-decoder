#!/usr/bin/env python3
"""v23-C 匯出合成測試：FRX 記錄、MAK/VBP、往返解析、真專案對照。
執行：python3 test_export_v23.py（不執行任何樣本 exe）。"""
import os
import struct
import tempfile

import vb1_decoder as D

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
PASS = 0


def ok(cond, name):
    global PASS
    assert cond, name
    PASS += 1
    print("PASS", name)


# 1. FRX 記錄序列化/解析往返（含長字串、清單、ItemData）
for payload, vb6, custom, kind in [
        (b"BM" + b"x" * 50, False, False, "vb23-picture"),
        (b"GIF89a" + b"x" * 50, True, False, "vb6-picture-lt"),
        (b"\x00\x00\x01\x00" + b"x" * 50, True, True,
         "vb6-stdpicture")]:
    rec, k = D._exp_frx_record_picture(payload, vb6, custom)
    assert k == kind
    got = D.parse_frx_record(rec, 0, k)
    ok(got["payload"] == payload
       and got["record_bytes"] == len(rec), "frx picture " + kind)
for data, kind in [(b"short", "text"), (b"x" * 300, "text"),
                   (b"a\r\nb", "caption")]:
    rec, k = D._exp_frx_record_string(data, kind)
    got = D.parse_frx_record(rec, 0, k)
    ok(got["value"] == data, "frx string %s %d" % (kind, len(data)))
rec, k = D._exp_frx_record_list([b"one", b"two-two", b""])
ok(D.parse_frx_record(rec, 0, k)["items"] == [b"one", b"two-two", b""],
   "frx list")
rec, k = D._exp_frx_record_itemdata([1, -2, 300000])
ok(D.parse_frx_record(rec, 0, k)["items"] == [1, -2, 300000],
   "frx itemdata (inferred format)")
# 損壞記錄應拒絕
try:
    D.parse_frx_record(struct.pack("<III", 99, 0x746C, 3) + b"abc",
                       0, "vb6-picture-lt")
    ok(False, "frx lt length mismatch rejected")
except ValueError:
    ok(True, "frx lt length mismatch rejected")

# 2. 真專案對照：SCROLL-1（VB3 文字 FRM/FRX/MAK，只讀）
scroll = os.path.join(
    ROOT, "work_v20/d_blind/samples/ScrollVB/extracted")
if os.path.isdir(scroll):
    rt = D.parse_exported_project(scroll)
    ok(rt["project_file"] == "SCROLL-1.MAK"
       and rt["consistency"] == 1.0, "real SCROLL-1 roundtrip 1.0")
    ref = rt["forms"][0]["frx_refs"][0]
    ok(ref["kind"] == "vb23-picture" and ref["payload_bytes"] == 766
       and ref["record_bytes"] == 770, "real SCROLL-1 FRX u32 record")

# 3. 合成 VB6 匯出：CommonDialog OCX、List、Caption 換行、StdPicture
def ctl(name, cls, props, **kw):
    d = {"name": name, "class_name": cls,
         "appearance": {"props": props}}
    d.update(kw)
    return d


report6 = {"vb_version": 1, "project": {"files": ["CMDIALOG.VBX"]},
           "forms": [{"name": "Form1",
                      "appearance": {"props": {
                          0: "Cap\r\nline", 4: 100, 5: 100,
                          6: 4000, 7: 3000}},
                      "controls": [
                          ctl("CommonDialog1", "VBX:CommonDialog",
                              {0: "CommonDialog1", 4: 200, 5: 200,
                               6: 500, 7: 500}),
                          ctl("List1", "ListBox",
                              {0: "List1", 4: 300, 5: 900, 6: 2000,
                               7: 1500, 20: ["alpha", "beta"]}),
                          ctl("SSCommand1", "VBX:SSCommand",
                              {11: "Go", 4: 300,
                               5: 2600, 6: 1500, 7: 500},
                              pictures=[{"prop": 23,
                                         "format": "BMP",
                                         "payload": b"BM" + b"p" * 40}]),
                      ],
                      "module": {"name": "Form1", "procedures": []}}],
           "modules": []}
with tempfile.TemporaryDirectory() as td:
    res = D.export_project("C:\\x\\DEMO.EXE", report6, td)
    vbp = open(os.path.join(td, res["project_file"]), "rb").read() \
        .decode("latin1")
    frm = open(os.path.join(td, "Form1.frm"), "rb").read() \
        .decode("latin1")
    ok("Object={F9043C88-F6F2-101A-A3C9-08002B2F49FB}#1.2#0;"
       " COMDLG32.OCX" in vbp, "vbp Object COMDLG32")
    ok("Reference=*\\G{00020430-0000-0000-C000-000000000046}"
       in vbp, "vbp stdole Reference")
    ok('Startup="Form1"' in vbp and 'IconForm="Form1"' in vbp
       and 'ExeName32="DEMO.EXE"' in vbp, "vbp Startup/IconForm/Exe")
    ok('Object = "{F9043C88-F6F2-101A-A3C9-08002B2F49FB}#1.2#0";'
       ' "COMDLG32.OCX"' in frm, "frm Object header")
    ok("Begin MSComDlg.CommonDialog CommonDialog1" in frm,
       "frm mapped OCX class")
    ok("List = \"Form1.frx\":" in frm, "frm List frx ref quoted")
    ok("Caption = \"Form1.frx\":" in frm, "frm Caption CRLF frx ref")
    ok("\r\n" in open(os.path.join(td, "Form1.frm"), "rb").read()
       .decode("latin1"), "frm CRLF")
    rt = D.parse_exported_project(td)
    ok(rt["consistency"] == 1.0 and not rt["errors"],
       "synthetic VB6 roundtrip 1.0 %s" % rt["checks"])
    kinds = {r["kind"] for f in rt["forms"] for r in f["frx_refs"]}
    ok(kinds == {"caption-string", "list", "vb6-stdpicture"},
       "synthetic VB6 frx kinds %s" % kinds)

# 4. 合成 VB3 匯出：原 VBX 行 + 推定 VBX 行 + MAK 尾段
report3 = {"vb_version": 3, "project": {"files": ["THREED.VBX"]},
           "forms": [{"name": "Main",
                      "appearance": {"props": {
                          0: "Main", 4: 0, 5: 0, 6: 4000, 7: 3000}},
                      "controls": [
                          ctl("SSCommand1", "VBX:SSCommand",
                              {11: "Go", 4: 100,
                               5: 100, 6: 1000, 7: 400, 29: 2}),
                          ctl("Label3D1", "VBX:Label3D",
                              {11: "Lab", 4: 100,
                               5: 600, 6: 1000, 7: 400, 23: 255,
                               24: 2}),
                      ],
                      "module": {"name": "Main", "procedures": []}}],
           "modules": []}
# 無 exe 時 VB3 走 control_records fallback
report3["forms"][0]["control_records"] = [
    dict(c, class_guess=c["class_name"])
    for c in report3["forms"][0]["controls"]]
with tempfile.TemporaryDirectory() as td:
    res = D.export_project("C:\\x\\DEMO3.EXE", report3, td)
    mak = open(os.path.join(td, res["project_file"]), "rb").read() \
        .decode("latin1")
    frm = open(os.path.join(td, "Main.FRM"), "rb").read() \
        .decode("latin1")
    ok("\r\nTHREED.VBX\r\n" in mak, "mak original VBX line")
    ok("\r\n3DLABEL.VBX\r\n" in mak
       and res["vbx_inferred"] == [{"class": "VBX:Label3D",
                                    "file": "3DLABEL.VBX"}],
       "mak inferred VBX line marked")
    ok('IconForm="Main"' in mak and 'Title="DEMO3"' in mak
       and 'ExeName="DEMO3.EXE"' in mak, "mak tail")
    ok("Font3D = 2" in frm, "MODEL prop name Font3D")
    ok("ForeColor = &H000000FF&" in frm
       and "Alignment = 2" in frm, "MODEL Label3D names")
    rt = D.parse_exported_project(td)
    ok(rt["consistency"] == 1.0, "synthetic VB3 roundtrip 1.0")

# 5. Index 具名匯出不重複推定行
stats = D._ExpStats()
ctl = {"name": "Label1", "class_name": "Label", "array_index": 3,
       "appearance": {"props": {0: "x", 1: "Label1", 2: 3, 4: 0,
                                5: 0, 6: 100, 7: 100}}}
lines = D._exp_prop_lines(3, "Label", ctl, None, stats, False)
ok(lines.count("Index = 3") == 1, "Index named once %s" % lines)

print("ALL PASS", PASS)
