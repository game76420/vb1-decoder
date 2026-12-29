#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v26-D patch 套用器：對副本 vb1_decoder.py 做定點修改（主程式未動）。"""
import re
p = 'vb1_decoder.py'
s = open(p, encoding='utf-8').read()
orig = s

def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (s.count(old), old[:80])
    s = s.replace(old, new)

# ---- 1. _ne_selfload_info: header 欄位補 BootApp/LoadAppSeg ----
rep('''    reloc_off = off + seg1["length"]''',
'''    # 第二十六輪 D 真樣本證實：SELFLOADHEADER 欄位佈局
    # "A0"+reserved2+BootApp u32+LoadAppSeg u32（segment:offset，
    # offset 在低 16 位；OPTLOADER dunzip/MATHGEN、Shrinker
    # SHRINK16 皆然）。reloc 表存在時（WinLite）以 reloc 為準。
    if data[off:off + 2] == b"A0" and off + 12 <= len(data):
        _ba = struct.unpack_from("<H", data, off + 4)[0]
        _la = struct.unpack_from("<H", data, off + 8)[0]
        if _ba != 0xFFFF:
            info["boot_app"] = _ba
        if _la != 0xFFFF:
            info["load_app_seg"] = _la
    reloc_off = off + seg1["length"]''')

