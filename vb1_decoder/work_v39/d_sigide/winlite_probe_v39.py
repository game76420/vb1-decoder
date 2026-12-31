#!/usr/bin/env python3
"""WinLite token 文法再攻 v39-D (靜態, 絕不執行/模擬 loader)。
新家族 (v31-v38 已否證清單見 winlite_layout blocker):
A KWAJ method3 LZ+Huffman 文法重用 (解碼器既有 _ms_lzhuff, 已驗證實作)
B LZH/ARJ static Huffman 參數網格: NC 510/512, NP 14..17 (lh4/5/6/7,
  ARJ NP16), PBIT 4..6, offset 0..16 (自寫解碼器, 無真 lh6/ARJ 樣本
  驗證, 否證強度受限明標; lh5 參數與 v38 同為對照)
C LZW 家族: Unix compress .Z (LSB, block/non-block, maxbits 12..16),
  GIF LZW (LSB mincode 8), ARC crunch 形 (MSB 9..12bit + RLE 0x90 前處理
  變體), offset 0..16
D 統計: lag 1..32 相等率, mod 2/3/4 類別熵/均值, head/tail hex
判準: 消耗全部輸入 (容許尾 <=16B) 且輸出恰等 declared。
未測明標: PKZIP Reduce (unzip COPYRIGHT_CLEAN 不支援, 自寫無驗證樣本),
LZH lh1 adaptive Huffman, DIET。"""
import collections, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import backup_v38_decoder as D

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
data = open(os.path.join(ROOT, "work_v31/c_ide_ne/samples/WINLITE.EXE"), "rb").read()
ne = D._ne_parse(data); lay = D.winlite_layout(data)
streams = {}
for seg, info in zip(ne["segments"], lay["segments"]):
    streams[seg["index"]] = (
        data[seg["offset"]:seg["offset"] + info["stream_end_inferred"]],
        seg["length"])
for idx in (2, 3):
    s, decl = streams[idx]
    print(f"seg{idx} stream={len(s)} declared={decl} ratio={decl/len(s):.3f} "
          f"head={s[:32].hex()} tail={s[-32:].hex()}")

def verdict(out_len, consumed, s, decl):
    return out_len == decl and consumed >= len(s) - 16

# ---------- A KWAJ method3 ----------
for idx in (2, 3):
    s, decl = streams[idx]; exact = 0; tried = 0; best = []
    for off in range(17):
        tried += 1
        try:
            o = D._ms_lzhuff(s[off:], decl)
        except Exception:
            o = b""
        if len(o) == decl:
            exact += 1
        best.append((abs(len(o) - decl), off, len(o)))
    best.sort()
    print(f"A seg{idx} KWAJ-LZHuffman exact_len={exact}/{tried} best={best[:3]} "
          f"(消耗量 _ms_lzhuff 不回報, exact 僅長度判準明標)")

# ---------- B LZH/ARJ static Huffman param grid ----------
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

def make_table(lengths):
    maxlen = max(lengths) if lengths else 0
    if maxlen == 0:
        return {}
    bl = collections.Counter(l for l in lengths if l)
    code = 0; next_code = {}
    for bits in range(1, maxlen + 1):
        code = (code + bl.get(bits - 1, 0)) << 1
        next_code[bits] = code
    table = {}
    for sym, l in enumerate(lengths):
        if l:
            table[(l, next_code[l])] = sym
            next_code[l] += 1
    if sum(2.0 ** -l for l in lengths if l) > 1.0 + 1e-9:
        raise ValueError("kraft")
    return table

def huff_decode(r, table, maxlen=16):
    code = 0
    for l in range(1, maxlen + 1):
        code = (code << 1) | r.getbits(1)
        if (l, code) in table:
            return table[(l, code)]
    raise ValueError("bad code")

def lh_try(s, decl, nc=510, np_=14, pbit=4, nt=19, cbit=9, tbit=5):
    r = MsbBits(s); out = bytearray(); blocksize = 0
    pt_table = c_table = None
    def read_pt_len(n, nbit, i_special):
        cnt = r.getbits(nbit)
        lengths = [0] * n
        if cnt == 0:
            c = r.getbits(nbit)
            return [0] * n, {}, c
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
                        raise ValueError("pt long")
            if i >= n:
                raise ValueError("pt overflow")
            lengths[i] = c; i += 1
            if i == i_special:
                c2 = r.getbits(2)
                for _ in range(c2):
                    if i >= n:
                        raise ValueError("pt overflow2")
                    lengths[i] = 0; i += 1
        return lengths, make_table(lengths), None
    def read_c_len():
        cnt = r.getbits(cbit)
        lengths = [0] * nc
        if cnt == 0:
            c = r.getbits(cbit)
            return [0] * nc, {}, c
        i = 0
        while i < cnt:
            c = pt_fixed if pt_fixed is not None else huff_decode(r, pt_table)
            if c <= 2:
                run = 1 if c == 0 else (r.getbits(4) + 3 if c == 1
                                        else r.getbits(cbit) + 20)
                for _ in range(run):
                    if i >= nc:
                        raise ValueError("c overflow")
                    lengths[i] = 0; i += 1
            else:
                if i >= nc:
                    raise ValueError("c overflow2")
                lengths[i] = c - 2; i += 1
        return lengths, make_table(lengths), None
    try:
        while len(out) < decl:
            if blocksize == 0:
                blocksize = r.getbits(16)
                if blocksize == 0:
                    break
                _, pt_table, pt_fixed = read_pt_len(nt, tbit, 3)
                _, c_table, c_fixed = read_c_len()
                _, p_table, p_fixed = read_pt_len(np_, pbit, -1)
            blocksize -= 1
            sym = c_fixed if c_fixed is not None else huff_decode(r, c_table)
            if sym < 256:
                out.append(sym)
            else:
                length = sym - 256 + 3
                j = p_fixed if p_fixed is not None else huff_decode(r, p_table)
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
    s, decl = streams[idx]; exact = 0; tried = 0; nonerr = 0
    for nc in (510, 512):
        for np_, pbit in ((14, 4), (15, 4), (16, 5), (17, 6), (16, 4), (17, 5)):
            for off in range(17):
                tried += 1
                o, c = lh_try(s[off:], decl, nc, np_, pbit)
                if o is not None:
                    nonerr += 1
                    if verdict(len(o), c + off, s, decl):
                        exact += 1
    print(f"B seg{idx} LZH/ARJ param grid exact={exact}/{tried} nonerror={nonerr}")

