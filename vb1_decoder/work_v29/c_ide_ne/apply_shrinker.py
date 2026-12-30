#!/usr/bin/env python3
"""v29-C Shrinker NE 解包套用腳本（只改同目錄副本 vb1_decoder.py）。
格式證據：SHRINK16.DLL seg1 loader 靜態反組譯（v28 shrink_*_dis.txt
+ v29 補 0x552/0xb4c 核心）：LoadAppSeg 0x154 對 flags bit3(0x8)
segment 呼叫 0x552 解壓、其餘 stored 直讀；解壓核心 0xb4c 為
DEFLATE（RFC1951）：BFINAL 1bit + BTYPE 2bit（0 stored/1 fixed/
2 dynamic/3 錯誤）、fixed 表 288 litlen（8x144,9x112,7x24,8x8）
+32 distx5、dynamic HLIT 5bit+257/HDIST 5bit+1/HCLEN 4bit+4、
code-length 順序 16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15、
repeat 16/17/18 extra 2/3/7、length 符號 257..285 extra 表、
dist 符號 extra 表、stored LEN/NLEN 補數檢查。位元流 LSB-first。
真樣本驗證：4 封裝 segment raw DEFLATE 精確消耗、輸出恰等 alloc。
reloc：segment 資料後 count+標準 8byte 記錄、無 XOR（v28 證據）。
樣本只靜態分析、未執行。"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "vb1_decoder.py")
s = open(P, encoding="utf-8").read()

NEW = '''

# --- Shrinker NE 解包（第二十九輪 C） ---------------------------------------
# 格式依據：SHRINK16.DLL seg1 loader 靜態反組譯逐段對照 DEFLATE
# （RFC1951）常數：LoadAppSeg(0x154) flags bit3=0x8 為封裝標記、
# 呼叫 0x552；核心 0xb4c BFINAL+BTYPE（0 stored/1 fixed/2 dynamic/
# 3 錯誤）、fixed litlen 288（8x144+9x112+7x24+8x8）/dist 32x5、
# dynamic HLIT+257/HDIST+1/HCLEN+4、CL 順序
# 16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15、repeat 16/17/18、
# length/dist extra 表皆與 DEFLATE 一致；位元流 LSB-first。
# 即封裝 segment 資料 = raw DEFLATE 串流（無 zlib 表頭/adler）。
# 真樣本 SHRINK16.DLL：seg2/3/4/6 精確消耗、輸出恰等 alloc；
# seg5 無 bit3 為 stored。reloc 在 segment 資料後 count+標準記錄、
# 無 XOR（loader 100 筆分塊讀入）。輸出不足 alloc 時 loader 零填，
# 重建 segment 長度取實際輸出、minalloc 不變。產出供靜態分析，
# 不保證可執行，明標。loader segment 保留、self-loading 清除、
# 封裝 bit3 清除。


def unpack_shrinker_ne(data):
    """Shrinker NE 靜態解包。回 (bytes, info)。"""
    ne = _ne_parse(data)
    if ne is None:
        raise ValueError("不是 NE 檔")
    det = detect_ne_packer(data)
    if not det or det["name"] != "Shrinker NE":
        raise ValueError("不是 Shrinker NE 封裝檔（簽名不符）")
    segs = [s for s in ne["segments"] if s["offset"]]
    if not segs:
        raise ValueError("Shrinker NE 無 segment 資料")
    first_off = min(s["offset"] for s in segs)
    # 資源資料須在 prefix 內（真樣本佈局）；否則明標未驗證。
    # 空資源表時 resource_tab 指向 resident name 表（SHRINK16
    # 實證：兩者同為 lf+0x70），須跳過不可誤解析名字表。
    if ne["resource_tab"] and not (
            ne.get("resident_tab")
            and ne["resource_tab"] >= ne["resident_tab"]):
        p = ne["resource_tab"]
        if p + 2 <= len(data):
            rshift = struct.unpack_from("<H", data, p)[0]
            p += 2
            while p + 8 <= len(data):
                rtype, rcount = struct.unpack_from("<HH", data, p)
                if rtype == 0:
                    break
                p += 8
                for _ in range(rcount):
                    if p + 12 > len(data):
                        break
                    sector = struct.unpack_from("<H", data, p)[0]
                    if sector and (sector << rshift) >= first_off:
                        raise ValueError(
                            "Shrinker NE 資源資料不在 prefix 內"
                            "（佈局未驗證，明標）")
                    p += 12
    align = ne["align"]
    unit = 1 << align
    out = bytearray(data[:first_off])
    seg_info = []
    seg_end_max = first_off
    for seg in ne["segments"]:
        alloc = seg["minalloc"] or 0x10000
        if not seg["offset"] or not seg["length"]:
            struct.pack_into("<HH", out,
                             ne["segtab"] + (seg["index"] - 1) * 8,
                             0, 0)
            seg_info.append({"index": seg["index"],
                             "method": "empty", "bytes": 0,
                             "alloc": alloc})
            continue
        sd = data[seg["offset"]:seg["offset"] + seg["length"]]
        if len(sd) < seg["length"]:
            raise ValueError(f"seg{seg['index']} 資料截斷")
        reloc = b""
        nrel = 0
        table_end = seg["offset"] + seg["length"]
        if seg["flags"] & 0x0100:
            if table_end + 2 > len(data):
                raise ValueError(f"seg{seg['index']} reloc 表截斷")
            nrel = struct.unpack_from("<H", data, table_end)[0]
            raw = data[table_end + 2:table_end + 2 + nrel * 8]
            if len(raw) < nrel * 8:
                raise ValueError(f"seg{seg['index']} reloc 表截斷")
            table_end += 2 + nrel * 8
            reloc = data[seg["offset"] + seg["length"]:table_end]
        seg_end_max = max(seg_end_max, table_end)
        if seg["index"] == 1 or not seg["flags"] & 0x0008:
            plain, method, consumed = sd, "stored", len(sd)
            unused = 0
        else:
            dobj = zlib.decompressobj(-15)
            try:
                plain = dobj.decompress(sd, alloc + 1)
            except zlib.error as e:
                raise ValueError(
                    f"seg{seg['index']} DEFLATE 解壓失敗：{e}"
                    "（格式不符，明標）")
            if not dobj.eof:
                raise ValueError(
                    f"seg{seg['index']} DEFLATE 串流未結束"
                    "（截斷，明標）")
            if len(plain) > alloc:
                raise ValueError(
                    f"seg{seg['index']} 解壓輸出 {len(plain)} "
                    f"超過 alloc {alloc}（格式不符，明標）")
            unused = len(dobj.unused_data)
            consumed = len(sd) - unused
            method = "shrinker-deflate"
        while len(out) % unit:
            out.append(0)
        seg_off = len(out)
        out += plain
        out += reloc
        struct.pack_into("<HH", out,
                         ne["segtab"] + (seg["index"] - 1) * 8,
                         seg_off >> align, len(plain) & 0xFFFF)
        # 清除封裝標記 bit3（解包後 segment 為 stored）
        _fl = struct.unpack_from(
            "<H", out, ne["segtab"] + (seg["index"] - 1) * 8 + 4)[0]
        struct.pack_into("<H", out,
                         ne["segtab"] + (seg["index"] - 1) * 8 + 4,
                         _fl & ~0x0008)
        seg_info.append({"index": seg["index"], "method": method,
                         "compressed": seg["length"],
                         "bytes": len(plain), "alloc": alloc,
                         "relocs": nrel,
                         "stream_consumed": consumed,
                         "stream_exact": consumed == len(sd),
                         "unused_tail": unused})
    trailer = data[seg_end_max:] if seg_end_max < len(data) else b""
    out += trailer
    flags = struct.unpack_from("<H", out, ne["lf"] + 0x0C)[0]
    struct.pack_into("<H", out, ne["lf"] + 0x0C, flags & ~0x0800)
    info = {"name": "Shrinker NE", "segments": seg_info,
            "trailer_bytes": len(trailer),
            "self_loading_cleared": bool(flags & 0x0800),
            "loader_segment_retained": True,
            "packed_flag_cleared": True,
            "verified": "true-sample"}
    return bytes(out), info

'''

anchor = "\n\ndef unpack_ne_packed(data):"
assert s.count(anchor) == 1
s = s.replace(anchor, NEW + "\ndef unpack_ne_packed(data):")

# dispatch
old = '''    if det and det["name"] == "PKLite NE":
        return unpack_pklite_ne(data)'''
new = old + '''
    if det and det["name"] == "Shrinker NE":
        return unpack_shrinker_ne(data)'''
assert s.count(old) == 1
s = s.replace(old, new)

# docstring / detect updates
s = s.replace(
    "    WinLite/Shrinker NE 格式未解：解壓不符即 raise 明標，",
    "    WinLite NE 格式未解：解壓不符即 raise 明標，")
old = '''    - Shrinker NE：self-loading + seg1 內 "SHRINKER:"
      loader 字串（第二十六輪 D 真樣本 SHRINK16.DLL；
      SHR3@48 為 DOS 型證據）。segment 格式未解，僅偵測。'''
new = '''    - Shrinker NE：self-loading + seg1 內 "SHRINKER:"
      loader 字串（第二十六輪 D 真樣本 SHRINK16.DLL；
      SHR3@48 為 DOS 型證據）。第二十九輪 C loader 反組譯
      證實 segment=raw DEFLATE、flags bit3 封裝標記，
      真樣本解包驗證。'''
assert s.count(old) == 1
s = s.replace(old, new)

old = '''            return {"name": "Shrinker NE",
                    "evidence": "self-loading + seg1 SHRINKER: "
                                "loader 字串（真樣本證實；"
                                "segment 格式未解，僅偵測）",
                    "unpackable": False, **base}'''
new = '''            return {"name": "Shrinker NE",
                    "evidence": "self-loading + seg1 SHRINKER: "
                                "loader 字串（真樣本證實；"
                                "第二十九輪 C DEFLATE 解包驗證）",
                    "unpackable": True, "verified": True, **base}'''
assert s.count(old) == 1
s = s.replace(old, new)
open(P, "w", encoding="utf-8").write(s)
print("ok")


# _ne_parse 補 resident_tab + PKLite 空資源表同 guard
s2 = open(P, encoding="utf-8").read()
old = '"resource_tab": lf + u(0x24) if u(0x24) else None,'
new = old + "\n            \"resident_tab\": lf + u(0x26) if u(0x26) else None,"
assert s2.count(old) == 1
s2 = s2.replace(old, new)
old = """    # 資源資料須在 prefix 內（真樣本佈局）；否則明標未驗證
    if ne["resource_tab"]:"""
# PKLite 段（第一處）與 Shrinker 段已含 guard，僅剩 PKLite 一處
assert s2.count(old) == 1, s2.count(old)
s2 = s2.replace(old, """    # 資源資料須在 prefix 內（真樣本佈局）；否則明標未驗證。
    # 空資源表 resource_tab 指向 resident 表時跳過（v29-C）。
    if ne["resource_tab"] and not (
            ne.get("resident_tab")
            and ne["resource_tab"] >= ne["resident_tab"]):""")
open(P, "w", encoding="utf-8").write(s2)
print("ok2")