# ---- 2. OPTLOADER 解包函式（插入 unpack_ne_packed 之前）----
opt_code = '''
# --- OPTLOADER（SLR Systems）NE 解包 -------------------------------------
# 格式依據：公開開源 deoptloader（csnover，Apache-2.0）文件化之
# 格式事實 + 本輪真樣本靜態驗證（dunzip.dl_、MATHGEN.EXE，見
# work_v26/d_pack/report.md 下載登記）。實作自行撰寫。
# LZ：16-bit flag word MSB-first 與資料交錯；bit1=literal；
# bit0 後 2-bit 碼：00=copy2/byte 距離、01=copy3、10=copy4+bit、
# 11 階梯 copy6/8/12/byte 長度（0x81=noop、>0x81=結束）；
# 距離高位以階梯位元編碼（0..127）<<8 | byte，實際距離=值+1。
# segment 佈局：seg1=loader（BootApp 內 mov si/di 參數表）；
# seg2.. 首 u16=reloc 數、其後 LZ 串流、串流後為壓縮 fixup 表
# （分組編碼，轉回標準 8-byte NE reloc 記錄）。

class _OptLz:
    """OPTLOADER LZ 位元流解碼器。"""

    def __init__(self, data):
        self.data = data
        self.index = 0
        self.instr = 0
        self.count = 0
        self._fetch()

    def _fetch(self):
        if len(self.data) < 2:
            raise ValueError("OPTLOADER LZ code 串流截斷")
        self.instr = struct.unpack_from("<H", self.data)[0]
        self.data = self.data[2:]
        self.index += 2
        self.count = 16

    def _bit(self):
        b = (self.instr >> 15) & 1
        self.instr = (self.instr << 1) & 0xFFFF
        self.count -= 1
        if self.count == 0:
            self._fetch()
        return b

    def _bits(self, n):
        val = self._bit()
        for _ in range(n - 1):
            val = (val << 1) | self._bit()
        return val

    def _byte(self):
        if not self.data:
            raise ValueError("OPTLOADER LZ data 串流截斷")
        b = self.data[0]
        self.data = self.data[1:]
        self.index += 1
        return b

    def _offset(self):
        hi2 = self._bits(2)
        if hi2 == 0:
            hi = 0
        elif hi2 == 1:
            hi = 1 if self._bit() == 0 else 2 + self._bit()
        elif hi2 == 2:
            hi = 4 + self._bits(2) if self._bit() == 0 \\
                else 8 + self._bits(3)
        elif self._bit() == 0:
            hi = 16 + self._bits(4)
        elif self._bit() == 0:
            hi = 32 + self._bits(4)
        elif self._bit() == 0:
            hi = 48 + self._bits(4)
        else:
            hi = 64 + self._bits(6)
        return (hi << 8) + self._byte()

    def next_op(self):
        """回 (kind, count, offset)；kind: lit/copy/term/noop，
        term 時 count=已消耗輸入位元組數。"""
        if self._bit() == 1:
            return ("lit", self._byte(), 0)
        code = self._bits(2)
        if code == 0:
            return ("copy", 2, self._byte())
        if code == 1:
            return ("copy", 3, self._offset())
        if code == 2:
            return ("copy", 4 + self._bit(), self._offset())
        if self._bit() == 0:
            return ("copy", 6 + self._bit(), self._offset())
        if self._bit() == 0:
            return ("copy", 8 + self._bits(2), self._offset())
        if self._bit() == 0:
            return ("copy", 12 + self._bits(3), self._offset())
        count = self._byte()
        if count < 0x81:
            return ("copy", count, self._offset())
        if count != 0x81:
            return ("term", self.index, 0)
        return ("noop", 0, 0)


def _opt_lz_decompress(inp, inp_off, out, out_off):
    """在 out[out_off:] 解壓 inp[inp_off:] 串流（copy 可回讀
    out_off 之前已填內容，與 loader 行為一致）。回
    (消耗結束位置, 解出長度)。"""
    dec = _OptLz(inp[inp_off:])
    oi = out_off
    while True:
        kind, count, offset = dec.next_op()
        if kind == "noop":
            continue
        if kind == "term":
            return inp_off + count, oi - out_off
        if oi + max(count, 1) > len(out):
            raise ValueError("OPTLOADER LZ 輸出超出 segment alloc")
        if kind == "lit":
            out[oi] = count
            oi += 1
        else:
            src = oi - offset - 1
            if src < 0:
                raise ValueError("OPTLOADER LZ copy 距離越界")
            for i in range(count):
                out[oi + i] = out[src + i]
            oi += count


def _opt_fixups(inp, total):
    """OPTLOADER 壓縮 fixup 表 -> 標準 NE reloc 記錄清單。
    回 (records, 消耗位元組)。分組頭：operation byte + count；
    0xF0=零 offset internal（segment 型）；否則 operation 低
    2-bit=source kind、bit2=additive、bit3-4=target kind
    （0 internal/1 import ordinal/2 import name/3 OS fixup）。"""
    src_kinds = [0, 2, 3, 5]  # LoByte/Segment/FarAddr/Offset
    records = []
    pos = 0
    remaining = total
    while remaining > 0:
        if pos + 2 > len(inp):
            raise ValueError("OPTLOADER fixup 表截斷")
        operation, gcount = inp[pos], inp[pos + 1]
        if gcount > remaining:
            raise ValueError("OPTLOADER fixup 分組數超過總數")
        remaining -= gcount
        if operation == 0xF0:
            pos += 2
            for _ in range(gcount):
                r = bytearray(8)
                r[0] = 2
                r[2], r[3], r[4] = inp[pos + 1], inp[pos + 2], inp[pos]
                pos += 3
                records.append(bytes(r))
            continue
        src_kind = src_kinds[operation & 3]
        additive = operation & 4
        kind = (operation >> 3) & 3
        if kind == 0:
            flags, segment = additive, inp[pos + 2]
            pos += 3
            for _ in range(gcount):
                r = bytearray(8)
                r[0], r[1] = src_kind, flags
                r[2], r[3], r[4] = inp[pos], inp[pos + 1], segment
                r[6], r[7] = inp[pos + 2], inp[pos + 3]
                pos += 4
                records.append(bytes(r))
        elif kind in (1, 2):
            flags = kind + additive
            index = struct.unpack_from("<H", inp, pos + 2)[0]
            pos += 4
            for _ in range(gcount):
                r = bytearray(8)
                r[0], r[1] = src_kind, flags
                r[2], r[3] = inp[pos], inp[pos + 1]
                struct.pack_into("<H", r, 4, index)
                r[6], r[7] = inp[pos + 2], inp[pos + 3]
                pos += 4
                records.append(bytes(r))
        else:
            flags = 3 + additive
            os_kind = struct.unpack_from("<H", inp, pos + 2)[0]
            if not 1 <= os_kind <= 6:
                raise ValueError("OPTLOADER OS fixup 型別異常")
            pos += 4
            for _ in range(gcount):
                r = bytearray(8)
                r[0], r[1] = src_kind, flags
                r[2], r[3] = inp[pos], inp[pos + 1]
                struct.pack_into("<H", r, 4, os_kind)
                pos += 2
                records.append(bytes(r))
    return records, pos


def unpack_optloader_ne(data):
    """OPTLOADER 封裝 NE 靜態解包。回 (bytes, info)。
    重建：prefix（表頭/各表）+ 解壓後 segments（fixup 轉標準
    reloc 表）+ 資源原樣搬移（sector 更新）+ trailer（資源後
    資料，如 Director 尾表，位置不保證）+ 清除 self-loading
    旗標。loader segment 保留（解壓後型式）未移除，明標；
    產出供靜態分析，不保證可執行。"""
    ne = _ne_parse(data)
    if ne is None:
        raise ValueError("不是 NE 檔")
    det = detect_ne_packer(data)
    if not det or det["name"] != "OPTLOADER":
        raise ValueError("不是 OPTLOADER 封裝檔（簽名/旗標不符）")
    seg1 = ne["segments"][0]
    s1 = data[seg1["offset"]:seg1["offset"] + seg1["length"]]
    if s1[:2] != b"A0" or len(s1) < 48:
        raise ValueError("OPTLOADER loader segment 表頭異常")
    boot_code_size = struct.unpack_from("<H", s1, 46)[0]
    # BootApp 參數：mov si,copy_from / mov di,copy_to_end /
    # mov di,decompress_to（真樣本在版權字串之後；以 alloc
    # 範圍 sanity 篩選，避免誤配其他 mov）
    alloc1 = seg1["minalloc"] or 0x10000
    params = None
    for m in re.finditer(rb"\\xbe(..)\\xbf(..)", s1, re.S):
        copy_from, copy_to_end = struct.unpack(
            "<HH", m.group(1) + m.group(2))
        di2 = s1.find(b"\\xbf", m.end())
        if di2 < 0:
            continue
        decomp_to = struct.unpack_from("<H", s1, di2 + 1)[0]
        copy_to = copy_to_end - boot_code_size
        if 0 < copy_from < len(s1) and 0 < copy_to < alloc1 \\
                and copy_to_end <= alloc1 \\
                and 0 < decomp_to < copy_to:
            params = (copy_from, copy_to, decomp_to)
            break
    if params is None:
        raise ValueError("OPTLOADER BootApp 參數表未找到")
    copy_from, copy_to, decomp_to = params
    align = ne["align"]
    unit = 1 << align
    out = bytearray(data[:seg1["offset"]])
    seg_info = []

    def _align_out():
        while len(out) % unit:
            out.append(0)

    def _set_seg_entry(idx, offset, length, flags):
        pos = ne["segtab"] + (idx - 1) * 8
        struct.pack_into("<HHH", out, pos, offset >> align,
                         length & 0xFFFF, flags)

    # boot segment：先把壓縮碼搬到 copy_to，再原地解壓到
    # decomp_to（loader 行為；copy 可回讀搬移後內容）
    inp = bytearray(alloc1)
    inp[:len(s1)] = s1
    chunk = bytes(inp[copy_from:copy_from + boot_code_size + 1])
    inp[copy_to:copy_to + len(chunk)] = chunk
    buf = bytearray(alloc1)
    buf[:len(inp)] = inp
    _end, dsize = _opt_lz_decompress(bytes(inp), copy_to + 1,
                                     buf, decomp_to)
    boot_len = decomp_to + dsize
    _align_out()
    boot_off = len(out)
    out += buf[:boot_len]
    boot_flags = seg1["flags"]
    if boot_flags & 0x0100:
        tail = s1[seg1["length"]:]
        # seg1 reloc 表在 segment 資料後（檔案佈局）；_ne_parse
        # length 不含 reloc，取 count 後整表搬移
        reloc = b""
        src = data[seg1["offset"] + seg1["length"]:]
        if len(src) >= 2:
            cnt = struct.unpack_from("<H", src)[0]
            if 2 + cnt * 8 <= len(src):
                reloc = src[:2 + cnt * 8]
        out += reloc
    _set_seg_entry(1, boot_off, boot_len, boot_flags)
    seg_info.append({"index": 1, "method": "optloader-lz",
                     "compressed": seg1["length"],
                     "bytes": boot_len, "alloc": alloc1})
    # 一般 segment
    for seg in ne["segments"][1:]:
        alloc = seg["minalloc"] or 0x10000
        if not seg["offset"] or not seg["length"]:
            _set_seg_entry(seg["index"], 0, 0, seg["flags"])
            seg_info.append({"index": seg["index"],
                             "method": "empty", "bytes": 0,
                             "alloc": alloc})
            continue
        sd = data[seg["offset"]:seg["offset"] + seg["length"]]
        nrel = struct.unpack_from("<H", sd)[0]
        extra = seg["offset"] % 512
        buf = bytearray(extra + alloc)
        aligned = data[seg["offset"] - extra:
                       seg["offset"] - extra + len(sd) + extra]
        buf[:len(aligned)] = aligned
        reloc_off, dsize = _opt_lz_decompress(sd, 2, buf, extra)
        plain = bytes(buf[extra:extra + dsize])
        records = []
        consumed = reloc_off
        if nrel:
            records, fpos = _opt_fixups(sd[reloc_off:], nrel)
            consumed = reloc_off + fpos
        _align_out()
        seg_off = len(out)
        out += plain
        flags = seg["flags"]
        if records:
            out += struct.pack("<H", len(records))
            for r in records:
                out += r
            flags |= 0x0100
        _set_seg_entry(seg["index"], seg_off, dsize, flags)
        seg_info.append({"index": seg["index"],
                         "method": "optloader-lz",
                         "compressed": seg["length"],
                         "bytes": dsize, "alloc": alloc,
                         "relocs": len(records),
                         "stream_consumed": consumed,
                         "stream_exact": consumed == len(sd)})
    # 資源原樣搬移 + sector 更新；trailer 接續
    res_moved = 0
    trailer_off = None
    if ne["resource_tab"]:
        p = ne["resource_tab"]
        if p + 2 <= len(data):
            rshift = struct.unpack_from("<H", data, p)[0]
            p += 2
            entries = []
            while p + 8 <= len(data):
                rtype, rcount = struct.unpack_from("<HH", data, p)
                if rtype == 0:
                    break
                p += 8
                for _ in range(rcount):
                    if p + 12 > len(data):
                        break
                    sector, rlen = struct.unpack_from(
                        "<HH", data, p)
                    entries.append((p, sector << rshift,
                                    rlen << rshift))
                    p += 12
            runit = 1 << rshift
            for entry_pos, old_off, rlen in entries:
                if not old_off:
                    continue
                while len(out) % runit:
                    out.append(0)
                struct.pack_into("<H", out, entry_pos,
                                 len(out) >> rshift)
                out += data[old_off:old_off + rlen]
                res_moved += 1
                trailer_off = max(trailer_off or 0, old_off + rlen)
    if trailer_off is None:
        last = [sg for sg in ne["segments"] if sg["offset"]]
        trailer_off = max(
            (sg["offset"] + sg["length"] for sg in last),
            default=len(data))
    trailer = data[trailer_off:] if trailer_off < len(data) else b""
    # nonresident names 在 trailer 內時位置更新（其餘情形
    # 內容已隨 segment/資源搬移或遺失，明標於 info）
    nro = ne["nonresident_off"]
    nro_updated = False
    if nro and nro >= trailer_off:
        struct.pack_into("<I", out, ne["lf"] + 0x2C,
                         len(out) + (nro - trailer_off))
        nro_updated = True
    out += trailer
    flags = struct.unpack_from("<H", out, ne["lf"] + 0x0C)[0]
    struct.pack_into("<H", out, ne["lf"] + 0x0C, flags & ~0x0800)
    info = {"name": "OPTLOADER", "segments": seg_info,
            "resources_moved": res_moved,
            "trailer_bytes": len(trailer),
            "nonresident_updated": nro_updated,
            "self_loading_cleared": bool(flags & 0x0800),
            "loader_segment_retained": True,
            "verified": "true-sample"}
    return bytes(out), info

'''
rep('\ndef unpack_ne_packed(data):', opt_code + '\ndef unpack_ne_packed(data):')

