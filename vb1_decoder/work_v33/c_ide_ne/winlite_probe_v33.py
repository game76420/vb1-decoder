#!/usr/bin/env python3
"""WinLite token 格式再攻 v33-C（靜態、絕不執行/模擬 loader）。
新假設（v31 byte-LZSS 網格、v32 週期 XOR/add/checksum 已否證）：
A. DEFLATE/zlib/bz2/lzma 串流（多 offset）
B. bit-stream LZSS 網格（flag bit 序、offset/length 位寬、bias、
   字典初填）— 以輸出長度=declared 為主判準
C. LZW 變長碼（MSB/LSB、early-change、clear code 有無）
D. PackBits / escape-byte RLE 網格
E. 串流統計：order-1 條件熵、重複子串、seg3 token 圖樣
判準：輸出長度恰等 declared 且內容合理（零/可列印比例、熵）
才算候選；全不符即否證該家族參數範圍。"""
import collections, math, struct, sys, zlib, bz2, lzma
sys.path.insert(0, '.')
import vb1_decoder as D

data = open('../../work_v31/c_ide_ne/samples/WINLITE.EXE', 'rb').read()
ne = D._ne_parse(data); lay = D.winlite_layout(data)
streams = {}
for seg, info in zip(ne['segments'], lay['segments']):
    streams[seg['index']] = (
        data[seg['offset']:seg['offset'] + info['stream_end_inferred']],
        seg['length'])

def score(out, decl):
    if not out:
        return (0, 0.0, 0.0)
    z = out.count(0) / len(out)
    pr = sum(1 for b in out if b == 0 or 32 <= b < 127) / len(out)
    return (len(out), round(z, 3), round(pr, 3))

# A. 通用壓縮串流
print("== A generic streams ==")
for idx in (2, 3):
    s, decl = streams[idx]
    hits = 0
    for off in range(0, 17):
        for name, fn in (
                ('deflate-raw', lambda b: zlib.decompressobj(-15).decompress(b, decl + 1)),
                ('zlib', lambda b: zlib.decompressobj(15).decompress(b, decl + 1)),
                ('bz2', lambda b: bz2.BZ2Decompressor().decompress(b, decl + 1)),
                ('lzma-alone', lambda b: lzma.LZMADecompressor(
                    format=lzma.FORMAT_ALONE).decompress(b, decl + 1))):
            try:
                out = fn(s[off:])
                if len(out) > 64:
                    print(idx, name, 'off', off, score(out, decl)); hits += 1
            except Exception:
                pass
    print(f"seg{idx} generic hits>64B: {hits} (decl={decl})")

# B. bit-stream LZSS
class Bits:
    """增量位元讀取（MSB: byte 高位先；LSB: byte 低位先）。"""
    def __init__(self, s, msb):
        self.s = s; self.msb = msb; self.total = len(s) * 8
        self.pos = 0; self.acc = 0; self.nbits = 0; self.bytepos = 0
    def get(self, n):
        while self.nbits < n:
            b = self.s[self.bytepos] if self.bytepos < len(self.s) else 0
            self.bytepos += 1
            if self.msb:
                self.acc = (self.acc << 8) | b
            else:
                self.acc |= b << self.nbits
            self.nbits += 8
        if self.msb:
            self.nbits -= n
            v = (self.acc >> self.nbits) & ((1 << n) - 1)
            self.acc &= (1 << self.nbits) - 1
        else:
            v = self.acc & ((1 << n) - 1)
            self.acc >>= n; self.nbits -= n
        self.pos += n
        return v
    def done(self):
        return self.pos >= self.total

def bit_lzss(s, decl, msb, flag_lit, obits, lbits, minlen, obias, fill):
    bits = Bits(s, msb)
    out = bytearray(fill * (1 << obits)) if fill is not None else bytearray()
    base = len(out)
    guard = 0
    while not bits.done() and len(out) - base <= decl:
        guard += 1
        if guard > len(s) * 8:
            break
        if bits.get(1) == flag_lit:
            out.append(bits.get(8))
        else:
            off = bits.get(obits) + obias
            ln = bits.get(lbits) + minlen
            if off == 0 or off > len(out):
                return None
            for _ in range(ln):
                out.append(out[-off])
    return bytes(out[base:])

