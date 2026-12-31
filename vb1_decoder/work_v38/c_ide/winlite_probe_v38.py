#!/usr/bin/env python3
"""WinLite token 文法再攻 v38-C (靜態, 絕不執行/模擬 loader)。
既有否證 v31-v37 見 winlite_layout blocker。本輪新家族:
A LZEXE 0.91 bit 文法重用 (解碼器既有文法轉寫, LSB bitstream;
  含 flag 極性/短長 match 交換變體)
B EXEPACK 反向 RLE 文法重用 (opcode B0-B3, 正/反向)
C LArc -lz5-/-lzs- plain LZSS (公開規格: flag byte LSB first,
  絕對 ring 位置, lz5 起點 4078/4KB+固定初值圖樣; lzs 2KB)
D LZH -lh5-/-lh4- static Huffman (自寫解碼器依公開參數
  NC=510/NT=19/NP=14/CBIT=9/TBIT=5/PBIT=4, MSB bitstream;
  無真 lh5 樣本驗證自寫解碼器, 明標否證強度受限)
E 串流變換後 flag-LZSS: byte-pair swap / bit-reverse /
  reverse / nibble swap x flag 極性 x offset/len 打包 4 型
F 統計深化: seg3 尾段週期結構、autocorrelation、byte 對
判準: 消耗全部輸入 (容許尾 <=16B) 且輸出恰等 declared。
PKZIP Reduce / lh1 adaptive Huffman / DIET: 規格複雜且無
工具/樣本驗證自寫實作, 本輪未測明標。"""
import collections, math, os, struct, sys
sys.path.insert(0, '.')
import vb1_decoder as D

data = open('../../work_v31/c_ide_ne/samples/WINLITE.EXE', 'rb').read()
ne = D._ne_parse(data); lay = D.winlite_layout(data)
streams = {}
for seg, info in zip(ne['segments'], lay['segments']):
    streams[seg['index']] = (
        data[seg['offset']:seg['offset'] + info['stream_end_inferred']],
        seg['length'])
for idx in (2, 3):
    s, decl = streams[idx]
    print(f"seg{idx} stream={len(s)} declared={decl} ratio={decl/len(s):.3f}")

def verdict(out_len, consumed, s, decl):
    return out_len == decl and consumed >= len(s) - 16

# ---------- A LZEXE grammar ----------
class LsbBits:
    def __init__(self, s):
        self.s = s; self.pos = 0; self.buf = 0; self.n = 0
    def bit(self):
        if self.n == 0:
            if self.pos >= len(self.s):
                raise EOFError
            self.buf = self.s[self.pos]; self.pos += 1; self.n = 8
        b = self.buf & 1; self.buf >>= 1; self.n -= 1
        return b
    def byte(self):
        # LZEXE: byte 讀取與 bit 串流交錯 (bit buffer 內 byte 對齊
        # 由 _LsbBitReader 規格: 直接讀下一 byte, bit buffer 保留)
        if self.pos >= len(self.s):
            raise EOFError
        b = self.s[self.pos]; self.pos += 1
        return b

def lzexe_try(s, decl, lit_bit=1, swap_short_long=False):
    r = LsbBits(s); out = bytearray()
    try:
        while len(out) <= decl:
            if r.bit() == lit_bit:
                out.append(r.byte()); continue
            second = r.bit()
            is_short = (second == 0) != swap_short_long
            if is_short:
                length = (r.bit() << 1) + r.bit() + 2
                dist = 0x100 - r.byte()
            else:
                lb = r.byte(); hb = r.byte()
                dist = 0x2000 - (((hb & 0xF8) << 5) | lb)
                if hb & 7:
                    length = (hb & 7) + 2
                else:
                    xb = r.byte()
                    if xb == 0:
                        break
                    if xb == 1:
                        continue
                    length = xb + 1
            if dist <= 0 or dist > len(out):
                return None, r.pos
            for _ in range(length):
                out.append(out[-dist])
    except EOFError:
        pass
    return bytes(out), r.pos

# self-test LZEXE decoder vs decoder's own _LsbBitReader semantics:
# encode literal-only stream: bits 1 + byte interleaved is encoder-side
# complex; instead verify against known: all-0xFF stream => literal bits
o, c = lzexe_try(b'\xff' * 20, 100)
print("A selftest all-FF out_len", len(o) if o else None, "consumed", c)
for idx in (2, 3):
    s, decl = streams[idx]; exact = 0; best = []
    for off in range(17):
        for lit in (1, 0):
            for sw in (False, True):
                o, c = lzexe_try(s[off:], decl, lit, sw)
                if o is not None:
                    if verdict(len(o), c + off, s, decl):
                        exact += 1
                    best.append((abs(len(o) - decl), off, lit, sw, len(o), c + off))
    best.sort()
    print(f"A seg{idx} LZEXE grammar exact={exact} best={best[:2]}")

