#!/usr/bin/env python3
"""v28-C 副本套用：PKLite NE segment 解包（loader 反組譯轉寫）。"""
import io, sys
path = sys.argv[1] if len(sys.argv) > 1 else "vb1_decoder.py"
src = io.open(path, encoding="utf-8").read()

PKLITE = '''
# --- PKLite NE（PKWARE PKLITE 2.01 Windows）解包 ------------------------
# 第二十八輪 C：seg1 loader 靜態反組譯轉寫（PKUNINST.EXE loader，
# BootApp=0x87、LoadAppSeg=0x1bb、解壓常式 0x591；樣本只靜態
# 分析、未執行）。格式事實（真樣本 PKUNINST/PKZIPW/pk250w16
# SFX 共 3 支、封裝 segment 18 支全數精確消耗驗證）：
# - segment length==minalloc 者 stored 原樣；否則首 byte
#   0x80|n，隨後 n byte 為解壓後 append 的暫存尾（真樣本
#   n=0，n>0 僅合成測試覆蓋，明標）。
# - LZ 串流：u16 flag word MSB-first 與資料 byte 交錯，flag
#   用盡時在讀資料 byte 之前先 reload 下一 flag word（loader
#   行為，編碼佈局如此）；bit1=literal（byte 取反 ~b）；
#   bit0=copy，長度/距離高位為 loader 內 cmp 階梯碼樹
#   （長度 2..36、byte+0x24、byte=0 結束；距離=(dh<<8|dl)+1，
#   dh 階梯碼或 0）。
# - reloc 表在 segment 資料後（檔案佈局）：u16 count +
#   count*8 byte，每 u16 XOR 0x4e54（"NT"）後為標準 NE
#   reloc 記錄；loader seg1 自身 reloc 表不 XOR。
# - 重建：prefix（含資源/nonresident，樣本佈局）+ 解壓
#   segments + 標準 reloc 表 + trailer（overlay）+ 清
#   self-loading；loader segment 保留，@66 版權字串與
#   TNT4@NE+8 保留未清（靜態分析用，不保證可執行，明標）。
#   資源資料不在 prefix 內之佈局未驗證，raise 明標不硬做。

class _PkNeBits:
    """PKLite NE LZ 位元流（flag word 用盡先 reload 再讀資料）。"""

    def __init__(self, data, pos):
        self.data = data
        self.pos = pos
        self.word = self._u16()
        self.left = 16

    def _u16(self):
        if self.pos + 2 > len(self.data):
            raise ValueError("PKLite NE LZ flag word 截斷")
        w = struct.unpack_from("<H", self.data, self.pos)[0]
        self.pos += 2
        return w

    def bit(self):
        b = (self.word >> 15) & 1
        self.word = (self.word << 1) & 0xFFFF
        self.left -= 1
        if self.left == 0:
            self.word = self._u16()
            self.left = 16
        return b

    def byte(self):
        if self.pos >= len(self.data):
            raise ValueError("PKLite NE LZ data 截斷")
        b = self.data[self.pos]
        self.pos += 1
        return b


def _pklite_ne_decompress(sd, alloc):
    """解壓單一 PKLite NE segment 資料 sd（不含 reloc 表）。
    回 (plain, consumed, saved_n)。串流須精確消耗 sd，
    輸出+暫存尾不得超過 alloc，否則 raise 明標。"""
    if not sd or not sd[0] & 0x80:
        raise ValueError("PKLite NE segment 首 byte 非 0x80|n"
                         "（格式未解型式，明標）")
    saved_n = sd[0] & 0x7F
    if 1 + saved_n > len(sd):
        raise ValueError("PKLite NE segment 暫存尾截斷")
    saved = sd[1:1 + saved_n]
    r = _PkNeBits(sd, 1 + saved_n)
    out = bytearray(alloc)
    oi = 0
    while True:
        if r.bit() == 1:  # literal，取反
            if oi >= alloc:
                raise ValueError("PKLite NE LZ 輸出超出 alloc")
            out[oi] = r.byte() ^ 0xFF
            oi += 1
            continue
        # copy 長度碼樹（loader 0x60f-0x676 cmp 階梯轉寫）
        cl = r.bit()
        cl = (cl << 1) | r.bit()
        if cl == 2:
            length = 2
        elif cl == 3:
            length = 3
        else:
            cl = (cl << 1) | r.bit()
            if cl == 0:
                length = 4
            else:
                cl = (cl << 1) | r.bit()
                if cl >= 5:
                    length = cl
                else:
                    cl = (cl << 1) | r.bit()
                    if cl <= 6:
                        length = cl + 4
                    else:
                        cl = (cl << 1) | r.bit()
                        if cl > 16:
                            v = cl
                            for _ in range(3):
                                v = ((v << 1) | r.bit()) & 0xFF
                            length = v - 0x7B
                        elif cl == 16:
                            b = r.byte()
                            if b == 0:  # 結束標記
                                if r.pos != len(sd):
                                    raise ValueError(
                                        "PKLite NE LZ 串流未精確"
                                        f"消耗（{r.pos}/{len(sd)}）")
                                if oi + saved_n > alloc:
                                    raise ValueError(
                                        "PKLite NE 輸出+暫存尾"
                                        "超出 alloc")
                                out[oi:oi + saved_n] = saved
                                return (bytes(out[:oi + saved_n]),
                                        r.pos, saved_n)
                            length = b + 0x24
                        else:
                            length = cl - 3
        # 距離高位 dh 碼樹（loader 0x676-0x6c4；len2 時 dh=0）
        dh = 0
        if length != 2 and r.bit() == 1:
            for _ in range(3):
                dh = ((dh << 1) | r.bit()) & 0xFF
            if dh <= 1:
                dh += 1
            else:
                dh = ((dh << 1) | r.bit()) & 0xFF
                if dh <= 7:
                    dh -= 1
                else:
                    dh = ((dh << 1) | r.bit()) & 0xFF
                    if dh > 0x19:
                        dh -= 0x13
                    else:
                        dh = ((dh << 1) | r.bit()) & 0xFF
                        if dh <= 0x28:
                            dh -= 0x13
                        else:
                            dh = ((dh << 1) | r.bit()) & 0xFF
                            dh -= 0x3C
                            if dh > 0x20:
                                dh = ((dh << 1) | r.bit()) & 0xFF
                                if dh <= 0x4E:
                                    dh -= 0x21
                                else:
                                    dh = ((dh << 1)
                                          | r.bit()) & 0xFF
                                    dh -= 0x70
        dist = ((dh << 8) | r.byte()) + 1
        src = oi - dist
        if src < 0:
            raise ValueError("PKLite NE LZ copy 距離越界")
        if oi + length > alloc:
            raise ValueError("PKLite NE LZ 輸出超出 alloc")
        for i in range(length):
            out[oi + i] = out[src + i]
        oi += length


def unpack_pklite_ne(data):
    """PKLite NE 靜態解包。回 (bytes, info)。重建方式與邊界
    見上方格式註解；產出供靜態分析，不保證可執行。"""
    ne = _ne_parse(data)
    if ne is None:
        raise ValueError("不是 NE 檔")
    det = detect_ne_packer(data)
    if not det or det["name"] != "PKLite NE":
        raise ValueError("不是 PKLite NE 封裝檔（簽名不符）")
    segs = [s for s in ne["segments"] if s["offset"]]
    if not segs:
        raise ValueError("PKLite NE 無 segment 資料")
    first_off = min(s["offset"] for s in segs)
    # 資源資料須在 prefix 內（真樣本佈局）；否則明標未驗證
    if ne["resource_tab"]:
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
                            "PKLite NE 資源資料不在 prefix 內"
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
        # reloc 表（segment 資料後）；seg1 原樣、其餘 XOR 解碼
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
            if seg["index"] == 1:
                reloc = data[seg["offset"] + seg["length"]:table_end]
            else:
                dec = bytearray()
                for i in range(0, len(raw), 2):
                    w = struct.unpack_from("<H", raw, i)[0] ^ 0x4E54
                    dec += struct.pack("<H", w)
                reloc = struct.pack("<H", nrel) + bytes(dec)
        seg_end_max = max(seg_end_max, table_end)
        if seg["index"] == 1 or seg["length"] == alloc:
            plain, method, saved_n = sd, "stored", 0
            consumed = len(sd)
        else:
            plain, consumed, saved_n = _pklite_ne_decompress(
                sd, alloc)
            method = "pklite-ne-lz"
        while len(out) % unit:
            out.append(0)
        seg_off = len(out)
        out += plain
        out += reloc
        struct.pack_into("<HH", out,
                         ne["segtab"] + (seg["index"] - 1) * 8,
                         seg_off >> align, len(plain) & 0xFFFF)
        seg_info.append({"index": seg["index"], "method": method,
                         "compressed": seg["length"],
                         "bytes": len(plain), "alloc": alloc,
                         "relocs": nrel, "saved_tail": saved_n,
                         "stream_consumed": consumed,
                         "stream_exact": consumed == len(sd)})
    trailer = data[seg_end_max:] if seg_end_max < len(data) else b""
    out += trailer
    flags = struct.unpack_from("<H", out, ne["lf"] + 0x0C)[0]
    struct.pack_into("<H", out, ne["lf"] + 0x0C, flags & ~0x0800)
    info = {"name": "PKLite NE", "segments": seg_info,
            "trailer_bytes": len(trailer),
            "self_loading_cleared": bool(flags & 0x0800),
            "loader_segment_retained": True,
            "signature_retained": True,
            "verified": "true-sample"}
    return bytes(out), info


'''

