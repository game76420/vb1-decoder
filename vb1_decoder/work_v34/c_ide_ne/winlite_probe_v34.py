#!/usr/bin/env python3
"""WinLite token 格式再攻 v34-C（靜態、絕不執行/模擬 loader）。
v31 byte-LZSS 網格、v32 週期 keystream/checksum、v33
DEFLATE/bit-LZSS/LZW/RLE 已否證。本輪新假設：
A. flag-byte LZSS（8 token/flag byte，Okumura 經典形與變體網格）
B. LZ4 block / Snappy block / LZNT1 標準格式
C. LZMA2/BCJ filter 鏈、brotli/zstd（模組存在才測）
D. 統計：order-2 條件熵、lag 互資訊、重複子串長度分布
判準：消耗全部輸入（容許尾端 <=16B 填充）且輸出恰等 declared
才算候選；全不符即否證該家族參數範圍。"""
import collections, math, struct, sys
sys.path.insert(0, '.')
import vb1_decoder as D

data = open('../../work_v31/c_ide_ne/samples/WINLITE.EXE', 'rb').read()
ne = D._ne_parse(data)
lay = D.winlite_layout(data)
streams = {}
for seg, info in zip(ne['segments'], lay['segments']):
    streams[seg['index']] = (
        data[seg['offset']:seg['offset'] + info['stream_end_inferred']],
        seg['length'])
for idx in (2, 3):
    s, decl = streams[idx]
    print(f"seg{idx} stream={len(s)} declared={decl} "
          f"ratio={decl/len(s):.3f}")


def verdict(out, consumed, s, decl):
    if out is None:
        return None
    if len(out) == decl and consumed >= len(s) - 16:
        z = out.count(0) / len(out)
        pr = sum(1 for b in out if b == 0 or 32 <= b < 127) / len(out)
        return f"EXACT consumed={consumed}/{len(s)} zero={z:.3f} printable={pr:.3f}"
    return None


# A. flag-byte LZSS
def flag_lzss(s, decl, msb, lit_bit, obits, minlen, obias, fill,
              ring_start):
    """match = 2 byte: offset 高 obits、length 低 (16-obits)，
    big-endian 位元打包（Okumura 形為 obits=12 的特例變體另測）。"""
    out = bytearray(fill * 4096) if fill is not None else bytearray()
    base = len(out)
    ring = ring_start
    i = 0
    lbits = 16 - obits
    while i < len(s):
        flag = s[i]; i += 1
        for k in range(8):
            bit = (flag >> (7 - k)) & 1 if msb else (flag >> k) & 1
            if bit == lit_bit:
                if i >= len(s):
                    return bytes(out[base:]), i
                out.append(s[i]); i += 1
            else:
                if i + 2 > len(s):
                    return bytes(out[base:]), i
                w = (s[i] << 8) | s[i + 1]; i += 2
                off = (w >> lbits) + obias
                ln = (w & ((1 << lbits) - 1)) + minlen
                if fill is not None:
                    # ring buffer 語意: off 為環形位置
                    pos = base + off if ring_start == 0 else None
                    if pos is None or pos >= len(out) + 4096:
                        return None, i
                    src = pos
                    for _ in range(ln):
                        out.append(out[src]); src += 1
                else:
                    if off == 0 or off > len(out) - base:
                        return None, i
                    for _ in range(ln):
                        out.append(out[-off])
            if len(out) - base > decl:
                return None, i
    return bytes(out[base:]), i


def okumura(s, decl, msb, lit_bit, fill_byte):
    """經典 LZSS.C (Okumura): ring 4096 初填 fill、r=4078、
    match byte0=pos&0xff, byte1=((pos>>4)&0xf0)|(len-3)。"""
    ring = bytearray([fill_byte] * 4096)
    r = 4078
    out = bytearray()
    i = 0
    while i < len(s):
        flag = s[i]; i += 1
        for k in range(8):
            bit = (flag >> (7 - k)) & 1 if msb else (flag >> k) & 1
            if bit == lit_bit:
                if i >= len(s):
                    return bytes(out), i
                c = s[i]; i += 1
                out.append(c); ring[r] = c; r = (r + 1) & 4095
            else:
                if i + 2 > len(s):
                    return bytes(out), i
                pos = s[i] | ((s[i + 1] & 0xf0) << 4)
                ln = (s[i + 1] & 0x0f) + 3
                i += 2
                for _ in range(ln):
                    c = ring[(pos) & 4095]; pos += 1
                    out.append(c); ring[r] = c; r = (r + 1) & 4095
            if len(out) > decl:
                return None, i
    return bytes(out), i