# ---------- B EXEPACK RLE ----------
def exepack_try(s, decl, reverse=True):
    buf = bytearray(s)
    if len(buf) < decl:
        buf += b'\x00' * (decl - len(buf))
    src, dst = len(s), decl
    if not reverse:
        # forward variant: opcode, count u16 LE, payload
        pos = 0; out = bytearray()
        try:
            while pos < len(s) and len(out) <= decl:
                op = s[pos]; pos += 1
                if op == 0xFF and not out:
                    continue
                if not 0xB0 <= op <= 0xB3:
                    return None, pos
                count = struct.unpack_from('<H', s, pos)[0]; pos += 2
                if op in (0xB0, 0xB1):
                    out += bytes([s[pos]]) * count; pos += 1
                else:
                    out += s[pos:pos + count]; pos += count
                if op in (0xB1, 0xB3):
                    break
        except Exception:
            return None, pos
        return bytes(out), pos
    try:
        while True:
            if src < 1:
                return None, src
            src -= 1; opcode = buf[src]
            if 0xB0 <= opcode <= 0xB3:
                if src < 2:
                    return None, src
                src -= 1; count = buf[src] << 8
                src -= 1; count |= buf[src]
                if dst < count:
                    return None, src
                if opcode in (0xB0, 0xB1):
                    if src < 1:
                        return None, src
                    src -= 1; n = buf[src]
                    for _ in range(count):
                        dst -= 1; buf[dst] = n
                else:
                    if src < count:
                        return None, src
                    for _ in range(count):
                        src -= 1; dst -= 1; buf[dst] = buf[src]
                if opcode in (0xB1, 0xB3):
                    break
            elif opcode == 0xFF and dst == decl:
                continue
            else:
                return None, src
    except Exception:
        return None, src
    return bytes(buf[:decl]), len(s) - src

for idx in (2, 3):
    s, decl = streams[idx]; exact = 0; tried = 0
    for off in range(17):
        for rev in (True, False):
            tried += 1
            o, c = exepack_try(s[off:], decl, rev)
            if o is not None and verdict(len(o), c + off, s, decl):
                exact += 1
    print(f"B seg{idx} EXEPACK RLE exact={exact}/{tried}")

# ---------- C LArc lz5/lzs ----------
def lz5_try(s, decl, dicbit=12, start=None, init='pattern',
            flag_lit=1):
    N = 1 << dicbit
    if init == 'pattern' and N == 4096:
        ring = bytearray()
        for b in range(256):
            ring += bytes([b]) * 13
        ring += bytes(range(256)) + bytes(range(255, -1, -1))
        ring += b'\x00' * 128 + b' ' * 110 + b'\x00' * 18
        ring = ring[:N].ljust(N, b'\x00')
    elif init == 'space':
        ring = bytearray(b' ' * N)
    else:
        ring = bytearray(N)
    rpos = (N - 18) if start is None else start  # 4078 for 4096
    out = bytearray(); pos = 0
    try:
        while pos < len(s) and len(out) <= decl:
            flags = s[pos]; pos += 1
            for i in range(8):
                if len(out) > decl:
                    break
                if ((flags >> i) & 1) == flag_lit:
                    b = s[pos]; pos += 1
                    out.append(b); ring[rpos] = b
                    rpos = (rpos + 1) & (N - 1)
                else:
                    b1, b2 = s[pos], s[pos + 1]; pos += 2
                    p = b1 | ((b2 & 0xF0) << 4)
                    length = (b2 & 0x0F) + 3
                    p &= (N - 1)
                    for k in range(length):
                        b = ring[(p + k) & (N - 1)]
                        out.append(b); ring[rpos] = b
                        rpos = (rpos + 1) & (N - 1)
    except IndexError:
        pass
    return bytes(out), pos

