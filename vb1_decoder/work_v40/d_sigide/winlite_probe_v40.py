#!/usr/bin/env python3
"""WinLite token 文法再攻 v40-D (靜態, 絕不執行/模擬 loader)。
A PKZIP Reduce (method 2-5): 串流包入 zip local header 以 unzip 實解
  (工具支援與否本身即結果; CRC 未知, 以輸出長度/錯誤訊息判讀)。
B LZHUF/lh1 家族 adaptive Huffman LZSS 網格: 固定字母表自適應
  Huffman 樹 (LZHUF 形, freq 初值 1, MAX_FREQ 重構) + ring buffer,
  參數 window bits 11-13 / F 18,60 / threshold 2,3 / bit order
  MSB,LSB / ring init 0x20 / offset 0..1。解碼器以自寫編碼器
  roundtrip 驗證實作內部一致 (非原版 lh1 樣本驗證, 否證強度受限)。
C FGK 形 adaptive Huffman-only (字母表 256, 同 B 樹): ratio 上限檢查。
D seg3 triplet 統計 (3-byte token 圖樣)。
判準: 消耗全部輸入 (容許尾 <=16B) 且輸出恰等 declared。"""
import collections, os, struct, subprocess, sys, tempfile, zlib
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
    print(f"seg{idx} stream={len(s)} declared={decl} "
          f"ratio={decl/len(s):.3f}")

# ---------- A Reduce wrap ----------
def zip_wrap(method, payload, usize):
    name = b"seg.bin"
    crc = 0
    local = struct.pack("<IHHHHHIIIHH", 0x04034b50, 20, 0, method,
                        0, 0, crc, len(payload), usize,
                        len(name), 0) + name + payload
    central = struct.pack(
        "<IHHHHHHIIIHHHHHII", 0x02014b50, 20, 20, 0, method, 0, 0,
        crc, len(payload), usize, len(name), 0, 0, 0, 0, 0,
        0) + name
    end = struct.pack("<IHHHHIIH", 0x06054b50, 0, 0, 1, 1,
                      len(central), len(local), 0)
    return local + central + end

for idx in (2, 3):
    s, decl = streams[idx]
    for method in (2, 3, 4, 5, 1, 6):
        with tempfile.TemporaryDirectory() as td:
            zp = os.path.join(td, "t.zip")
            open(zp, "wb").write(zip_wrap(method, s, decl))
            r = subprocess.run(["unzip", "-o", "-qq", zp, "-d", td],
                               capture_output=True, text=True,
                               timeout=30)
            outp = os.path.join(td, "seg.bin")
            olen = os.path.getsize(outp) if os.path.exists(outp) \
                else None
            msg = (r.stderr or r.stdout).strip().splitlines()
            print(f"A seg{idx} method{method} rc={r.returncode} "
                  f"out_len={olen} declared={decl} "
                  f"msg={msg[:2]}")

# ---------- B/C adaptive Huffman tree (LZHUF shape) ----------
class AdaptTree:
    def __init__(self, n_char):
        self.n = n_char
        self.t = n_char * 2 - 1
        self.r = self.t - 1
        self.freq = [0] * (self.t + 1)
        self.son = [0] * self.t
        self.prnt = [0] * (self.t + n_char)
        for i in range(n_char):
            self.freq[i] = 1
            self.son[i] = i + self.t
            self.prnt[i + self.t] = i
        i, j = 0, n_char
        while j <= self.r:
            self.freq[j] = self.freq[i] + self.freq[i + 1]
            self.son[j] = i
            self.prnt[i] = self.prnt[i + 1] = j
            i += 2; j += 1
        self.freq[self.t] = 0xFFFF
        self.prnt[self.r] = 0

    def reconst(self):
        j = 0
        for i in range(self.t):
            if self.son[i] >= self.t:
                self.freq[j] = (self.freq[i] + 1) // 2
                self.son[j] = self.son[i]
                j += 1
        i, j = 0, self.n
        while j < self.t:
            k = i + 1
            f = self.freq[i] + self.freq[k]
            self.freq[j] = f
            k = j - 1
            while f < self.freq[k]:
                k -= 1
            k += 1
            for ll in range(j, k, -1):
                self.freq[ll] = self.freq[ll - 1]
                self.son[ll] = self.son[ll - 1]
            self.freq[k] = f
            self.son[k] = i
            i += 2; j += 1
        for i in range(self.t):
            k = self.son[i]
            if k >= self.t:
                self.prnt[k] = i
            else:
                self.prnt[k] = self.prnt[k + 1] = i

    def update(self, c):
        if self.freq[self.r] == 0x8000:
            self.reconst()
        c = self.prnt[c + self.t]
        while True:
            self.freq[c] += 1
            k = self.freq[c]
            if k > self.freq[c + 1]:
                ll = c + 1
                while k > self.freq[ll + 1]:
                    ll += 1
                self.freq[c] = self.freq[ll]
                self.freq[ll] = k
                i = self.son[c]; self.prnt[i] = ll
                if i < self.t:
                    self.prnt[i + 1] = ll
                j = self.son[ll]; self.son[ll] = i
                self.prnt[j] = c
                if j < self.t:
                    self.prnt[j + 1] = c
                self.son[c] = j
                c = ll
            c = self.prnt[c]
            if c == 0:
                break

    def decode(self, getbit):
        c = self.son[self.r]
        while c < self.t:
            c += getbit()
            c = self.son[c]
        c -= self.t
        self.update(c)
        return c

    def encode(self, sym, putbit):
        # leaf node = prnt[sym+t]; internal node x children are
        # node indices son[x] (bit0) and son[x]+1 (bit1)
        bits = []
        node = self.prnt[sym + self.t]
        while node != self.r:
            parent = self.prnt[node]
            bits.append(1 if node == self.son[parent] + 1 else 0)
            node = parent
        for b in reversed(bits):
            putbit(b)
        self.update(sym)


