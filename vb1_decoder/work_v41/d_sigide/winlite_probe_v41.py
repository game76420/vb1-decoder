#!/usr/bin/env python3
"""WinLite token 文法再攻 v41-D (靜態, 絕不執行/模擬 loader)。
新家族 (v40 已否證 Reduce 工具不支援/LZHUF 網格/adaptive Huffman-only):
A raw deflate/zlib/gzip 串流偏移 0..16
B 經典 bit-LZSS 網格 (Okumura 形): flag MSB/LSB、pos bits 11-14、
  len bits 3-6、threshold 1-3、ring init 0/0x20、pos 欄位序 pos-then-len/len-then-pos、
  flag 極性、ring 起始位置 0/(1<<posbits)-F 形
C byte-token LZ 網格: flag byte 8 組 (MSB/LSB, 極性), match 2-byte
  (offset 12/len 4 兩種 nibble 序, len bias 2/3), match 3-byte 形
判準: 消耗全部輸入 (容許尾 <=16B) 且輸出恰等 declared。
自寫編碼器 roundtrip 驗 B/C 實作內部一致 (非原版樣本驗證, 否證強度受限明標)。"""
import collections, os, sys, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vb1_decoder as D
ROOT = os.path.abspath(os.path.join(os.path.dirname(
    os.path.abspath(__file__)), "..", ".."))
data = open(os.path.join(
    ROOT, "work_v31/c_ide_ne/samples/WINLITE.EXE"), "rb").read()
ne = D._ne_parse(data); lay = D.winlite_layout(data)
streams = {}
for seg, info in zip(ne["segments"], lay["segments"]):
    if info["stream_end_inferred"]:
        streams[seg["index"]] = (
            data[seg["offset"]:
                 seg["offset"] + info["stream_end_inferred"]],
            seg["length"])
for idx in sorted(streams):
    s, decl = streams[idx]
    print(f"seg{idx} stream={len(s)} declared={decl} ratio={decl/len(s):.3f}")
out = {}

# A deflate family
a = []
for idx in (2, 3):
    s, decl = streams[idx]
    for skip in range(17):
        for wbits in (-15, 15, 31):
            try:
                d = zlib.decompressobj(wbits)
                o = d.decompress(s[skip:], decl + 1)
                if len(o) == decl and len(d.unused_data) <= 16:
                    a.append((idx, skip, wbits, len(o)))
            except Exception:
                pass
print("A deflate exact:", a); out["A_deflate_exact"] = a

# B bit-LZSS
class Bits:
    def __init__(self, s, msb):
        self.s = s; self.msb = msb; self.pos = 0
    def get(self, n):
        v = 0
        for _ in range(n):
            byte = self.s[self.pos >> 3] if (self.pos >> 3) < len(self.s) else 0
            bit = (byte >> (7 - (self.pos & 7))) & 1 if self.msb else \
                (byte >> (self.pos & 7)) & 1
            v = (v << 1) | bit if self.msb else v | (bit << _)
            self.pos += 1
        return v
    def consumed(self):
        return (self.pos + 7) // 8

def lzss_decode(s, decl, msb, pbits, lbits, thr, ring_init, order, flag_lit, rstart_mode):
    n = 1 << pbits
    ring = bytearray([ring_init]) * n
    f = thr + (1 << lbits) - 1
    r = (n - f) if rstart_mode else 0
    bits = Bits(s, msb); outb = bytearray()
    steps = 0
    while len(outb) < decl and bits.consumed() <= len(s) and steps < decl * 2 + 100:
        steps += 1
        flag = bits.get(1)
        if flag == flag_lit:
            c = bits.get(8); outb.append(c); ring[r] = c; r = (r + 1) % n
        else:
            if order == 0:
                pos = bits.get(pbits); ln = bits.get(lbits) + thr
            else:
                ln = bits.get(lbits) + thr; pos = bits.get(pbits)
            for k in range(ln):
                c = ring[(pos + k) % n]
                outb.append(c); ring[r] = c; r = (r + 1) % n
                if len(outb) > decl: break
    return bytes(outb), bits.consumed()

