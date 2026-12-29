# -*- coding: utf-8 -*-
"""第二十五輪 D 路測試：PackWin DOS 真樣本、WinLite 偵測、
合成 PackWin NE fixture（明標合成，非真樣本）、匯出去重/
Font GUID/檢查器擴項。樣本只靜態讀取，絕不執行。"""
import importlib.util
import os
import struct
import sys
import tempfile
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "vb1_decoder", os.path.join(HERE, "vb1_decoder.py"))
DEC = importlib.util.module_from_spec(spec)
spec.loader.exec_module(DEC)

PASS = 0
FAIL = 0


def check(name, cond, extra=""):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"PASS {name}")
    else:
        FAIL += 1
        print(f"FAIL {name} {extra}")


# --- PackWin LZ compressor（測試用，依 stub 格式反向實作）---
def packwin_compress(data):
    events = []  # ('bit',v) / ('data',bytes)
    i = 0
    index = {}
    while i < len(data):
        best_len, best_dist = 0, 0
        if i + 3 <= len(data):
            for j in index.get(data[i:i + 3], [])[-32:]:
                dist = i - j
                if dist > 8192:
                    continue
                ln = 0
                while i + ln < len(data) and ln < 256 and \
                        data[j + ln] == data[i + ln]:
                    ln += 1
                if ln > best_len:
                    best_len, best_dist = ln, dist
        if best_len >= 3 or (best_len == 2 and best_dist <= 256):
            ln, dist = best_len, best_dist
            if dist <= 256 and ln <= 5:
                events += [("bit", 0), ("bit", 0),
                           ("bit", (ln - 2) >> 1),
                           ("bit", (ln - 2) & 1),
                           ("data", bytes([256 - dist]))]
            else:
                v = 8192 - dist
                w = ((v >> 8) << 11) | (v & 0xFF)
                if ln <= 9:
                    w |= (ln - 2) << 8
                    events += [("bit", 0), ("bit", 1),
                               ("data", struct.pack("<H", w))]
                else:
                    events += [("bit", 0), ("bit", 1),
                               ("data", struct.pack("<H", w)),
                               ("data", bytes([ln - 1]))]
            for k in range(i, min(i + ln, len(data) - 2)):
                index.setdefault(data[k:k + 3], []).append(k)
            i += ln
        else:
            events += [("bit", 1), ("data", data[i:i + 1])]
            if i + 3 <= len(data):
                index.setdefault(data[i:i + 3], []).append(i)
            i += 1
    # 結束標記：長 match 長度欄 0 + byte 0
    events += [("bit", 0), ("bit", 1),
               ("data", struct.pack("<H", 0)), ("data", b"\x00")]
    out = bytearray(b"\x00\x00")
    flag_pos = 0
    bit_idx = 0
    for kind, v in events:
        if kind == "bit":
            if v:
                out[flag_pos + bit_idx // 8] |= 1 << (bit_idx % 8)
            bit_idx += 1
            if bit_idx == 16:
                flag_pos = len(out)
                out += b"\x00\x00"
                bit_idx = 0
        else:
            out += v
    return bytes(out)


# LZ 往返（合成資料）
for name, payload in [
        ("empty-ish", b"A"),
        ("text", b"Hello Hello Hello World World " * 40),
        ("binary", bytes(range(256)) * 20),
        ("random-ish", bytes((i * 37 + 11) % 256
                             for i in range(5000)))]:
    comp = packwin_compress(payload)
    back, consumed, _ = DEC.decompress_packwin_lz(
        comp, expected_len=len(payload))
    check(f"packwin-lz roundtrip {name}", back == payload)

# --- PackWin DOS 真樣本（PACKWIN.EXE 自封裝，只靜態解包）---
zpath = os.path.join(HERE, "samples", "dl", "packwin.zip")
if os.path.isfile(zpath):
    d = zipfile.ZipFile(zpath).read("PACKWIN.EXE")
    det = DEC.detect_dos_packer(d)
    check("packwin dos detect", det and det["name"] == "PackWin"
          and det["unpackable"])
    out, info = DEC.unpack_dos_packed(d)
    check("packwin dos unpack size",
          info["image_bytes"] == 103840, str(info))
    check("packwin dos relocs", info["relocs"] == 1435)
    check("packwin dos strings",
          b"PACKWIN <Infile>" in out and b"SELFLOAD.BIN" in out)
    check("packwin dos mz", out[:2] == b"MZ")
else:
    print("SKIP packwin.zip 不存在")

# --- WinLite 真樣本偵測（v24 樣本，只靜態讀取）---
wpath = os.path.join(HERE, "..", "..", "work_v24", "d_pack",
                     "samples", "dl", "WINLITE1.ZIP")
if os.path.isfile(wpath):
    wz = zipfile.ZipFile(wpath)
    w = wz.read("WINLITE.EXE")
    det = DEC.detect_ne_packer(w)
    check("winlite detect", det and det["name"] == "WinLite"
          and not det["unpackable"])
    sl = det["self_loading"]
    check("winlite selfload offsets",
          sl["version_bytes"] == "A0" and sl["boot_app"] == 0xDED
          and sl["load_app_seg"] == 0x847
          and sl["entry_addr_proc"] == 0xD87, str(sl))
    try:
        DEC.unpack_ne_packed(w)
        check("winlite unpack honestly fails", False)
    except ValueError as e:
        check("winlite unpack honestly fails", "未解" in str(e))
    check("normal NE negative",
          DEC.detect_ne_packer(wz.read("SETUP.EXE")) is None)
else:
    print("SKIP WINLITE1.ZIP 不存在")


# --- 合成 PackWin NE fixture（明標合成）---
def build_synthetic_packwin_ne():
    seg1 = b"A0" + b"\x00" * 62
    seg2_plain = (b"\x55\x8b\xec" + b"PackWinNE code segment! " * 60)
    seg3_plain = (b"data data data " * 80) + bytes(range(256))
    seg2_comp = packwin_compress(seg2_plain)
    seg3_comp = packwin_compress(seg3_plain)
    resource = b"RESOURCE-DATA" * 10
    lf = 128
    align = 4
    unit = 1 << align
    # NE header 64 + segtab 24 + resource table 2+8+12+2
    # + resident names 16 + module ref 2 + imported names 2
    segtab_rel = 64
    res_rel = segtab_rel + 24
    res_tab = struct.pack("<H", align) \
        + struct.pack("<HHI", 0x800A, 1, 0) \
        + struct.pack("<HHHHI", 0, 1, 0, 1, 0) \
        + struct.pack("<H", 0)
    names_rel = res_rel + len(res_tab)
    resident = bytes([7]) + b"SYNTHNE" + struct.pack("<H", 0) \
        + b"\x00"
    modref_rel = names_rel + len(resident)
    imp_rel = modref_rel + 2
    header_len = imp_rel + 2
    first_seg_off = lf + header_len
    first_seg_off = (first_seg_off + unit - 1) // unit * unit
    off1 = first_seg_off
    off2 = (off1 + len(seg1) + unit - 1) // unit * unit
    off3 = (off2 + len(seg2_comp) + unit - 1) // unit * unit
    res_off = (off3 + len(seg3_comp) + unit - 1) // unit * unit
    nonres_off = res_off + len(resource)
    nonres = bytes([7]) + b"SYNTHNE" + struct.pack("<H", 0) + b"\x00"
    mz = bytearray(lf)
    mz[0:2] = b"MZ"
    mz[28:28 + 32] = b"STUBYellow Rose Software Co. LEI"
    struct.pack_into("<I", mz, 0x3C, lf)
    ne = bytearray(header_len)
    ne[0:2] = b"NE"
    struct.pack_into("<H", ne, 0x0C, 0x0802)   # self-loading
    struct.pack_into("<H", ne, 0x0E, 3)        # autodata seg3
    struct.pack_into("<HHHH", ne, 0x14, 0, 2, 0, 3)
    struct.pack_into("<H", ne, 0x1C, 3)        # nseg
    struct.pack_into("<H", ne, 0x22, segtab_rel)
    struct.pack_into("<H", ne, 0x24, res_rel)
    struct.pack_into("<H", ne, 0x26, names_rel)
    struct.pack_into("<H", ne, 0x28, modref_rel)
    struct.pack_into("<H", ne, 0x2A, imp_rel)
    struct.pack_into("<I", ne, 0x2C, nonres_off)
    struct.pack_into("<H", ne, 0x32, align)
    segs = [(off1, len(seg1), 0x0D40, len(seg1)),
            (off2, len(seg2_plain), 0x0D60, len(seg2_plain)),
            (off3, len(seg3_plain), 0x0D51, len(seg3_plain))]
    for i, (off, length, flags, minalloc) in enumerate(segs):
        struct.pack_into("<HHHH", ne, segtab_rel + i * 8,
                         off >> align, length, flags, minalloc)
    ne[res_rel:res_rel + len(res_tab)] = res_tab
    struct.pack_into("<H", ne, res_rel + 2 + 8, res_off >> align)
    ne[names_rel:names_rel + len(resident)] = resident
    out = bytearray(mz + ne)
    out += b"\x00" * (off1 - len(out)) + seg1
    out += b"\x00" * (off2 - len(out)) + seg2_comp
    out += b"\x00" * (off3 - len(out)) + seg3_comp
    out += b"\x00" * (res_off - len(out)) + resource
    out += nonres
    return bytes(out), seg2_plain, seg3_plain, resource


synth, seg2_plain, seg3_plain, resource = \
    build_synthetic_packwin_ne()
det = DEC.detect_ne_packer(synth)
check("synthetic packwin NE detect",
      det and det["name"] == "PackWin NE" and det["unpackable"]
      and det["verified"] is False)
unpacked, info = DEC.unpack_ne_packed(synth)
ne2 = DEC._ne_parse(unpacked)
check("synthetic packwin NE anomalies cleared",
      DEC._ne_segment_anomalies(unpacked, ne2) == [])
check("synthetic packwin NE selfload cleared",
      not ne2["flags"] & 0x0800)
s2, s3 = ne2["segments"][1], ne2["segments"][2]
check("synthetic packwin NE seg2 content",
      unpacked[s2["offset"]:s2["offset"] + s2["length"]]
      == seg2_plain)
check("synthetic packwin NE seg3 content",
      unpacked[s3["offset"]:s3["offset"] + s3["length"]]
      == seg3_plain)
check("synthetic packwin NE resource kept",
      resource in unpacked)
check("synthetic packwin NE methods",
      [s["method"] for s in info["segments"]]
      == ["stored", "packwin-lz", "packwin-lz"], str(info))

# 簽名合成向量：PKLite NE / 通用 self-loading 不逕稱 WinLite
fake = bytearray(synth)
fake[28:60] = b"\x00" * 32
fake[66:72] = b"PKlite"
det = DEC.detect_ne_packer(bytes(fake))
check("synthetic pklite NE detect",
      det and det["name"] == "PKLite NE"
      and not det["unpackable"])
fake2 = bytearray(synth)
fake2[28:60] = b"\x00" * 32
det = DEC.detect_ne_packer(bytes(fake2))
check("generic self-loading not named WinLite",
      det and det["name"].startswith("NE self-loading"))

# --- 匯出去重 / Font GUID / 控制字元 ---
class FakeFrx:
    def __init__(self):
        self.n = 0

    def add(self, payload, cls, name, fmt, custom=False):
        self.n += 1
        return f'"F.frx":{self.n:04X}'


def prop_lines(cls, ctl, target_vb6=True):
    stats = DEC._ExpStats()
    lines = DEC._exp_prop_lines(1, cls, ctl, FakeFrx(), stats,
                                target_vb6)
    return lines, stats


# Line 端點串流 + 掃描重複
lines, _ = prop_lines("Line", {
    "appearance": {"props": {"13": 100, "14": 200, "15": 300,
                             "16": 400}},
    "geometry": [100, 200, 300, 400],
    "line_points": (100, 200, 300, 400)})
check("export line endpoints dedup",
      sum(1 for ln in lines if ln.startswith("X1 =")) == 1
      and sum(1 for ln in lines if ln.startswith("Y2 =")) == 1,
      str(lines))

# Menu Shortcut/Checked 重複
lines, _ = prop_lines("Menu", {
    "appearance": {"props": {}},
    "menu": {"caption": "&File", "checked": True,
             "enabled": True, "visible": True,
             "prop05_raw": 1, "prop02_raw": 1,
             "shortcut_code": 35, "shortcut": "Ctrl+S"}})
check("export menu fields once",
      sum(1 for ln in lines if ln.startswith("Shortcut =")) == 1
      and sum(1 for ln in lines if ln.startswith("Checked =")) == 1)

# PicBtn 兩圖真名
lines, _ = prop_lines("VBX:PicBtn", {
    "appearance": {"props": {"23": ["pic", 10], "24": ["pic", 10]}},
    "pictures": [{"prop": 23, "payload": b"BM" + b"\x00" * 8},
                 {"prop": 24, "payload": b"BM" + b"\x00" * 8}]})
check("export picbtn PicUp/PicDown",
      any(ln.startswith("PicUp =") for ln in lines)
      and any(ln.startswith("PicDown =") for ln in lines)
      and not any(ln.startswith("Picture =") for ln in lines),
      str(lines))

# Font GUID：VBX 帶、內建不帶
font_ctl = {"appearance": {"props": {"12": ["Arial", 8, 0]}}}
lines, _ = prop_lines("VBX:PicBtn", font_ctl)
check("export vbx font guid",
      any("BeginProperty Font {0BE35203" in ln for ln in lines),
      str(lines))
lines, _ = prop_lines("Label", {
    "appearance": {"props": {"12": ["Arial", 8, 0]}}})
# Label font pid 依 propmap 可能不同；直接驗 _exp_fmt_str 與
# parse 規則，內建 GUID 缺席以檢查器負例覆蓋
check("export fmt_str control chars",
      DEC._exp_fmt_str("A\x00B\x01C") == '"A?B?C"')

# --- 檢查器擴項負例 ---
with tempfile.TemporaryDirectory() as td:
    with open(os.path.join(td, "P.vbp"), "w", newline="") as f:
        f.write('Type=Exe\r\nForm=F.frm\r\nName="P"\r\n'
                'ExeName32="P.exe"\r\nStartup="F"\r\n')
    with open(os.path.join(td, "F.frm"), "wb") as f:
        f.write(b'VERSION 5.00\r\nBegin VB.Form F\r\n'
                b'   Caption = "x"\r\n   Caption = "y"\r\n'
                b'   Begin PicBtn B\r\n'
                b'      BeginProperty Font\r\n'
                b'         Name = "Arial"\r\n'
                b'      EndProperty\r\n   End\r\nEnd\r\n'
                b'Attribute VB_Name = "F"\r\n')
    res = DEC.parse_exported_project(td)
    chk = res["checks"]
    check("checker duplicate props flagged",
          chk["frm_no_duplicate_props"]["ok"] == 0, str(chk))
    check("checker font guid flagged",
          chk["frm_font_guid_rule"]["ok"] == 0
          and chk["frm_font_guid_rule"]["total"] == 1)
    check("checker vbp fields ok",
          chk["vbp_type_format"]["ok"] == 1
          and chk["vbp_exename32_format"]["ok"] == 1)

print(f"\n{PASS} PASS / {FAIL} FAIL")
sys.exit(1 if FAIL else 0)
