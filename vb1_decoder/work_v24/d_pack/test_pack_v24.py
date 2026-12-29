# 第二十四輪 D 測試：DOS/NE packer、KWAJ/SZDD、散裝 FRM、UPX 舊版向量
# 真樣本只靜態分析不執行；缺樣本時 skip（不假裝通過）。
import os
import struct
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vb1_decoder as v

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
PASS = FAIL = SKIP = 0


def check(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"PASS {name}")
    else:
        FAIL += 1
        print(f"FAIL {name}")


def skip(name):
    global SKIP
    SKIP += 1
    print(f"SKIP {name}（樣本不在本機）")


def reloc_plausible(out):
    mz = v._mz_fields(out)
    code = out[mz["start"]:]
    ok = 0
    for i in range(mz["reloc_count"]):
        off, seg = struct.unpack_from("<HH", out, mz["reloc_pos"] + i * 4)
        addr = seg * 16 + off
        if addr + 2 <= len(code) and \
                struct.unpack_from("<H", code, addr)[0] \
                <= len(code) // 16 + 0x100:
            ok += 1
    return ok, mz["reloc_count"]


# --- DOS packer 真樣本 ---
DOS_SAMPLES = [
    ("LZEXE", "work_v6/samples/vb2/hangem/INSTY.EXE"),
    ("LZEXE", "work_v22/c_blind/samples/G630_FONCHES2/extracted/ORDER.EXE"),
    ("LZEXE", "work_v22/c_blind/samples/G630_FONCHES2/extracted/READ.EXE"),
    ("EXEPACK", "work_v23/e_vb1_blind/samples/G630_SLOT3/extracted/SLOT.EXE"),
    ("EXEPACK", "work_v23/e_vb1_blind/samples/G630_SIMCITYW/extracted/"
                "SIMCITYW/SIMCITYW/TERRAIN.EXE"),
]
for expect, rel in DOS_SAMPLES:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        skip(f"{expect} {rel}")
        continue
    d = open(p, "rb").read()
    det = v.detect_dos_packer(d)
    check(f"{expect} 偵測 {os.path.basename(rel)}",
          det and det["name"] == expect and det["unpackable"])
    out, info = v.unpack_dos_packed(d)
    ok, tot = reloc_plausible(out)
    check(f"{expect} 解包 reloc 合理 {ok}/{tot}",
          out[:2] == b"MZ" and ok == tot)

compact = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "samples/dl/COMPACT.zip")
if os.path.exists(compact):
    with zipfile.ZipFile(compact) as z:
        for name in ("COMPACT/PKLITE.EXE", "COMPACT/PKZIP.EXE"):
            d = z.read(name)
            det = v.detect_dos_packer(d)
            out, info = v.unpack_dos_packed(d)
            ok, tot = reloc_plausible(out)
            check(f"PKLITE 解包 {name} footer 貼齊檔尾",
                  det["name"] == "PKLITE" and ok == tot
                  and info["footer_end"] == len(d))
else:
    skip("PKLITE COMPACT.zip")

# 竄改拒絕：截斷/改入口指紋不得假裝成功
p = os.path.join(ROOT, DOS_SAMPLES[1][1])
if os.path.exists(p):
    d = open(p, "rb").read()
    try:
        v.unpack_lzexe(d[:len(d) // 2])
        check("LZEXE 截斷拒絕", False)
    except ValueError:
        check("LZEXE 截斷拒絕", True)
    try:
        v.unpack_dos_packed(b"MZ" + b"\x00" * 100)
        check("非 packer 拒絕", False)
    except ValueError:
        check("非 packer 拒絕", True)

# --- NE packer 偵測（合成向量明標）---
# 合成：NE 表頭＋@66 PKlite 字串
syn = bytearray(1024)
syn[:2] = b"MZ"
struct.pack_into("<I", syn, 0x3C, 256)
syn[256:258] = b"NE"
syn[66:72] = b"PKlite"
det = v.detect_ne_packer(bytes(syn))
check("合成 NE PKLite @66 偵測（合成向量）",
      det and det["name"] == "PKLite NE" and not det["unpackable"])
syn2 = bytearray(syn)
syn2[66:72] = b"\x00" * 6
syn2[256 + 8:256 + 12] = b"TNT4"
det = v.detect_ne_packer(bytes(syn2))
check("合成 NE PKLite TNT4 偵測（合成向量）",
      det and det["name"] == "PKLite NE")

winlite = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "samples/dl/WINLITE1.ZIP")
if os.path.exists(winlite):
    with zipfile.ZipFile(winlite) as z:
        det = v.detect_ne_packer(z.read("WINLITE.EXE"))
        check("WinLite 真檔結構異常偵測（推定）",
              det and "WinLite" in det["name"])
        check("WinLite 工具 _MSTEST 無誤判",
              v.detect_ne_packer(z.read("_MSTEST.EXE")) is None)
else:
    skip("WinLite 真檔")

# --- KWAJ/SZDD ---
vb2 = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "samples/dl/en_vb2.0.exe")
if os.path.exists(vb2):
    import io
    d = open(vb2, "rb").read()
    z = zipfile.ZipFile(io.BytesIO(d[28217:]))
    raw = z.read("DISK5/PAYMENT.FR_")
    out, info = v.decompress_mscompress(raw)
    check("KWAJ method3 解壓 VB2 FRM 魔數",
          v.detect_binary_frm(out) == 2)
    scan = v.scan_format_bytes(raw, "PAYMENT.FR_")
    check("scan KWAJ 自動解壓辨識 VB2",
          scan["format"] == "KWAJ" and scan["vb_version"] == 2)
