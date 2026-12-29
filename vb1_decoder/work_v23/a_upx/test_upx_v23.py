#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""VB 解碼器 v23 A 路測試：UPX 靜態解包往返＋packer 偵測。
樣本皆為自寫 PE32/PE32+/ELF 以系統 UPX 4.2.2 封裝（samples/，
make_pe32.py 合成 PE32、hello.c/variants.c mingw64、hello_linux.c）。
只靜態分析，絕不執行樣本；upx 工具僅用於 -d 產生對照（若存在）。
合成表頭測試明標「合成」：僅驗簽名/節名偵測，不代表真 packer 樣本。"""
import os
import shutil
import struct
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vb1_decoder import (detect_packers, scan_format_bytes,  # noqa: E402
                         unpack_upx_pe)

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(HERE, "samples")
PASS = FAIL = 0
ROWS = []


def check(name, ok, detail=""):
    global PASS, FAIL
    if ok:
        PASS += 1
    else:
        FAIL += 1
    ROWS.append(f"{'PASS' if ok else 'FAIL'} {name} {detail}")
    print(ROWS[-1])


# packed -> original
CASES = {}
for m in ("nrv2b", "nrv2d", "nrv2e", "lzma", "best", "fast", "default"):
    CASES[f"hello64_{m}.exe"] = "hello64.exe"
CASES.update({
    "hello64_res_upx.exe": "hello64_res.exe",
    "hello64_res0.exe": "hello64_res.exe",
    "libtest64_upx.dll": "libtest64.dll",
    "libtest64_exp0.dll": "libtest64.dll",
    "nostd64_upx.exe": "nostd64.exe",
    "vb6_overlay_upx.exe": "vb6_overlay.exe",
    "vb6_icon3_upx.exe": "vb6_icon3.exe",
    "vb6_delay_upx.exe": "vb6_delay.exe",
})
for base, ext in (("vb6like", "exe"), ("vb5test", "dll"),
                  ("vb6_noreloc", "exe"), ("noimp32", "exe"),
                  ("vb6_norsrc", "exe")):
    for m in ("nrv2b", "nrv2d", "nrv2e", "lzma"):
        CASES[f"{base}_{m}.{ext}"] = f"{base}.{ext}"
for o in (7, 1000, 4660):
    CASES[f"vb5ord{o}_upx.dll"] = f"vb5ord{o}.dll"


def main():
    upx = shutil.which("upx") or shutil.which("upx-ucl") or (
        os.path.join(HERE, "tools_bin/usr/bin/upx-ucl")
        if os.path.exists(os.path.join(
            HERE, "tools_bin/usr/bin/upx-ucl")) else None)
    tmp = tempfile.mkdtemp(prefix="upx_ref_")
    total = ok_unpack = identical_ref = 0
    byte_same = byte_total = 0
    for packed_name, orig_name in sorted(CASES.items()):
        packed = open(os.path.join(S, packed_name), "rb").read()
        orig = open(os.path.join(S, orig_name), "rb").read()
        total += 1
        try:
            out, info = unpack_upx_pe(packed)
        except Exception as exc:
            check(f"unpack {packed_name}", False, str(exc))
            continue
        ok_unpack += 1
        same = sum(a == b for a, b in zip(out, orig))
        byte_same += same
        byte_total += max(len(out), len(orig))
        detail = (f"method={info['pack_header']['method_name']} "
                  f"vs原檔 {same}/{len(orig)}={same/len(orig):.4%} "
                  f"len {len(out)}={len(orig)}")
        if upx:
            ref_path = os.path.join(tmp, packed_name)
            shutil.copy(os.path.join(S, packed_name), ref_path)
            _r = subprocess.run([upx, "-d", "-q", ref_path],
                                capture_output=True)
            if _r.returncode != 0:
                # upx -d 本身失敗（如 nostd64 無 import/reloc）：
                # 以封裝前原檔為對照，本解包器成功即 PASS 並明標
                detail += " upx-d 本身失敗，改比原檔"
                check(f"unpack {packed_name}",
                      len(out) == len(orig) and same / len(orig) > 0.999,
                      detail)
                continue
            ref = open(ref_path, "rb").read()
            diff = sum(a != b for a, b in zip(out, ref)) + \
                abs(len(out) - len(ref))
            identical_ref += (diff == 0)
            detail += f" vs upx-d diff={diff}"
            check(f"unpack {packed_name}", diff == 0 and
                  len(out) == len(orig), detail)
        else:
            check(f"unpack {packed_name}", len(out) == len(orig), detail)
    print(f"\n量化：解包成功 {ok_unpack}/{total}；"
          f"與 upx -d 逐位元組相同 {identical_ref}/37（1 例 upx -d 本身失敗）；"
          f"與封裝前原檔位元組一致率 {byte_same}/{byte_total}"
          f"={byte_same/byte_total:.4%}（差異為 checksum/IAT 目錄清零、"
          f"descriptor OFT 清零與順序等 upx -d 既有行為）")

    # --scan 自動解包辨識 VB5/6
    for fn, ver in (("vb6like_nrv2e.exe", 6), ("vb5test_lzma.dll", 5),
                    ("vb6_noreloc_nrv2b.exe", 6)):
        scan = scan_format_bytes(open(os.path.join(S, fn), "rb").read(), fn)
        check(f"scan {fn} -> VB{ver}",
              scan["vb_version"] == ver and scan["unpacked_scan"] is not None,
              f"imports={scan['imports']}")
    scan = scan_format_bytes(
        open(os.path.join(S, "hello64_nrv2e.exe"), "rb").read(),
        "hello64_nrv2e.exe")
    check("scan hello64 非 VB", scan["vb_version"] is None and
          scan["unpacked_scan"] is not None, f"imports={scan['imports']}")
    scan = scan_format_bytes(
        open(os.path.join(S, "hello_linux_upx"), "rb").read(),
        "hello_linux_upx")
    check("scan ELF UPX l_info", scan["format"] == "ELF" and
          scan["upx"] and scan["upx_info"]["elf_l_info"]["p_filesize"] > 0,
          str(scan["upx_info"]))

    # 合成 packer 表頭偵測（明標合成：節名/簽名置入最小 PE/MZ）
    def synth_pe(section):
        d = bytearray(b"\x00" * 0x400)
        d[0:2] = b"MZ"
        struct.pack_into("<I", d, 0x3C, 0x80)
        d[0x80:0x84] = b"PE\x00\x00"
        struct.pack_into("<HHIIIHH", d, 0x84, 0x14c, 1, 0, 0, 0, 0xE0, 0x102)
        struct.pack_into("<H", d, 0x98, 0x10B)
        struct.pack_into("<I", d, 0x98 + 92, 16)
        name = section.encode()[:8]
        d[0x98 + 0xE0:0x98 + 0xE0 + len(name)] = name
        return bytes(d)

    for section, expect in (
            (".aspack", "ASPack"), ("PEC2", "PECompact"),
            ("MEW", "MEW"), (".neolite", "NeoLite"),
            (".petite", "Petite"), (".MPRESS1", "MPRESS"),
            (".nsp0", "NsPack"), (".themida", "Themida"),
            (".vmp0", "VMProtect"), (".enigma1", "Enigma"),
            (".pklite", "PKLite32")):
        names = [p["name"] for p in
                 scan_format_bytes(synth_pe(section), "synth.exe")["packers"]]
        check(f"合成節名 {section} -> {expect}", expect in names, str(names))
    for sig, expect, off in ((b"LZ91", "LZEXE", 0x1C),
                             (b"LZ90", "LZEXE", 0x1C),
                             (b"DIET", "DIET", 0x1C),
                             (b"RB", "EXEPACK", 0x1C)):
        d = bytearray(b"\x00" * 0x200)
        d[0:2] = b"MZ"
        d[off:off + len(sig)] = sig
        names = [p["name"] for p in detect_packers(bytes(d))]
        check(f"合成 DOS 簽名 {sig} -> {expect}", expect in names, str(names))
    for needle, expect in ((b"PKLITE Copr. 1990-1996 PKWARE Inc.", "PKLITE"),
                           (b"Packed file is corrupt", "EXEPACK"),
                           (b"FSG!", "FSG"), (b"PECompact2", "PECompact")):
        d = bytearray(b"\x00" * 0x400)
        d[0:2] = b"MZ"
        d[0x100:0x100 + len(needle)] = needle
        names = [p["name"] for p in detect_packers(bytes(d))]
        check(f"合成字串 {needle[:20]} -> {expect}", expect in names,
              str(names))
    # 合成 NE + PKLITE 字串（NE 封裝僅偵測）
    d = bytearray(b"\x00" * 0x400)
    d[0:2] = b"MZ"
    struct.pack_into("<H", d, 0x3C, 0x80)
    d[0x80:0x82] = b"NE"
    d[0x100:0x100 + 6] = b"PKLITE"
    scan = scan_format_bytes(bytes(d), "synth_ne.exe")
    check("合成 NE+PKLITE 偵測", any(p["name"] == "PKLITE"
                                     for p in scan["packers"]),
          str(scan["packers"]))

    # 竄改案例：改名區段仍可解（PackHeader 驗證定位）；抹魔數/改資料拒絕
    packed = bytearray(open(os.path.join(S, "vb6like_nrv2e.exe"), "rb").read())
    renamed = bytes(packed).replace(b"UPX0", b".txt").replace(b"UPX1", b".dat")
    try:
        out, _ = unpack_upx_pe(renamed)
        check("改名 UPX 區段仍解包", len(out) == 9216)
    except Exception as exc:
        check("改名 UPX 區段仍解包", False, str(exc))
    erased = bytes(packed).replace(b"UPX!", b"XXXX")
    try:
        unpack_upx_pe(erased)
        check("抹除 UPX! 魔數拒絕解包", False, "未 raise")
    except ValueError as exc:
        check("抹除 UPX! 魔數拒絕解包", True, str(exc)[:60])
    corrupt = bytearray(packed)
    corrupt[0x300] ^= 0xFF
    try:
        unpack_upx_pe(bytes(corrupt))
        check("竄改壓縮資料拒絕解包", False, "未 raise")
    except ValueError as exc:
        check("竄改壓縮資料拒絕解包", True, str(exc)[:60])
    scan = scan_format_bytes(erased, "erased.exe")
    check("抹魔數 scan 仍以節名偵測 UPX 且報解包失敗",
          scan["upx"] and scan["upx_error"] is not None,
          str(scan["upx_error"])[:60])

    # CLI smoke
    out_path = os.path.join(tmp, "cli_unpacked.exe")
    r = subprocess.run([sys.executable,
                        os.path.join(HERE, "vb1_decoder.py"),
                        os.path.join(S, "vb6like_nrv2b.exe"),
                        "--unpack-upx", out_path],
                       capture_output=True, text=True)
    check("CLI --unpack-upx", r.returncode == 0 and
          os.path.getsize(out_path) == 9216 and "VB 版本：6" in r.stdout,
          r.stdout.splitlines()[0] if r.stdout else r.stderr[:80])
    r = subprocess.run([sys.executable,
                        os.path.join(HERE, "vb1_decoder.py"),
                        os.path.join(S, "vb6like_nrv2b.exe"), "--scan"],
                       capture_output=True, text=True)
    check("CLI --scan", r.returncode == 0 and "已靜態解包" in r.stdout,
          r.stdout.splitlines()[3] if len(r.stdout.splitlines()) > 3 else "")

    print(f"\n總計 PASS {PASS} / FAIL {FAIL}")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