# ---- 3. unpack_ne_packed 分派 OPTLOADER ----
rep('''    ne = _ne_parse(data)
    if ne is None:
        raise ValueError("不是 NE 檔")
    det = detect_ne_packer(data)
    # 資源資料範圍''',
'''    ne = _ne_parse(data)
    if ne is None:
        raise ValueError("不是 NE 檔")
    det = detect_ne_packer(data)
    if det and det["name"] == "OPTLOADER":
        return unpack_optloader_ne(data)
    # 資源資料範圍''')

# ---- 4. detect_ne_packer: OPTLOADER/Shrinker/PKLite 證據更新 ----
rep('''    - PKLite NE：@66 版權字串/TNT4@NE+8（公開資料，無真樣本）。
    - Shrinker NE：SHR3@48 為 DOS 證據，NE 識別未證實（推定）。
    - WinLite/self-loading：flags 0x0800 + segment1
      SELFLOADHEADER；僅有 Rosenthal/WinLite 字串才命名
      WinLite（Word/Excel/Optloader 亦用 self-loading，
      不可逕稱 WinLite）。WinLite segment LZ 格式未解，
      僅偵測。"""''',
'''    - OPTLOADER（SLR Systems）：self-loading + seg1 內
      "OPTLOADER - Copyright" 字串；LZ/fixup 格式證實，
      真樣本解包驗證（第二十六輪 D）。
    - PKLite NE：@66 版權字串/TNT4@NE+8（第二十六輪 D
      真樣本證實：PKZIPW/PKUNINST/pk250w16 SFX；segment
      格式未解，僅偵測）。
    - Shrinker NE：self-loading + seg1 內 "SHRINKER:"
      loader 字串（第二十六輪 D 真樣本 SHRINK16.DLL；
      SHR3@48 為 DOS 型證據）。segment 格式未解，僅偵測。
    - WinLite/self-loading：flags 0x0800 + segment1
      SELFLOADHEADER；僅有 Rosenthal/WinLite 字串才命名
      WinLite（Word/Excel/Optloader 亦用 self-loading，
      不可逕稱 WinLite）。WinLite segment LZ 格式未解，
      僅偵測。"""''')

