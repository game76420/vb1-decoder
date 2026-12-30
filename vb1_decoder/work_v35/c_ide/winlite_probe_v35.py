#!/usr/bin/env python3
"""WinLite token 文法再攻 v35-C（靜態、絕不執行/模擬 loader）。
既有否證：byte/bit/flag LZSS、LZW、RLE、DEFLATE、LZ4/Snappy/
LZNT1、LZMA filter、週期 keystream。本輪新家族：
A escape-byte LZ（escape 0-255 × token 形）
B nibble token LZ（高/低 nibble 長度形）
C LZRW1 形（16-bit control group + 12/4 copy item 變體）
D Elias gamma bitstream LZ（flag+literal/gamma offset+length）
E byte 變換（bit-reverse/nibble-swap/invert）後 flag-byte LZSS
F seg3 尾段週期單位與 n-gram 結構統計
判準：消耗全部輸入（容許尾 <=16B）且輸出恰等 declared。"""
import collections, sys
sys.path.insert(0, '../..')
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
    print(f"seg{idx} stream={len(s)} declared={decl} ratio={decl/len(s):.3f}")

def verdict(out, consumed, s, decl):
    return out is not None and len(out) == decl and consumed >= len(s) - 16

def copy(out, off, ln, decl):
    if off <= 0 or off > len(out) or len(out) + ln > decl:
        return False
    if ln <= off:
        start = len(out) - off
        out += out[start:start + ln]
    else:
        pat = bytes(out[-off:])
        out += (pat * (ln // off + 1))[:ln]
    return True

# A escape-byte
def escape_lz(s, decl, esc, form, bias):
    out = bytearray(); i = 0
    while i < len(s):
        b = s[i]; i += 1
        if b != esc:
            out.append(b)
            if len(out) > decl: return None, i
            continue
        if i < len(s) and s[i] == esc and form >= 4:
            out.append(esc); i += 1; continue
        if form == 0:      # esc, off16le, len8
            if i + 3 > len(s): break
            off = s[i] | (s[i+1] << 8); ln = s[i+2] + bias; i += 3
        elif form == 1:    # esc, len8, off16le
            if i + 3 > len(s): break
            ln = s[i] + bias; off = s[i+1] | (s[i+2] << 8); i += 3
        elif form == 2:    # esc, off8, len8
            if i + 2 > len(s): break
            off = s[i] + 1; ln = s[i+1] + bias; i += 2
        elif form == 3:    # esc, word BE off12/len4
            if i + 2 > len(s): break
            w = (s[i] << 8) | s[i+1]; i += 2
            off = (w >> 4) + 1; ln = (w & 15) + bias
        elif form == 4:    # esc, word LE off12/len4 (+esc doubled literal)
            if i + 2 > len(s): break
            w = s[i] | (s[i+1] << 8); i += 2
            off = (w & 0xfff) + 1; ln = (w >> 12) + bias
        else:              # form5 esc, len8, off8
            if i + 2 > len(s): break
            ln = s[i] + bias; off = s[i+1] + 1; i += 2
        if not copy(out, off, ln, decl):
            return None, i
    return bytes(out), i

for idx in (2, 3):
    s, decl = streams[idx]
    exact = 0; best = None; combos = 0
    for esc in range(256):
        for form in range(6):
            for bias in (0, 1, 2, 3):
                combos += 1
                out, cons = escape_lz(s, decl, esc, form, bias)
                if out is None: continue
                if verdict(out, cons, s, decl): exact += 1
                if cons >= len(s) - 16:
                    err = abs(len(out) - decl)
                    if best is None or err < best[0]:
                        best = (err, len(out), esc, form, bias)
    print(f"A escape seg{idx} combos={combos} exact={exact} best_full={best}")

# B nibble token
def nibble_lz(s, decl, swap, bias, lit_nib):
    out = bytearray(); i = 0
    while i < len(s):
        b = s[i]; i += 1
        hi, lo = (b & 15, b >> 4) if swap else (b >> 4, b & 15)
        if hi == lit_nib:
            n = lo + 1
            if i + n > len(s): break
            out += s[i:i+n]; i += n
            if len(out) > decl: return None, i
        else:
            if i >= len(s): break
            off = ((lo << 8) | s[i]) + 1; i += 1
            if not copy(out, off, hi + bias, decl):
                return None, i
    return bytes(out), i

for idx in (2, 3):
    s, decl = streams[idx]
    exact = 0; best = None; combos = 0
    for swap in (0, 1):
        for bias in (0, 1, 2, 3, 4):
            for lit in (0, 15):
                combos += 1
                out, cons = nibble_lz(s, decl, swap, bias, lit)
                if out is None: continue
                if verdict(out, cons, s, decl): exact += 1
                if cons >= len(s) - 16:
                    err = abs(len(out) - decl)
                    if best is None or err < best[0]:
                        best = (err, len(out), swap, bias, lit)
    print(f"B nibble seg{idx} combos={combos} exact={exact} best_full={best}")

# C LZRW1 shape: 16-bit control, bit=copy
def lzrw(s, decl, flag_le, flag_msb, item_be, len_bias, off_bias, copy_bit):
    out = bytearray(); i = 0
    while i < len(s):
        if i + 2 > len(s): break
        flag = (s[i] | (s[i+1] << 8)) if flag_le else ((s[i] << 8) | s[i+1])
        i += 2
        for k in range(16):
            if i >= len(s): break
            bit = (flag >> (15 - k)) & 1 if flag_msb else (flag >> k) & 1
            if bit == copy_bit:
                if i + 2 > len(s): break
                w = ((s[i] << 8) | s[i+1]) if item_be else (s[i] | (s[i+1] << 8))
                i += 2
                off = (w & 0xfff) + off_bias
                ln = (w >> 12) + len_bias
                if not copy(out, off, ln, decl):
                    return None, i
            else:
                out.append(s[i]); i += 1
                if len(out) > decl: return None, i
    return bytes(out), i

for idx in (2, 3):
    s, decl = streams[idx]
    exact = 0; best = None; combos = 0
    for flag_le in (0, 1):
        for flag_msb in (0, 1):
            for item_be in (0, 1):
                for lb in (0, 1, 2, 3):
                    for ob in (0, 1):
                        for cb in (0, 1):
                            combos += 1
                            out, cons = lzrw(s, decl, flag_le, flag_msb,
                                             item_be, lb, ob, cb)
                            if out is None: continue
                            if verdict(out, cons, s, decl): exact += 1
                            if cons >= len(s) - 16:
                                err = abs(len(out) - decl)
                                if best is None or err < best[0]:
                                    best = (err, len(out), flag_le, flag_msb,
                                            item_be, lb, ob, cb)
    print(f"C lzrw1 seg{idx} combos={combos} exact={exact} best_full={best}")

# D Elias gamma bitstream
class Bits:
    def __init__(self, s, msb):
        self.s = s; self.msb = msb; self.pos = 0
    def bit(self):
        if self.pos >= len(self.s) * 8: return None
        byte = self.s[self.pos >> 3]
        b = (byte >> (7 - (self.pos & 7))) & 1 if self.msb else \
            (byte >> (self.pos & 7)) & 1
        self.pos += 1
        return b
    def bits(self, n):
        v = 0
        for _ in range(n):
            b = self.bit()
            if b is None: return None
            v = (v << 1) | b if self.msb else v | (b << _)
        return v
    def gamma(self, zero_unary):
        n = 0
        while True:
            b = self.bit()
            if b is None or n > 24: return None
            if b != zero_unary: break
            n += 1
        rest = self.bits(n)
        if rest is None: return None
        return (1 << n) | rest

def gamma_lz(s, decl, msb, lit_bit, zero_unary, order, obias, lbias):
    br = Bits(s, msb); out = bytearray()
    while br.pos < len(s) * 8:
        f = br.bit()
        if f is None: break
        if f == lit_bit:
            v = br.bits(8)
            if v is None: break
            out.append(v)
            if len(out) > decl: return None, br.pos // 8
        else:
            a = br.gamma(zero_unary); b = br.gamma(zero_unary)
            if a is None or b is None: break
            off, ln = (a + obias, b + lbias) if order == 0 else \
                (b + obias, a + lbias)
            if not copy(out, off, ln, decl):
                return None, br.pos // 8
        if len(out) == decl:
            break
    return bytes(out), br.pos // 8

for idx in (2, 3):
    s, decl = streams[idx]
    exact = 0; best = None; combos = 0
    for msb in (0, 1):
        for lit in (0, 1):
            for zu in (0, 1):
                for order in (0, 1):
                    for ob in (-1, 0, 1):
                        for lb in (-1, 0, 1, 2):
                            combos += 1
                            out, cons = gamma_lz(s, decl, msb, lit, zu,
                                                 order, ob, lb)
                            if out is None: continue
                            if verdict(out, cons, s, decl): exact += 1
                            if cons >= len(s) - 16:
                                err = abs(len(out) - decl)
                                if best is None or err < best[0]:
                                    best = (err, len(out), msb, lit, zu,
                                            order, ob, lb)
    print(f"D gamma seg{idx} combos={combos} exact={exact} best_full={best}")

# E transforms + flag-byte LZSS (simplified grid)
def flag_lzss(s, decl, msb, lit_bit, obits, minlen):
    out = bytearray(); i = 0; lbits = 16 - obits
    while i < len(s):
        flag = s[i]; i += 1
        for k in range(8):
            bit = (flag >> (7 - k)) & 1 if msb else (flag >> k) & 1
            if bit == lit_bit:
                if i >= len(s): return bytes(out), i
                out.append(s[i]); i += 1
            else:
                if i + 2 > len(s): return bytes(out), i
                w = (s[i] << 8) | s[i+1]; i += 2
                off = (w >> lbits) + 1
                ln = (w & ((1 << lbits) - 1)) + minlen
                if not copy(out, off, ln, decl):
                    return None, i
            if len(out) > decl: return None, i
    return bytes(out), i

def bitrev(b):
    return int(f"{b:08b}"[::-1], 2)
TRANSFORMS = {
    "bitrev": bytes(bitrev(b) for b in range(256)),
    "nibswap": bytes(((b & 15) << 4) | (b >> 4) for b in range(256)),
    "invert": bytes(b ^ 0xff for b in range(256)),
}
for idx in (2, 3):
    s, decl = streams[idx]
    for name, tab in TRANSFORMS.items():
        ts = s.translate(tab)
        exact = 0; combos = 0
        for msb in (0, 1):
            for lit in (0, 1):
                for obits in (10, 11, 12, 13, 14):
                    for minlen in (2, 3):
                        combos += 1
                        out, cons = flag_lzss(ts, decl, msb, lit, obits, minlen)
                        if out is not None and verdict(out, cons, ts, decl):
                            exact += 1
        print(f"E {name}+flaglzss seg{idx} combos={combos} exact={exact}")

# F seg3 tail structure
s, decl = streams[3]
print("F seg3 top bytes", collections.Counter(s).most_common(12))
for lag in (1, 2, 3, 6, 13, 26, 52):
    match = sum(1 for i in range(len(s) - lag) if s[i] == s[i + lag])
    print(f"F seg3 lag{lag} byte-match {match}/{len(s)-lag}={match/(len(s)-lag):.4f}")
tail = s[5546:]
print("F seg3 tail len", len(tail), "head", tail[:60].hex(' '))
unit = tail[:26]
print("F unit26", unit.hex(' '),
      "full repeats", sum(1 for i in range(0, len(tail) - 25, 26)
                          if tail[i:i+26] == unit))
print("F 01 07 06 count", s.count(b"\x01\x07\x06"),
      "positions tail", [i for i in range(len(s)-2)
                         if s[i:i+3] == b"\x01\x07\x06"][-10:])
s2, _ = streams[2]
print("F seg2 top bytes", collections.Counter(s2).most_common(12))
print("F seg2 01 07 06 count", s2.count(b"\x01\x07\x06"))