class BitReader:
    def __init__(self, s, msb=True):
        self.s = s; self.pos = 0; self.buf = 0; self.n = 0
        self.msb = msb; self.consumed_bits = 0

    def getbit(self):
        if self.n == 0:
            if self.pos >= len(self.s):
                raise EOFError
            self.buf = self.s[self.pos]; self.pos += 1; self.n = 8
        self.consumed_bits += 1
        if self.msb:
            self.n -= 1
            return (self.buf >> self.n) & 1
        b = self.buf & 1; self.buf >>= 1; self.n -= 1
        return b

    def getbits(self, k):
        v = 0
        for _ in range(k):
            v = (v << 1) | self.getbit() if self.msb \
                else v | (self.getbit() << _)
        return v


def lzhuf_decode(s, decl, wbits=12, f=60, thr=2, msb=True,
                 ring_init=0x20):
    n_char = 256 - thr + f
    tree = AdaptTree(n_char)
    r = BitReader(s, msb)
    ring = bytearray([ring_init]) * (1 << wbits)
    rp = (1 << wbits) - f
    out = bytearray()
    while len(out) < decl:
        c = tree.decode(r.getbit)
        if c < 256:
            out.append(c); ring[rp] = c
            rp = (rp + 1) & ((1 << wbits) - 1)
        else:
            ln = c - 256 + thr
            pos = r.getbits(wbits)
            for k in range(ln):
                b = ring[(pos + k) & ((1 << wbits) - 1)]
                out.append(b); ring[rp] = b
                rp = (rp + 1) & ((1 << wbits) - 1)
                if len(out) > decl:
                    raise ValueError("overflow")
    consumed = (r.consumed_bits + 7) // 8
    return bytes(out), consumed


def lzhuf_encode(plain, wbits=12, f=60, thr=2, msb=True):
    """literal-only encoder for decoder implementation validation"""
    n_char = 256 - thr + f
    tree = AdaptTree(n_char)
    bits = []
    for b in plain:
        tree.encode(b, bits.append)
    out = bytearray()
    for i in range(0, len(bits), 8):
        chunk = bits[i:i + 8]
        v = 0
        if msb:
            for b in chunk:
                v = (v << 1) | b
            v <<= (8 - len(chunk))
        else:
            for j, b in enumerate(chunk):
                v |= b << j
        out.append(v)
    return bytes(out)


# self-validation: literal roundtrip both bit orders
for msb in (True, False):
    plain = bytes(range(256)) * 4 + b"hello hello hello" * 20
    enc = lzhuf_encode(plain, msb=msb)
    dec, cons = lzhuf_decode(enc, len(plain), msb=msb)
    print(f"B selftest msb={msb} roundtrip={dec == plain} "
          f"enc={len(enc)} consumed={cons}")

for idx in (2, 3):
    s, decl = streams[idx]
    exact = tried = 0; best = []
    for wbits in (11, 12, 13):
        for f in (18, 60):
            for thr in (2, 3):
                for msb in (True, False):
                    for ri in (0x20,):
                        for off in range(2):
                            tried += 1
                            try:
                                o, cons = lzhuf_decode(
                                    s[off:], decl, wbits, f, thr,
                                    msb, ri)
                            except Exception:
                                continue
                            if len(o) == decl and \
                                    cons >= len(s) - off - 16:
                                exact += 1
                            best.append((abs(cons - (len(s) - off)),
                                         wbits, f, thr, msb, ri, off,
                                         cons))
    best.sort()
    print(f"B seg{idx} LZHUF-family exact={exact}/{tried} "
          f"best_consumed_diff={best[:3]}")

# C Huffman-only
for idx in (2, 3):
    s, decl = streams[idx]
    exact = tried = 0
    for msb in (True, False):
        for off in range(5):
            tried += 1
            tree = AdaptTree(256)
            r = BitReader(s[off:], msb)
            try:
                out = bytearray()
                while len(out) < decl:
                    out.append(tree.decode(r.getbit))
                cons = (r.consumed_bits + 7) // 8
                if cons >= len(s) - off - 16:
                    exact += 1
                print(f"C seg{idx} msb={msb} off={off} "
                      f"consumed={cons}/{len(s) - off}")
            except Exception as e:
                print(f"C seg{idx} msb={msb} off={off} err={e}")
    print(f"C seg{idx} Huffman-only exact={exact}/{tried}")

# D seg3 triplet stats
s, decl = streams[3]
tri = collections.Counter(s[i:i + 3] for i in range(0, len(s) - 2, 3))
print("D seg3 aligned triplet top:", tri.most_common(10))
print("D seg3 triplet distinct:", len(tri), "of", len(s) // 3)
for m in range(3):
    col = s[m::3]
    cnt = collections.Counter(col)
    print(f"D seg3 mod3={m} top={cnt.most_common(5)} "
          f"distinct={len(cnt)}")
print("未測/受限明標: DIET (無規格/樣本), lh1 原版 p_code 位置表"
      "未重現 (B 為家族形網格), Reduce 見 A 工具結果")