# ---------- C LZW family ----------
def lzw_try(s, decl, order="lsb", maxbits=12, block=False, clear=None,
            first_code=256, code_start_bits=9):
    # generic LZW: codes packed LSB or MSB, width grows
    out = bytearray()
    table = {i: bytes([i]) for i in range(256)}
    next_code = first_code
    width = code_start_bits
    prev = None
    bitpos = 0
    total_bits = len(s) * 8
    def read_code():
        nonlocal bitpos
        if bitpos + width > total_bits:
            return None
        v = 0
        for k in range(width):
            byte = s[(bitpos + k) // 8]
            if order == "lsb":
                bit = (byte >> ((bitpos + k) % 8)) & 1
                v |= bit << k
            else:
                bit = (byte >> (7 - (bitpos + k) % 8)) & 1
                v = (v << 1) | bit
        bitpos += width
        return v
    try:
        while len(out) <= decl:
            code = read_code()
            if code is None:
                break
            if clear is not None and code == clear:
                table = {i: bytes([i]) for i in range(256)}
                next_code = first_code
                width = code_start_bits
                prev = None
                # compress .Z: align to width*8 bit boundary on clear/grow
                if block:
                    blk = width * 8
                    bitpos = ((bitpos + blk - 1) // blk) * blk
                continue
            if code in table:
                entry = table[code]
            elif code == next_code and prev is not None:
                entry = prev + prev[:1]
            else:
                return None, bitpos // 8
            out += entry
            if prev is not None and next_code < (1 << maxbits):
                table[next_code] = prev + entry[:1]
                next_code += 1
                if next_code >= (1 << width) and width < maxbits:
                    width += 1
                    if block:
                        blk = width * 8
                        bitpos = ((bitpos + blk - 1) // blk) * blk
            prev = entry
    except (IndexError, KeyError):
        return None, bitpos // 8
    return bytes(out), bitpos // 8

for idx in (2, 3):
    s, decl = streams[idx]; exact = 0; tried = 0; nonerr = 0; best = []
    variants = []
    for maxbits in (12, 13, 14, 16):
        variants.append((f"compressZ-block{maxbits}",
                         dict(order="lsb", maxbits=maxbits, block=True,
                              clear=256, first_code=257)))
        variants.append((f"compressZ-noblock{maxbits}",
                         dict(order="lsb", maxbits=maxbits, block=False,
                              clear=None, first_code=256)))
    variants.append(("gif-lzw", dict(order="lsb", maxbits=12, block=False,
                                     clear=256, first_code=258)))
    for maxbits in (12, 13):
        variants.append((f"arc-crunch-msb{maxbits}",
                         dict(order="msb", maxbits=maxbits, block=False,
                              clear=None, first_code=256)))
        variants.append((f"lzw-msb{maxbits}",
                         dict(order="msb", maxbits=maxbits, block=False,
                              clear=256, first_code=257)))
    for name, kw in variants:
        for off in range(17):
            tried += 1
            o, c = lzw_try(s[off:], decl, **kw)
            if o is not None:
                nonerr += 1
                if verdict(len(o), c + off, s, decl):
                    exact += 1
                best.append((abs(len(o) - decl), name, off, len(o), c + off))
    best.sort()
    print(f"C seg{idx} LZW family exact={exact}/{tried} nonerror={nonerr} "
          f"best={best[:3]}")

# ---------- D statistics ----------
for idx in (2, 3):
    s, decl = streams[idx]
    ac = []
    for lag in range(1, 33):
        eq = sum(1 for i in range(len(s) - lag) if s[i] == s[i + lag])
        ac.append((round(eq / (len(s) - lag), 4), lag))
    print(f"D seg{idx} lag-eq top={sorted(ac, reverse=True)[:6]} lag1-4={ac[:4]}")
    for mod in (2, 3, 4):
        parts = []
        for r_ in range(mod):
            sub = s[r_::mod]
            cnt = collections.Counter(sub)
            n = len(sub)
            ent = -sum(c / n * math.log2(c / n) for c in cnt.values())
            parts.append((round(ent, 3), round(sum(sub) / n, 1)))
        print(f"D seg{idx} mod{mod} (entropy,mean)={parts}")
    cnt = collections.Counter(s)
    print(f"D seg{idx} top bytes={cnt.most_common(8)} zero={cnt[0]}")
print("未測明標: PKZIP Reduce / lh1 adaptive / DIET (無驗證樣本)")