print("== B bit-LZSS grid (C, winlite_grid_v33.c) ==")
# 判準: 消耗全部輸入且輸出恰等 declared。Python 版曾因輸出
# 上限截斷產生 err=1 假命中, 已改 C 版全消耗判準 (見 report)。
import subprocess, tempfile, os
subprocess.run(["gcc", "-O2", "-o", "/tmp/winlite_grid_v33",
                "winlite_grid_v33.c"], check=True,
               capture_output=True)
for idx in (2, 3):
    s, decl = streams[idx]
    with tempfile.NamedTemporaryFile(delete=False) as tf:
        tf.write(s); path = tf.name
    r = subprocess.run(["/tmp/winlite_grid_v33", path, str(decl)],
                       capture_output=True, text=True)
    os.unlink(path)
    print(f"seg{idx}:", r.stdout.strip().replace("\n", " | "))

# C. LZW
def lzw(s, decl, msb, early, clear):
    bits = Bits(s, msb)
    def reset():
        table = [bytes([i]) for i in range(256)]
        if clear:
            table += [b'', b'']  # 256 clear, 257 EOI
        return table
    table = reset(); prev = None; out = bytearray()
    width = 9
    while not bits.done() and len(out) <= decl:
        code = bits.get(width)
        if clear and code == 256:
            table = reset(); prev = None; width = 9; continue
        if clear and code == 257:
            break
        if code < len(table) and table[code]:
            entry = table[code]
        elif code == len(table) and prev is not None:
            entry = prev + prev[:1]
        else:
            return None
        out += entry
        if prev is not None:
            table.append(prev + entry[:1])
            limit = (1 << width) - (1 if early else 0)
            if len(table) >= limit and width < 16:
                width += 1
        prev = entry
    return bytes(out)

print("== C LZW grid ==")
for idx in (2, 3):
    s, decl = streams[idx]
    for msb in (True, False):
        for early in (True, False):
            for clear in (True, False):
                out = lzw(s, decl, msb, early, clear)
                print(f"seg{idx} msb={msb} early={early} clear={clear} "
                      f"-> {score(out, decl) if out else None} decl={decl}")

# D. PackBits / escape RLE
def packbits(s):
    out = bytearray(); i = 0
    while i < len(s):
        n = s[i]; i += 1
        if n < 128:
            out += s[i:i + n + 1]; i += n + 1
        elif n > 128:
            if i < len(s):
                out += bytes([s[i]]) * (257 - n); i += 1
    return bytes(out)

print("== D RLE ==")
for idx in (2, 3):
    s, decl = streams[idx]
    print(f"seg{idx} packbits {score(packbits(s), decl)} decl={decl}")
    best = []
    for esc in range(256):
        # 只掃 esc 位置計算輸出長度（不建構輸出）
        for bias in (0, 1, 3):
            outlen = 0; i = 0
            while i < len(s):
                j = s.find(bytes([esc]), i)
                if j < 0:
                    outlen += len(s) - i; break
                outlen += j - i
                if j + 2 < len(s):
                    outlen += s[j + 1] + bias; i = j + 3
                else:
                    outlen += len(s) - j; break
            best.append((abs(outlen - decl), esc, bias, outlen))
    best.sort()
    print(f"seg{idx} escape-RLE best {best[:2]}")

# E. 統計
print("== E stats ==")
for idx in (1, 2, 3):
    s, decl = streams[idx]
    pair = collections.Counter(zip(s, s[1:]))
    single = collections.Counter(s)
    cond = 0.0
    for (a, b), c in pair.items():
        cond -= c / (len(s) - 1) * math.log2(c / single[a])
    tri = collections.Counter(s[i:i + 3] for i in range(len(s) - 2))
    print(f"seg{idx} order1-cond-entropy={cond:.3f} bit/B "
          f"top-trigrams={[(k.hex(), v) for k, v in tri.most_common(5)]}")
s3, _ = streams[3]
pos = [i for i in range(len(s3) - 2) if s3[i:i + 3] == b'\x01\x07\x06']
print("seg3 010706 positions", pos)
print("seg3 last64", s3[-64:].hex(' '))
# seg2 reloc 目標字值（解壓後應為 segment 參照的已知明文錨點盤點）
body = data[ne['segments'][1]['offset']:]
ro = lay['segments'][1]['reloc_table_off']; rc = lay['segments'][1]['reloc_count']
recs = [struct.unpack_from('<BBHHH', body, ro + 2 + i * 8)
        for i in range(rc)]
print("seg2 reloc flags/type", collections.Counter((r[0], r[1]) for r in recs),
      "offset range", min(r[2] for r in recs), max(r[2] for r in recs))