print("== A flag-byte LZSS grid ==")
for idx in (2, 3):
    s, decl = streams[idx]
    combos = 0; exact = 0; best = None
    for msb in (True, False):
        for lit in (1, 0):
            for obits in (10, 11, 12, 13, 14):
                for minlen in (2, 3):
                    for obias in (0, 1):
                        combos += 1
                        out, cons = flag_lzss(s, decl, msb, lit, obits,
                                              minlen, obias, None, 0)
                        v = verdict(out, cons, s, decl)
                        if v:
                            exact += 1; print(idx, msb, lit, obits,
                                              minlen, obias, v)
                        if out and cons >= len(s) - 16:
                            err = abs(len(out) - decl)
                            if best is None or err < best[0]:
                                best = (err, len(out))
            for fill in (0, 0x20):
                combos += 1
                out, cons = okumura(s, decl, msb, lit, fill)
                v = verdict(out, cons, s, decl)
                if v:
                    exact += 1; print(idx, "okumura", msb, lit, fill, v)
                if out and cons >= len(s) - 16:
                    err = abs(len(out) - decl)
                    if best is None or err < best[0]:
                        best = (err, len(out))
    print(f"seg{idx} flag-LZSS combos={combos} exact={exact} "
          f"best_full_consume_err={best} decl={decl}")


# B1. LZ4 block
def lz4_block(s, decl):
    out = bytearray(); i = 0
    while i < len(s):
        token = s[i]; i += 1
        litlen = token >> 4
        if litlen == 15:
            while i < len(s):
                litlen += s[i]; i += 1
                if s[i - 1] != 255:
                    break
        if i + litlen > len(s):
            return None, i
        out += s[i:i + litlen]; i += litlen
        if i >= len(s):
            break
        if i + 2 > len(s):
            return None, i
        off = s[i] | (s[i + 1] << 8); i += 2
        if off == 0 or off > len(out):
            return None, i
        mlen = token & 0x0f
        if mlen == 15:
            while i < len(s):
                mlen += s[i]; i += 1
                if s[i - 1] != 255:
                    break
        mlen += 4
        for _ in range(mlen):
            out.append(out[-off])
        if len(out) > decl:
            return None, i
    return bytes(out), i


# B2. Snappy block
def snappy_block(s, decl):
    i = 0; shift = 0; ulen = 0
    while i < len(s) and shift < 35:
        ulen |= (s[i] & 0x7f) << shift; shift += 7; i += 1
        if not s[i - 1] & 0x80:
            break
    out = bytearray()
    while i < len(s):
        tag = s[i]; i += 1
        kind = tag & 3
        if kind == 0:
            ln = tag >> 2
            if ln < 60:
                ln += 1
            else:
                nb = ln - 59
                if i + nb > len(s):
                    return None, i
                ln = int.from_bytes(s[i:i + nb], 'little') + 1; i += nb
            if i + ln > len(s):
                return None, i
            out += s[i:i + ln]; i += ln
        elif kind == 1:
            ln = 4 + ((tag >> 2) & 7)
            if i >= len(s):
                return None, i
            off = ((tag & 0xe0) << 3) | s[i]; i += 1
            if off == 0 or off > len(out):
                return None, i
            for _ in range(ln):
                out.append(out[-off])
        elif kind in (2, 3):
            ln = (tag >> 2) + 1
            nb = 2 if kind == 2 else 4
            if i + nb > len(s):
                return None, i
            off = int.from_bytes(s[i:i + nb], 'little'); i += nb
            if off == 0 or off > len(out):
                return None, i
            for _ in range(ln):
                out.append(out[-off])
        if len(out) > decl:
            return None, i
    return bytes(out), i