for idx in (2, 3):
    s, decl = streams[idx]; exact = 0; tried = 0; best = []
    for dicbit in (11, 12):
        for init in ('pattern', 'space', 'zero'):
            for flag_lit in (1, 0):
                for off in range(17):
                    tried += 1
                    o, c = lz5_try(s[off:], decl, dicbit,
                                   init=init, flag_lit=flag_lit)
                    if verdict(len(o), c + off, s, decl):
                        exact += 1
                    best.append((abs(len(o) - decl), dicbit, init,
                                 flag_lit, off, len(o), c + off))
    best.sort()
    print(f"C seg{idx} LArc lz5/lzs exact={exact}/{tried} best={best[:2]}")

# ---------- D LZH lh5/lh4 static Huffman (self-written) ----------
class MsbBits:
    def __init__(self, s):
        self.s = s; self.pos = 0; self.buf = 0; self.n = 0
    def getbits(self, n):
        while self.n < n:
            b = self.s[self.pos] if self.pos < len(self.s) else 0
            self.pos += 1
            self.buf = (self.buf << 8) | b; self.n += 8
        self.n -= n
        return (self.buf >> self.n) & ((1 << n) - 1) if n else 0
    def peek(self, n):
        while self.n < n:
            b = self.s[self.pos] if self.pos < len(self.s) else 0
            self.pos += 1
            self.buf = (self.buf << 8) | b; self.n += 8
        return (self.buf >> (self.n - n)) & ((1 << n) - 1)

def make_table(lengths, tablebits):
    # canonical Huffman; returns dict (len,code)->sym, validates Kraft
    maxlen = max(lengths) if lengths else 0
    if maxlen == 0:
        return {}
    bl_count = collections.Counter(l for l in lengths if l)
    code = 0; next_code = {}
    for bits in range(1, maxlen + 1):
        code = (code + bl_count.get(bits - 1, 0)) << 1
        next_code[bits] = code
    table = {}
    for sym, l in enumerate(lengths):
        if l:
            table[(l, next_code[l])] = sym
            next_code[l] += 1
    # Kraft check
    kraft = sum(2.0 ** -l for l in lengths if l)
    if kraft > 1.0 + 1e-9:
        raise ValueError(f"overfull kraft={kraft}")
    return table

def huff_decode(r, table, maxlen=16):
    code = 0
    for l in range(1, maxlen + 1):
        code = (code << 1) | r.getbits(1)
        if (l, code) in table:
            return table[(l, code)]
    raise ValueError("bad huffman code")

NC, NT, CBIT, TBIT, PBIT = 510, 19, 9, 5, 4

def lh5_try(s, decl, np_=14):
    r = MsbBits(s); out = bytearray(); blocksize = 0
    pt_table = c_table = None
    def read_pt_len(n, nbit, i_special):
        cnt = r.getbits(nbit)
        lengths = [0] * n
        if cnt == 0:
            c = r.getbits(nbit)
            return [0] * n, {(0, 0): c}, c
        i = 0
        while i < cnt:
            c = r.peek(3)
            if c < 7:
                r.getbits(3)
            else:
                r.getbits(3)
                mask = 1 << 12
                while r.peek(13) & mask:
                    c += 1; r.getbits(1)
                    if c > 16:
                        raise ValueError("pt len too long")
            if i >= n:
                raise ValueError("pt overflow")
            lengths[i] = c; i += 1
            if i == i_special:
                c2 = r.getbits(2)
                for _ in range(c2):
                    if i >= n:
                        raise ValueError("pt overflow2")
                    lengths[i] = 0; i += 1
        return lengths, make_table(lengths, 8), None
    def read_c_len():
        cnt = r.getbits(CBIT)
        lengths = [0] * NC
        if cnt == 0:
            c = r.getbits(CBIT)
            return [0] * NC, {(0, 0): c}, c
        i = 0
        while i < cnt:
            if pt_fixed is not None:
                c = pt_fixed
            else:
                c = huff_decode(r, pt_table)
            if c <= 2:
                if c == 0:
                    run = 1
                elif c == 1:
                    run = r.getbits(4) + 3
                else:
                    run = r.getbits(CBIT) + 20
                for _ in range(run):
                    if i >= NC:
                        raise ValueError("c overflow")
                    lengths[i] = 0; i += 1
            else:
                if i >= NC:
                    raise ValueError("c overflow2")
                lengths[i] = c - 2; i += 1
        return lengths, make_table(lengths, 12), None
    try:
        while len(out) < decl:
            if blocksize == 0:
                blocksize = r.getbits(16)
                if blocksize == 0:
                    break
                pt_len, pt_table, pt_fixed = read_pt_len(NT, TBIT, 3)
                c_len, c_table, c_fixed = read_c_len()
                p_len, p_table, p_fixed = read_pt_len(np_, PBIT, -1)
            blocksize -= 1
            sym = c_fixed if c_fixed is not None else \
                huff_decode(r, c_table)
            if sym < 256:
                out.append(sym)
            else:
                length = sym - 256 + 3
                j = p_fixed if p_fixed is not None else \
                    huff_decode(r, p_table)
                if j:
                    j = (1 << (j - 1)) + r.getbits(j - 1)
                dist = j + 1
                if dist > len(out):
                    return None, r.pos
                for _ in range(length):
                    out.append(out[-dist])
            if len(out) > decl:
                break
    except (ValueError, IndexError):
        return None, r.pos
    return bytes(out), r.pos