else:
    skip("KWAJ VB2 範例")

szdd = os.path.join(
    ROOT, "work_v22/c_blind/samples/Kidware210/extracted/VER.DL_")
if os.path.exists(szdd):
    out, info = v.decompress_mscompress(open(szdd, "rb").read())
    check("SZDD LZSS 解壓長度吻合表頭",
          len(out) == info["expected_len"] and out[:2] == b"MZ")
else:
    skip("SZDD 真檔")

# KWAJ method0/1 合成向量（明標合成）
for method, payload, expect in ((0, b"hello", b"hello"),
                                (1, bytes(b ^ 0xFF for b in b"hello"),
                                 b"hello")):
    hdr = b"KWAJ\x88\xf0\x27\xd1" + struct.pack("<HHH", method, 14, 0)
    out, _ = v.decompress_mscompress(hdr + payload)
    check(f"KWAJ method{method} 合成向量", out == expect)

# --- 散裝 FRM ---
check("VB2 魔數 2b80 型", v.detect_binary_frm(
    b"\xff\xcc\x2b\x80" + b"\x00" * 20) == 2)
check("VB3 魔數 2c00 型", v.detect_binary_frm(
    b"\xff\xcc\x2c\x00" + b"\x00" * 20) == 3)
for ver, rel in [(1, "work_v16/blind_vb1/samples/HA11_ZIP/extracted/HA.FRM"),
                 (3, "work_v23/e_vb1_blind/samples/AllTheTime302/"
                     "extracted/ATTSET.FRM")]:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        skip(f"VB{ver} 散裝 FRM")
        continue
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        res = v.convert_binary_frm(open(p, "rb").read(), td, "FORM")
        text = open(os.path.join(td, res["file"]), "rb").read() \
            .decode("latin1")
        parsed = v.parse_text_frm(text)
        check(f"VB{ver} 散裝 FRM 往返 {os.path.basename(rel)}",
              res["vb_version"] == ver and res["lost_props"] == 0
              and parsed.get("root") and not parsed.get("unclosed"))

# --- UPX PackHeader 舊版合成向量（明標合成，非真舊版封裝）---
# 以 v23 自製 PE 的 UPX 封裝檔改 version 欄＋修 checksum，
# 驗 parser 接受 10-12；真舊版覆蓋見 report（3.91/3.96 實測）。
upx_sample = os.path.join(
    ROOT, "work_v23/a_upx/samples/vb6like_nrv2b.exe")
if os.path.exists(upx_sample):
    d = bytearray(open(upx_sample, "rb").read())
    ph = v.find_upx_pack_header(bytes(d))
    if ph:
        for ver in (10, 11, 12):
            d2 = bytearray(d)
            d2[ph["offset"] + 4] = ver
            d2[ph["offset"] + 31] = \
                sum(d2[ph["offset"] + 4:ph["offset"] + 31]) % 251
            ph2 = v.find_upx_pack_header(bytes(d2))
            check(f"UPX PackHeader v{ver} 合成向量 parser 接受",
                  ph2 is not None and ph2["version"] == ver)
    else:
        skip("UPX 合成向量（無 PackHeader）")
else:
    skip("UPX 合成向量")

print(f"\n{PASS} PASS / {FAIL} FAIL / {SKIP} SKIP")
sys.exit(1 if FAIL else 0)
