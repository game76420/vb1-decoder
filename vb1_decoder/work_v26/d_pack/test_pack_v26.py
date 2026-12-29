#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v26-D 測試：NE packer 真樣本偵測/OPTLOADER 解包/匯出檢查擴項。
樣本只靜態分析、絕不執行；樣本檔在 samples/dl（不打包不上傳），
缺檔時 SKIP 對應項。"""
import os, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vb1_decoder as v

HERE = os.path.dirname(os.path.abspath(__file__))
DL = os.path.join(HERE, "samples", "dl")
PASS = FAIL = SKIP = 0


def chk(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
        print("PASS", name)
    else:
        FAIL += 1
        print("FAIL", name)


def skip(name):
    global SKIP
    SKIP += 1
    print("SKIP", name)


def load(fn):
    p = os.path.join(DL, fn)
    return open(p, "rb").read() if os.path.isfile(p) else None


def zload(fn, inner):
    p = os.path.join(DL, fn)
    if not os.path.isfile(p):
        return None
    return zipfile.ZipFile(p).read(inner)


# --- OPTLOADER 真樣本解包 ---
for fn in ("dunzip.dl_", "MATHGEN.EXE"):
    d = load(fn)
    if d is None:
        skip(fn)
        continue
    det = v.detect_ne_packer(d)
    chk(fn + " 偵測 OPTLOADER", det and det["name"] == "OPTLOADER"
        and det["unpackable"] and det["verified"])
    chk(fn + " selfload BootApp/LoadAppSeg",
        det["self_loading"]["boot_app"] == 361
        and det["self_loading"]["load_app_seg"] == 487)
    out, info = v.unpack_ne_packed(d)
    ne = v._ne_parse(out)
    chk(fn + " 解包後 NE 可解析/無異常/旗標清除",
        ne is not None and not v._ne_segment_anomalies(out, ne)
        and not ne["flags"] & 0x0800)
    chk(fn + " 解包後不再偵測 packer",
        v.detect_ne_packer(out) is None)
    segs = [s for s in info["segments"] if s["method"] == "optloader-lz"]
    chk(fn + " segment 串流精確消耗",
        all(s.get("stream_exact", True) for s in segs[1:]))
    chk(fn + " 解出長度<=alloc",
        all(s["bytes"] <= s["alloc"] for s in segs))
    if fn == "dunzip.dl_":
        chk("dunzip seg2 解出=alloc 49532",
            info["segments"][1]["bytes"] == 49532)
        chk("dunzip reloc 107/61/4",
            [s.get("relocs") for s in info["segments"][1:]]
            == [107, 61, None, 4])
        chk("dunzip 資源搬移 4", info["resources_moved"] == 4)
        chk("dunzip 字串保留", b"Extract Progress" in out)

# --- PKLite NE 真樣本（偵測 only）---
for name, d in (("pk250w16 SFX", load("pk250w16.exe")),
                ("PKZIPW.EXE", zload("pk250w16.exe", "PKZIPW.EXE")),
                ("PKUNINST.EXE", zload("pk250w16.exe", "PKUNINST.EXE"))):
    if d is None:
        skip(name)
        continue
    det = v.detect_ne_packer(d)
    chk(name + " 偵測 PKLite NE（僅偵測）",
        det and det["name"] == "PKLite NE" and not det["unpackable"])
    chk(name + " TNT4@NE+8", d[v._ne_parse(d)["lf"] + 8:
                               v._ne_parse(d)["lf"] + 12] == b"TNT4")

# --- Shrinker NE 真樣本（偵測 only）---
d = zload("Shrinker3.4.zip", "SHRINK16.DLL")
if d is None:
    skip("SHRINK16.DLL")
else:
    det = v.detect_ne_packer(d)
    chk("SHRINK16 偵測 Shrinker NE（僅偵測）",
        det and det["name"] == "Shrinker NE"
        and not det["unpackable"])

# --- WinLite 真樣本（偵測 only）+ 負例 ---
wl = os.path.join(HERE, "..", "..", "work_v24", "d_pack",
                  "samples", "dl", "WINLITE1.ZIP")
if os.path.isfile(wl):
    z = zipfile.ZipFile(wl)
    det = v.detect_ne_packer(z.read("WINLITE.EXE"))
    chk("WINLITE 偵測 WinLite（僅偵測）",
        det and det["name"] == "WinLite" and not det["unpackable"])
    chk("SETUP.EXE 負例不誤判",
        v.detect_ne_packer(z.read("SETUP.EXE")) is None)
else:
    skip("WINLITE1.ZIP")

# --- 合成負例：一般 NE 不誤判 OPTLOADER ---
d = load("dunzip.dl_")
if d is not None:
    mutated = d.replace(b"OPTLOADER", b"OPTLOADEQ")
    det = v.detect_ne_packer(mutated)
    chk("OPTLOADER 簽名破壞後不逕稱",
        det is None or det["name"] != "OPTLOADER")
    try:
        v.unpack_optloader_ne(mutated)
        chk("簽名破壞解包應 raise", False)
    except ValueError:
        chk("簽名破壞解包應 raise", True)

# --- 匯出檢查擴項負例（合成專案）---
import tempfile, shutil
tmp = tempfile.mkdtemp(prefix="v26exp_")
try:
    with open(os.path.join(tmp, "P.vbp"), "wb") as f:
        f.write(b'Type=Exe\r\nForm=Form1.frm\r\nIconForm="Form1"\r\n'
                b'Startup="Form1"\r\nTitle="P"\r\n'
                b'ExeName32="P.exe"\r\nName="P"\r\n')
    frm = ("VERSION 5.00\r\nBegin VB.Form Form1\r\n"
           "   Begin VB.CommandButton C1\r\n"
           "      TabIndex = 0\r\n      Enabled = 1\r\n"
           "   End\r\n"
           "   Begin VB.CommandButton C2\r\n"
           "      TabIndex = 0\r\n"
           "      BeginProperty Font\r\n"
           "         Name = \"MS Sans Serif\"\r\n"
           "      EndProperty\r\n"
           "   End\r\nEnd\r\n"
           "Attribute VB_Name = \"Form1\"\r\n"
           "Attribute VB_Bogus = 1\r\n")
    with open(os.path.join(tmp, "Form1.frm"), "wb") as f:
        f.write(frm.encode("latin1"))
    r = v.parse_exported_project(tmp)
    c = r["checks"]
    chk("匯出檢查 TabIndex 重複被抓",
        c["frm_tabindex_unique"]["ok"] == 0)
    chk("匯出檢查 Font 欄位不全被抓",
        c["frm_font_fields_complete"]["ok"] == 0)
    chk("匯出檢查布林值 1 被抓",
        c["frm_boolean_value"]["ok"] < c["frm_boolean_value"]["total"])
    chk("匯出檢查未知 Attribute 被抓",
        c["frm_attribute_known"]["ok"] < c["frm_attribute_known"]["total"])
    chk("匯出檢查 Startup 目標存在",
        c["startup_known_target"]["ok"] == 1)
finally:
    shutil.rmtree(tmp)

print(f"\n{PASS} PASS / {FAIL} FAIL / {SKIP} SKIP")
sys.exit(1 if FAIL else 0)