for idx in (2, 3):
    s, decl = streams[idx]; exact = 0; tried = 0; results = []
    for np_ in (14, 15):
        for off in range(17):
            tried += 1
            o, c = lh5_try(s[off:], decl, np_)
            if o is not None:
                results.append((off, np_, len(o), c + off))
                if verdict(len(o), c + off, s, decl):
                    exact += 1
    print(f"D seg{idx} LZH lh5/lh4 exact={exact}/{tried} "
          f"nonerror={results[:4]}")

# ---------- E transforms + flag-LZSS ----------
def flag_lzss(s, decl, flag_lit=1, pack=0):
    out = bytearray(); pos = 0
    try:
        while pos < len(s) and len(out) <= decl:
            flags = s[pos]; pos += 1
            for i in range(8):
                if len(out) > decl:
                    break
                if ((flags >> i) & 1) == flag_lit:
                    out.append(s[pos]); pos += 1
                else:
                    b1, b2 = s[pos], s[pos + 1]; pos += 2
                    if pack == 0:
                        dist = ((b1 & 0xF0) << 4) | b2
                        length = (b1 & 0x0F) + 3
                    elif pack == 1:
                        dist = b1 | ((b2 & 0xF0) << 4)
                        length = (b2 & 0x0F) + 3
                    elif pack == 2:
                        dist = (b1 << 4) | (b2 >> 4)
                        length = (b2 & 0x0F) + 3
                    else:
                        dist = ((b2 & 0x0F) << 8) | b1
                        length = (b2 >> 4) + 3
                    dist += 1
                    if dist > len(out):
                        return None, pos
                    for _ in range(length):
                        out.append(out[-dist])
    except IndexError:
        pass
    return bytes(out), pos

def transforms(s):
    yield 'pairswap', bytes(b for i in range(0, len(s) - 1, 2)
                            for b in (s[i + 1], s[i])) + \
        (s[-1:] if len(s) % 2 else b'')
    yield 'bitrev', bytes(int(f'{b:08b}'[::-1], 2) for b in s)
    yield 'reverse', s[::-1]
    yield 'nibswap', bytes(((b & 0x0F) << 4) | (b >> 4) for b in s)
    yield 'xorFF', bytes(b ^ 0xFF for b in s)

for idx in (2, 3):
    s, decl = streams[idx]; exact = 0; tried = 0
    for tname, ts in transforms(s):
        for flag_lit in (1, 0):
            for pack in range(4):
                for off in range(17):
                    tried += 1
                    o, c = flag_lzss(ts[off:], decl, flag_lit, pack)
                    if o is not None and \
                            verdict(len(o), c + off, s, decl):
                        exact += 1
    print(f"E seg{idx} transform+flag-LZSS exact={exact}/{tried}")

# ---------- F statistics ----------
for idx in (2, 3):
    s, decl = streams[idx]
    # autocorrelation of byte equality at lags 1..64
    ac = []
    for lag in range(1, 65):
        eq = sum(1 for i in range(len(s) - lag) if s[i] == s[i + lag])
        ac.append((eq / (len(s) - lag), lag))
    ac.sort(reverse=True)
    print(f"F seg{idx} autocorr top={[(round(a,4),l) for a,l in ac[:5]]} "
          f"lag1={ac and round(sum(1 for i in range(len(s)-1) if s[i]==s[i+1])/(len(s)-1),4)}")
    print(f"F seg{idx} tail64={s[-64:].hex()}")
    # position mod 8 byte distribution chi-ish: mean per mod class
    means = [round(sum(s[i::8]) / len(s[i::8]), 1) for i in range(8)]
    print(f"F seg{idx} mod8 means={means}")
