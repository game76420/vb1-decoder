#!/usr/bin/env python3
"""v30-C NE patch 套用腳本（只改本目錄 vb1_decoder.py 副本）。
1) Shrinker 資源尾段搬移（CHINASOL/chsol 真樣本佈局）
2) WinLite boilerplate 識別 + winlite_layout 靜態佈局/卡點
3) MSLANGLOAD self-loading 非 packer 分類
樣本只靜態分析、絕不執行。"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "vb1_decoder.py")
s = open(P, encoding="utf-8").read()

def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)

# --- 1) Shrinker 資源守衛 -> 資源表解析（搬移在段尾處理） ---
rep('''    first_off = min(s["offset"] for s in segs)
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
''', '''    first_off = min(s["offset"] for s in segs)
    # 資源表解析。空資源表時 resource_tab 指向 resident name 表
    # （SHRINK16 實證：兩者同為 lf+0x70），須跳過不可誤解析
    # 名字表。資源資料在 segment 區之後者（第三十輪 C 真樣本
    # CHINASOL.EXE 30 筆、chsol.dll 81 筆）於重建時整段搬移
    # 並更新 sector；與 segment 交錯者明標未驗證。
    res_entries = []
    res_data_off = None
    rshift = 0
    if ne["resource_tab"] and not (
            ne.get("resident_tab")
            and ne["resource_tab"] >= ne["resident_tab"]):
        if ne["resource_tab"] >= first_off:
            raise ValueError(
                "Shrinker NE 資源表不在 prefix 內（佈局未驗證，明標）")
        p = ne["resource_tab"]
        if p + 2 <= len(data):
            rshift = struct.unpack_from("<H", data, p)[0]
            p += 2
            while p + 8 <= len(data):
                rtype, rcount = struct.unpack_from("<HH", data, p)
                p += 8
                if rtype == 0:
                    break
                for _ in range(rcount):
                    if p + 12 > len(data):
                        raise ValueError("Shrinker NE 資源表截斷")
                    sector = struct.unpack_from("<H", data, p)[0]
                    if sector:
                        res_entries.append((p, sector << rshift))
                        res_data_off = min(
                            res_data_off or 1 << 62, sector << rshift)
                    p += 12
''')

rep('''    trailer = data[seg_end_max:] if seg_end_max < len(data) else b""
    out += trailer
    flags = struct.unpack_from("<H", out, ne["lf"] + 0x0C)[0]
    struct.pack_into("<H", out, ne["lf"] + 0x0C, flags & ~0x0800)
    info = {"name": "Shrinker NE", "segments": seg_info,
            "trailer_bytes": len(trailer),''',
'''    resources_moved = 0
    if res_data_off is not None and res_data_off >= first_off:
        if res_data_off < seg_end_max:
            raise ValueError(
                "Shrinker NE 資源資料與 segment 交錯"
                "（佈局未驗證，明標）")
        # 資源尾段（資源資料起至 EOF，含其後 trailer）整段搬移；
        # 起點對齊 max(segment unit, resource shift) 使 sector
        # 更新精確（CHINASOL rshift=8/align=8、chsol 皆 4）。
        res_align = max(unit, 1 << rshift)
        while len(out) % res_align:
            out.append(0)
        delta = len(out) - res_data_off
        trailer = data[res_data_off:]
        out += trailer
        for entry_pos, old_off in res_entries:
            new_off = old_off + delta
            if new_off % (1 << rshift):
                raise ValueError(
                    "Shrinker NE 資源 sector 對齊不精確（明標）")
            struct.pack_into("<H", out, entry_pos,
                             new_off >> rshift)
            resources_moved += 1
        nro = ne["nonresident_off"]
        if nro and nro >= res_data_off:
            struct.pack_into("<I", out, ne["lf"] + 0x2C,
                             nro + delta)
        elif nro and nro >= first_off:
            end = nro
            while end < len(data) and data[end]:
                end += 1 + data[end] + 2
            struct.pack_into("<I", out, ne["lf"] + 0x2C, len(out))
            out += data[nro:end]
    else:
        trailer = data[seg_end_max:] if seg_end_max < len(data) else b""
        out += trailer
    flags = struct.unpack_from("<H", out, ne["lf"] + 0x0C)[0]
    struct.pack_into("<H", out, ne["lf"] + 0x0C, flags & ~0x0800)
    info = {"name": "Shrinker NE", "segments": seg_info,
            "trailer_bytes": len(trailer),
            "resources_moved": resources_moved,''')

# --- 2) unpack_ne_packed: MSLANGLOAD 非封裝明標 ---
rep('''    if det and not det.get("unpackable"):
        raise ValueError(f"{det['name']} segment 格式未解，"
                         "僅偵測未解包（明標）")''',
'''    if det and not det.get("unpackable"):
        if det.get("packer") is False:
            raise ValueError(f"{det['name']} 為非封裝 self-loading，"
                             "segment 為 stored 佈局、不需解包（明標）")
        raise ValueError(f"{det['name']} segment 格式未解，"
                         "僅偵測未解包（明標）")''')

# --- 3) detect: MSLANGLOAD 分類 + WinLite boilerplate/identity 證據 ---
rep('''        if b"SHRINKER:" in _seg1:
            return {"name": "Shrinker NE",''',
'''        if b"MSLANGLOAD" in _seg1:
            # Microsoft FORTRAN APPLOADER __MSLANGLOAD：Win3.0
            # huge static data 自訂 loader，非 packer（公開 LINK
            # 文件 APPLOADER 條目）；真樣本 winfit.dll segment
            # length~=minalloc、stored 佈局、無封裝異常。
            return {"name": "NE self-loading（MSLANGLOAD）",
                    "evidence": "self-loading + seg1 MSLANGLOAD 字串"
                                "（MS FORTRAN APPLOADER，非 packer；"
                                "segment stored 佈局）",
                    "unpackable": False, "verified": True,
                    "packer": False, **base}
        if b"SHRINKER:" in _seg1:
            return {"name": "Shrinker NE",''')

rep('''    if selfload:
        named = b"WinLite" in data or b"Rosenthal" in data
        return {"name": "WinLite" if named
                else "NE self-loading（推定 packer）",
                "evidence": "flags 0x0800 self-loading"
                            f"（seg1 版本位元組 "
                            f"{selfload['version_bytes']!r}、"
                            f"BootApp={selfload['boot_app']}、"
                            f"LoadAppSeg={selfload['load_app_seg']}、"
                            "EntryAddrProc="
                            f"{selfload['entry_addr_proc']}）"
                            + ("；segment 異常：" + "；".join(anomaly[:4])
                               if anomaly else "")
                            + "；segment LZ 格式未解，僅偵測",
                "unpackable": False, **base}''',
'''    if selfload:
        _s1 = ne["segments"][0]
        _seg1 = data[_s1["offset"]:_s1["offset"] + _s1["length"]] \\
            if _s1["offset"] else b""
        # WinLite boilerplate（公開 fileformats 條目：至少部分
        # 封裝檔 seg1 以此 12 byte 起頭；真樣本 WINLITE.EXE 同）
        boiler = _seg1[:12] == bytes(
            [0x41, 0x30, 0xC3, 0x17, 0xFF, 0xFF,
             0x00, 0x00, 0xFF, 0xFF, 0x00, 0x00])
        named = boiler or b"WinLite" in data or b"Rosenthal" in data
        # identity byte 序長段（enc[i]==i&0xFF）：Virus Armor
        # INT3 逐 byte 解密 loader 之加密區特徵（WINLITE.EXE
        # 0x58..0x715 共 1,726B）；僅作證據標記、推定。
        _run = _best = 0
        for _i, _b in enumerate(_seg1):
            _run = _run + 1 if _b == (_i & 0xFF) else 0
            _best = max(_best, _run)
        return {"name": "WinLite" if named
                else "NE self-loading（推定 packer）",
                "evidence": "flags 0x0800 self-loading"
                            f"（seg1 版本位元組 "
                            f"{selfload['version_bytes']!r}、"
                            f"BootApp={selfload['boot_app']}、"
                            f"LoadAppSeg={selfload['load_app_seg']}、"
                            "EntryAddrProc="
                            f"{selfload['entry_addr_proc']}）"
                            + ("；WinLite boilerplate@seg1+0"
                               if boiler else "")
                            + (f"；identity 加密區 {_best}B"
                               "（Virus Armor INT3 解密推定）"
                               if _best >= 256 else "")
                            + ("；segment 異常：" + "；".join(anomaly[:4])
                               if anomaly else "")
                            + "；segment LZ 格式未解，僅偵測",
                "unpackable": False, **base}''')

# --- 4) winlite_layout helper（插在 detect_ne_packer 之後） ---
anchor = "\n\n# --- LZEXE 解包"
helper = '''

def winlite_layout(data):
    """WinLite NE 靜態佈局盤點（不解包、不執行樣本）。

    segment length/minalloc 為解壓後長度，檔案內為封裝態；
    封裝範圍以次一 segment/資源/EOF 邊界推定（reloc 表與
    串流終點在加密 loader 內、邊界內含 reloc/checksum 與否
    未證實，明標）。回 dict 或 None（非 WinLite 偵測）。"""
    det = detect_ne_packer(data)
    if not det or det["name"] != "WinLite":
        return None
    ne = _ne_parse(data)
    res = []
    res_off = None
    if ne["resource_tab"] and not (
            ne.get("resident_tab")
            and ne["resource_tab"] >= ne["resident_tab"]):
        p = ne["resource_tab"]
        if p + 2 <= len(data):
            rshift = struct.unpack_from("<H", data, p)[0]
            p += 2
            while p + 8 <= len(data):
                rtype, rcount = struct.unpack_from("<HH", data, p)
                p += 8
                if rtype == 0:
                    break
                for _ in range(rcount):
                    if p + 12 > len(data):
                        break
                    sector, rlen, rflags, rid = struct.unpack_from(
                        "<HHHH", data, p)
                    if sector:
                        res.append({"type": rtype, "id": rid,
                                    "offset": sector << rshift,
                                    "length": rlen << rshift,
                                    "flags": rflags})
                        res_off = min(res_off or 1 << 62,
                                      sector << rshift)
                    p += 12
    bounds = sorted({s["offset"] for s in ne["segments"]
                     if s["offset"]}
                    | ({res_off} if res_off else set())
                    | {len(data)})
    segs = []
    for seg in ne["segments"]:
        boundary = min([o for o in bounds if o > seg["offset"]]
                       or [len(data)]) if seg["offset"] else None
        segs.append({
            "index": seg["index"], "offset": seg["offset"],
            "declared_length": seg["length"],
            "minalloc": seg["minalloc"], "flags": seg["flags"],
            "file_space_inferred":
                (boundary - seg["offset"]) if boundary else None,
            "boundary_inferred": boundary})
    return {"name": "WinLite", "file_bytes": len(data),
            "segments": segs, "resources": res,
            "resource_data_off": res_off,
            "self_loading": det["self_loading"],
            "anomalies": det["anomalies"],
            "blockers": [
                "segment LZ77 token 格式未證實（公開文件僅稱 "
                "LZ77 sliding dictionary）",
                "封裝串流終點/reloc 表位置在加密 loader 內",
                "loader 本體 INT3 逐 byte 解密（Virus Armor "
                "推定），靜態轉寫未完成、不模擬執行",
                "僅 1 支真樣本且疑含 Virus Armor，無 plain "
                "WinLite 樣本對照"]}
'''
assert s.count(anchor) == 1
s = s.replace(anchor, helper + anchor)
open(P, "w", encoding="utf-8").write(s)
print("patched", P, len(s))