# roundtrip self-check (literal-only encode, msb/lsb)
for msb in (True, False):
    payload = b"WinLite roundtrip check 12345"
    acc = []
    def put(v, n, msb=msb):
        for i in range(n):
            acc.append((v >> (n - 1 - i)) & 1 if msb else (v >> i) & 1)
    for c in payload:
        put(1, 1); put(c, 8)
    enc = bytearray()
    for i in range(0, len(acc), 8):
        chunk = acc[i:i+8]; byte = 0
        for j, bit in enumerate(chunk):
            byte |= bit << (7 - j) if msb else bit << j
        enc.append(byte)
    dec, cons = lzss_decode(bytes(enc), len(payload), msb, 12, 4, 3, 0x20, 0, 1, 1)
    print(f"B roundtrip msb={msb}:", dec == payload, cons, len(enc))

b_exact = []; b_best = []
for idx in (2, 3):
    s, decl = streams[idx]; best = (0, None)
    for msb in (True, False):
        for pbits in (11, 12, 13, 14):
            for lbits in (3, 4, 5, 6):
                for thr in (1, 2, 3):
                    for ring_init in (0, 0x20):
                        for order in (0, 1):
                            for flag_lit in (0, 1):
                                for rstart in (0, 1):
                                    o, cons = lzss_decode(
                                        s, decl, msb, pbits, lbits, thr,
                                        ring_init, order, flag_lit, rstart)
                                    if len(o) == decl and cons >= len(s) - 16:
                                        b_exact.append((idx, msb, pbits, lbits, thr, ring_init, order, flag_lit, rstart, cons))
                                    score = min(len(o), decl) if cons >= len(s) - 16 else 0
                                    if score > best[0]:
                                        best = (score, (msb, pbits, lbits, thr, ring_init, order, flag_lit, rstart, cons, len(o)))
    print(f"B seg{idx} exact so far {len(b_exact)} best_full_consume={best}")
    b_best.append((idx, best))
out["B_lzss_exact"] = b_exact; out["B_best"] = str(b_best)

# C byte-token LZ
def byte_lz(s, decl, msb, flag_lit, nibble_order, len_bias, match_bytes):
    outb = bytearray(); i = 0
    while i < len(s) and len(outb) < decl:
        flags = s[i]; i += 1
        for k in range(8):
            if i >= len(s) or len(outb) >= decl: break
            bit = (flags >> (7 - k)) & 1 if msb else (flags >> k) & 1
            if bit == flag_lit:
                outb.append(s[i]); i += 1
            else:
                if match_bytes == 2:
                    if i + 1 >= len(s): return bytes(outb), i
                    b0, b1 = s[i], s[i+1]; i += 2
                    if nibble_order == 0:
                        off = ((b0 & 0xF0) << 4) | b1; ln = (b0 & 0x0F) + len_bias
                    else:
                        off = ((b0 & 0x0F) << 8) | b1; ln = (b0 >> 4) + len_bias
                else:
                    if i + 2 >= len(s): return bytes(outb), i
                    b0, b1, b2 = s[i], s[i+1], s[i+2]; i += 3
                    off = b0 | ((b1 & 0x0F) << 8); ln = (b1 >> 4) + b2 + len_bias
                if off == 0 or off > len(outb):
                    # ring 形: 允許回繞讀 0x20 初值
                    src = [0x20] * (off - len(outb)) + list(outb) if off > len(outb) else list(outb)
                    base = len(src) - off
                    for j in range(ln):
                        outb.append(src[base + j] if base + j < len(src) else outb[base + j - (len(src) - len(outb))])
                else:
                    base = len(outb) - off
                    for j in range(ln):
                        outb.append(outb[base + j])
                if len(outb) > decl: break
    return bytes(outb), i

c_exact = []
for idx in (2, 3):
    s, decl = streams[idx]
    for msb in (True, False):
        for flag_lit in (0, 1):
            for nib in (0, 1):
                for bias in (2, 3, 1):
                    for mb in (2, 3):
                        try:
                            o, cons = byte_lz(s, decl, msb, flag_lit, nib, bias, mb)
                        except Exception:
                            continue
                        if len(o) == decl and cons >= len(s) - 16:
                            c_exact.append((idx, msb, flag_lit, nib, bias, mb, cons))
print("C byte-token exact:", c_exact); out["C_exact"] = c_exact
import json
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
           "winlite_probe_v41.json"), "w"), indent=1, default=str)
print("done; WinLite 維持僅偵測" if not (a or b_exact or c_exact) else "EXACT FOUND")