anchor = "\ndef unpack_ne_packed(data):"
assert src.count(anchor) == 1
src = src.replace(anchor, "\n" + PKLITE + "def unpack_ne_packed(data):")

old = '''    det = detect_ne_packer(data)
    if det and det["name"] == "OPTLOADER":
        return unpack_optloader_ne(data)'''
new = '''    det = detect_ne_packer(data)
    if det and det["name"] == "OPTLOADER":
        return unpack_optloader_ne(data)
    if det and det["name"] == "PKLite NE":
        return unpack_pklite_ne(data)'''
assert src.count(old) == 1
src = src.replace(old, new)

src = src.replace(
    '    WinLite/PKLite NE 格式未解：解壓不符即 raise 明標，',
    '    WinLite/Shrinker NE 格式未解：解壓不符即 raise 明標，')

old = '''    - PKLite NE：@66 版權字串/TNT4@NE+8（第二十六輪 D
      真樣本證實：PKZIPW/PKUNINST/pk250w16 SFX；segment
      格式未解，僅偵測）。'''
new = '''    - PKLite NE：@66 版權字串/TNT4@NE+8（第二十六輪 D
      真樣本證實；第二十八輪 C loader 反組譯轉寫解包，
      3 支真樣本 18 segment 精確消耗驗證）。'''
assert src.count(old) == 1
src = src.replace(old, new)

old = '''        return {"name": "PKLite NE",
                "evidence": f"@66 版權字串 {data[66:72]!r}"
                            "（真樣本證實；segment 格式未解，"
                            "僅偵測）",
                "unpackable": False, **base}'''
new = '''        return {"name": "PKLite NE",
                "evidence": f"@66 版權字串 {data[66:72]!r}"
                            "（真樣本證實；第二十八輪 C "
                            "解包驗證）",
                "unpackable": True, "verified": True, **base}'''
assert src.count(old) == 1
src = src.replace(old, new)

old = '''        return {"name": "PKLite NE",
                "evidence": "TNT4@NE+8（真樣本證實；segment "
                            "格式未解，僅偵測）",
                "unpackable": False, **base}'''
new = '''        return {"name": "PKLite NE",
                "evidence": "TNT4@NE+8（真樣本證實；第二十八"
                            "輪 C 解包驗證）",
                "unpackable": True, "verified": True, **base}'''
assert src.count(old) == 1
src = src.replace(old, new)

io.open(path, "w", encoding="utf-8").write(src)
print("patched", path)