rep('''    if data[66:72] in (b"PKlite", b"Pklite", b"PKLITE"):
        return {"name": "PKLite NE",
                "evidence": f"@66 版權字串 {data[66:72]!r}"
                            "（公開資料，未真樣本驗證）",
                "unpackable": False, **base}
    if data[lf + 8:lf + 12] == b"TNT4":
        return {"name": "PKLite NE",
                "evidence": "TNT4@NE+8（公開資料，未真樣本驗證）",
                "unpackable": False, **base}
    if data[48:52] == b"SHR3":
        return {"name": "Shrinker NE（推定）",
                "evidence": "SHR3@48（DOS 證據，NE 版識別未證實）",
                "unpackable": False, **base}''',
'''    if data[66:72] in (b"PKlite", b"Pklite", b"PKLITE"):
        return {"name": "PKLite NE",
                "evidence": f"@66 版權字串 {data[66:72]!r}"
                            "（真樣本證實；segment 格式未解，"
                            "僅偵測）",
                "unpackable": False, **base}
    if data[lf + 8:lf + 12] == b"TNT4":
        return {"name": "PKLite NE",
                "evidence": "TNT4@NE+8（真樣本證實；segment "
                            "格式未解，僅偵測）",
                "unpackable": False, **base}
    if selfload and ne["segments"]:
        _s1 = ne["segments"][0]
        _seg1 = data[_s1["offset"]:_s1["offset"] + _s1["length"]] \\
            if _s1["offset"] else b""
        if b"OPTLOADER" in _seg1:
            return {"name": "OPTLOADER",
                    "evidence": "self-loading + seg1 OPTLOADER "
                                "版權字串（真樣本解包驗證）",
                    "unpackable": True, "verified": True, **base}
        if b"SHRINKER:" in _seg1:
            return {"name": "Shrinker NE",
                    "evidence": "self-loading + seg1 SHRINKER: "
                                "loader 字串（真樣本證實；"
                                "segment 格式未解，僅偵測）",
                    "unpackable": False, **base}
    if data[48:52] == b"SHR3":
        return {"name": "Shrinker NE（推定）",
                "evidence": "SHR3@48（DOS 證據，NE 版識別未證實）",
                "unpackable": False, **base}''')