# B3. LZNT1
def lznt1(s, decl):
    out = bytearray(); i = 0
    while i + 2 <= len(s):
        hdr = s[i] | (s[i + 1] << 8); i += 2
        if hdr == 0:
            break
        size = (hdr & 0x0fff) + 3
        end = min(i + size - 2, len(s))
        if not hdr & 0x8000:
            out += s[i:end]; i = end; continue
        chunk_start = len(out)
        while i < end:
            flags = s[i]; i += 1
            for k in range(8):
                if i >= end:
                    break
                if not (flags >> k) & 1:
                    out.append(s[i]); i += 1
                else:
                    if i + 2 > end:
                        return None, i
                    w = s[i] | (s[i + 1] << 8); i += 2
                    pos = len(out) - chunk_start
                    lbits = 12
                    while (1 << (16 - lbits)) <= pos and lbits > 4:
                        lbits -= 1
                    off = (w >> lbits) + 1
                    ln = (w & ((1 << lbits) - 1)) + 3
                    if off > len(out):
                        return None, i
                    for _ in range(ln):
                        out.append(out[-off])
                if len(out) > decl:
                    return None, i
        i = end
    return bytes(out), i


print("== B LZ4/Snappy/LZNT1 ==")
for idx in (2, 3):
    s, decl = streams[idx]
    for name, fn in (("lz4", lz4_block), ("snappy", snappy_block),
                     ("lznt1", lznt1)):
        hits = 0
        for off in range(0, 17):
            try:
                out, cons = fn(s[off:], decl)
            except Exception:
                continue
            v = verdict(out, cons + off, s, decl)
            if v:
                hits += 1; print(idx, name, off, v)
        print(f"seg{idx} {name} exact_hits={hits}")

# C. LZMA2/BCJ + brotli/zstd availability
print("== C filter chains ==")
import lzma
for idx in (2, 3):
    s, decl = streams[idx]
    hits = 0
    for name, filters in (
            ("lzma2", [{"id": lzma.FILTER_LZMA2,
                        "preset": 6}]),
            ("bcj+lzma1", [{"id": lzma.FILTER_X86},
                            {"id": lzma.FILTER_LZMA1,
                             "preset": 6}]),
            ("delta+lzma2", [{"id": lzma.FILTER_DELTA, "dist": 1},
                             {"id": lzma.FILTER_LZMA2,
                              "preset": 6}])):
        for off in range(0, 9):
            try:
                out = lzma.LZMADecompressor(
                    format=lzma.FORMAT_RAW,
                    filters=filters).decompress(s[off:], decl + 1)
                if len(out) > 64:
                    hits += 1; print(idx, name, off, len(out))
            except Exception:
                pass
    print(f"seg{idx} lzma-filter hits>64B={hits}")
for mod in ("brotli", "zstandard"):
    try:
        __import__(mod)
        print(mod, "available (not tested: format era mismatch)")
    except ImportError:
        print(mod, "not installed, skipped")

# D. 統計
print("== D stats ==")
for idx in (2, 3):
    s, decl = streams[idx]
    for order in (1, 2):
        ctx = collections.Counter()
        joint = collections.Counter()
        for i in range(order, len(s)):
            c = s[i - order:i]
            ctx[c] += 1
            joint[(c, s[i])] += 1
        n = len(s) - order
        cond = -sum(v / n * math.log2(v / ctx[c])
                    for (c, _b), v in joint.items())
        print(f"seg{idx} order{order} cond-entropy={cond:.3f} bit/B")
    # lag 互資訊（byte 對）
    base = collections.Counter(s)
    h0 = -sum(v / len(s) * math.log2(v / len(s))
              for v in base.values())
    mis = []
    for lag in range(1, 65):
        pair = collections.Counter(zip(s, s[lag:]))
        n = len(s) - lag
        mi = sum(v / n * math.log2(
            v * len(s) / (base[a] * base[b]))
            for (a, b), v in pair.items())
        mis.append((round(mi, 4), lag))
    print(f"seg{idx} H0={h0:.3f} top lag MI={sorted(mis)[-5:]}")
    # 重複子串：最長重複（後綴陣列近似：8-gram 計數）
    for glen in (4, 8, 16):
        grams = collections.Counter(
            s[i:i + glen] for i in range(len(s) - glen))
        rep = sum(v - 1 for v in grams.values() if v > 1)
        print(f"seg{idx} {glen}-gram repeat_extra={rep} "
              f"max_count={max(grams.values())}")