# ---- 5. 匯出檢查擴項（parse_exported_project）----
rep('''        chk("frm_blocks_closed", parsed["unclosed"] == 0)
        chk("frm_root_present", parsed["root"] is not None)''',
'''        chk("frm_blocks_closed", parsed["unclosed"] == 0)
        chk("frm_root_present", parsed["root"] is not None)
        # 第二十六輪 D 擴項（公開 FRM 格式對照 fileformats.org
        # VB6 forms/projects + 46 專案語料調查；IDE 實開未測）：
        # TabIndex 同表單唯一、Font 區塊七欄齊全、布林屬性
        # -1/0、Attribute 已知集合、根表單名專案內唯一
        _tabs = re.findall(r"(?m)^\\s*TabIndex\\s*=\\s*(-?\\d+)",
                           ftext)
        chk("frm_tabindex_unique", len(_tabs) == len(set(_tabs)))
        for _fm in re.finditer(
                r"BeginProperty Font[^\\n]*\\n(.*?)\\n\\s*EndProperty",
                ftext, re.S):
            _fields = set(re.findall(r"(?m)^\\s*(\\w+)\\s*=",
                                     _fm.group(1)))
            chk("frm_font_fields_complete", _fields >= {
                "Name", "Size", "Charset", "Weight", "Underline",
                "Italic", "Strikethrough"})
        for _bm2 in re.finditer(
                r"(?m)^\\s*(Enabled|Visible|Checked|Underline|"
                r"Italic|Strikethrough|AutoSize|WordWrap|MultiLine|"
                r"Locked|TabStop|Cancel|Default|ClipControls|"
                r"ControlBox|MaxButton|MinButton)"
                r"\\s*=\\s*(-?\\d+)\\s*(?:'.*)?$", ftext):
            chk("frm_boolean_value", _bm2.group(2) in ("-1", "0"))
        for _am2 in re.finditer(r"(?m)^Attribute (\\w+)", ftext):
            chk("frm_attribute_known", _am2.group(1) in (
                "VB_Name", "VB_GlobalNameSpace", "VB_Creatable",
                "VB_PredeclaredId", "VB_Exposed", "VB_Description",
                "VB_HelpID", "VB_MemberFlags"))''')

rep('''    if forms:
        first = forms[0]["root"]
        if "Startup" in meta:
            chk("startup_is_first_form", meta["Startup"] == first)
        if "IconForm" in meta:
            chk("iconform_is_first_form", meta["IconForm"] == first)''',
'''    if forms:
        first = forms[0]["root"]
        if "Startup" in meta:
            chk("startup_is_first_form", meta["Startup"] == first)
        if "IconForm" in meta:
            chk("iconform_is_first_form", meta["IconForm"] == first)
        # 第二十六輪 D：根表單名唯一；Startup 可為 "Sub Main"
        # 或專案內表單（公開 VBP 格式）；IconForm 須為專案內
        # 表單。與上 first_form 檢查並存（我方匯出慣例較嚴）。
        _roots = [f["root"] for f in forms if f["root"]]
        chk("frm_root_names_unique",
            len(_roots) == len(set(x.lower() for x in _roots)))
        if "Startup" in meta:
            chk("startup_known_target",
                meta["Startup"] == "Sub Main"
                or meta["Startup"] in _roots)
        if "IconForm" in meta:
            chk("iconform_known_target", meta["IconForm"] in _roots)''')

open(p, 'w', encoding='utf-8').write(s)
print('patched, delta bytes', len(s) - len(orig))
