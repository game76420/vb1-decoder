#!/usr/bin/env python3
"""WinLite token 文法再攻 v37-C (靜態, 絕不執行/模擬 loader;
unzip 僅解壓串流資料本身, 非執行樣本)。
既有否證 v31-v36: byte/bit/flag LZSS, LZW, RLE, DEFLATE(+zdict),
LZ4/Snappy/LZNT1, LZMA filter, 週期 keystream, escape-byte,
nibble, LZRW1, Elias gamma, byte 變換 flag-LZSS, OPTLOADER/
PKLite NE/PackWin 文法重用, LZO1X-1, word-token, LZ78, BPE,
預置字典 flag-LZSS。
本輪新家族:
A 串流統計 (熵/直方圖/首尾 byte/重複子串)
B PKZIP legacy 經 Info-ZIP unzip: Shrink(1)/Reduce(2-5)/
  Implode(6, 含補 type/dict 頭變體) x offset 0-16
C LZW 網格 (bit order x early-change x max width 12/13/14,
  clear code 有/無) 自寫解碼器+手工向量自測
D Okumura LZSS ring-buffer (N/F/threshold/init/flag 序/
  pos-len 打包變體)
E LZF / FastLZ L1 / LZJB 自寫解碼器 (年代較晚, 便宜否證)
判準: 消耗全部輸入 (容許尾 <=16B) 且輸出恰等 declared。"""
import collections, math, os, struct, subprocess, sys, tempfile, zlib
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

ONLY=os.environ.get('WL_ONLY','')
# A 統計
for idx in (2, 3):
    s, decl = streams[idx]
    cnt = collections.Counter(s); n = len(s)
    ent = -sum(c/n*math.log2(c/n) for c in cnt.values())
    print(f"A seg{idx} entropy={ent:.3f} distinct={len(cnt)} "
          f"top={cnt.most_common(6)} head={s[:32].hex()} tail={s[-16:].hex()}")
    # 最長重複子串 (8-byte 視窗計數)
    w = collections.Counter(s[i:i+8] for i in range(n-8))
    print(f"A seg{idx} 8byte_repeat_max={w.most_common(3)}")

# B PKZIP legacy via unzip
def try_zip(method, payload, decl):
    name = b"X.BIN"
    crc = 0  # unzip -p 仍輸出, CRC 錯只警告
    local = struct.pack("<IHHHHHIIIHH", 0x04034b50, 20, 0, method,
                        0, 0, crc, len(payload), decl, len(name), 0) + name + payload
    cd = struct.pack("<IHHHHHHIIIHHHHHII", 0x02014b50, 20, 20, 0, method,
                     0, 0, crc, len(payload), decl, len(name), 0, 0, 0, 0, 0, 0) + name
    eocd = struct.pack("<IHHHHIIH", 0x06054b50, 0, 0, 1, 1, len(cd),
                       len(local), 0)
    with tempfile.NamedTemporaryFile(suffix=".zip", delete=False) as f:
        f.write(local + cd + eocd); path = f.name
    try:
        r = subprocess.run(["unzip", "-p", path], capture_output=True,
                           timeout=20)
        return r.stdout
    except Exception:
        return b""
    finally:
        os.unlink(path)

for idx in (2, 3):
    s, decl = streams[idx]; exact = 0; best = 0; tries = 0
    for method in (1, 2, 3, 4, 5, 6):
        for off in range(17):
            variants = [s[off:]]
            if method == 6:
                variants += [bytes([t, d]) + s[off:]
                             for t in (0, 1) for d in (4, 5, 6)]
            for v in variants:
                tries += 1
                out = try_zip(method, v, decl)
                best = max(best, len(out))
                if len(out) == decl:
                    exact += 1
                    print(f"B seg{idx} EXACT method={method} off={off}")
    print(f"B pkzip-legacy seg{idx} tries={tries} exact={exact} best_out={best}")

# C LZW 網格
def lzw(s, decl, msb, early, maxw, clear):
    # bit reader
    pos = 0; bitbuf = 0; bitcnt = 0
    def getcode(w):
        nonlocal pos, bitbuf, bitcnt
        while bitcnt < w:
            if pos >= len(s): return None
            bitbuf = (bitbuf << 8) | s[pos] if msb else bitbuf | (s[pos] << bitcnt)
            pos += 1; bitcnt += 8
        if msb:
            code = bitbuf >> (bitcnt - w); bitbuf &= (1 << (bitcnt - w)) - 1
        else:
            code = bitbuf & ((1 << w) - 1); bitbuf >>= w
        bitcnt -= w
        return code
    def fresh():
        t = {i: bytes([i]) for i in range(256)}
        return t, (257 if clear else 256), 9
    table, nxt, w = fresh(); out = bytearray(); prev = None
    while len(out) <= decl:
        if nxt + (1 if early else 0) >= (1 << w) and w < maxw:
            w += 1
        code = getcode(w)
        if code is None: break
        if clear and code == 256:
            table, nxt, w = fresh(); prev = None; continue
        if code in table:
            entry = table[code]
        elif code == nxt and prev is not None:
            entry = prev + prev[:1]
        else:
            return bytes(out), pos, False
        out += entry
        if prev is not None and nxt < (1 << maxw):
            table[nxt] = prev + entry[:1]; nxt += 1
        prev = entry
    return bytes(out), pos, True

# 自測: 手工編碼 'ABABAB' 無 clear, 9-bit LSB
def lzw_selftest():
    codes = [65, 66, 256, 258]  # A B AB ABA -> ABABABA? 驗長度即可
    bits = 0; nb = 0; buf = bytearray()
    for c in codes:
        bits |= c << nb; nb += 9
        while nb >= 8:
            buf.append(bits & 0xFF); bits >>= 8; nb -= 8
    if nb: buf.append(bits & 0xFF)
    out, _, ok = lzw(bytes(buf), 100, False, False, 12, False)
    return ok, out
print("C lzw selftest", lzw_selftest())

for idx in (2, 3):
    s, decl = streams[idx]; exact = 0; tries = 0; best = None
    for msb in (True, False):
        for early in (True, False):
            for maxw in (12, 13, 14):
                for clear in (True, False):
                    for off in range(17):
                        tries += 1
                        out, cons, ok = lzw(s[off:], decl, msb, early, maxw, clear)
                        if ok and verdict(len(out), cons + off, s, decl):
                            exact += 1
                        if ok and (best is None or abs(len(out)-decl) < best[0]):
                            best = (abs(len(out)-decl), len(out), cons+off)
    print(f"C lzw seg{idx} tries={tries} exact={exact} best={best}")

# D Okumura ring-buffer LZSS
def okumura(s, decl, N, F, thr, init, flag_msb, swap):
    # buf = 初始 ring(N) + 已輸出; ring[p] 對應
    # buf[len(buf)-N+((p-r)%N)]
    buf = bytearray([init]) * N
    r = N - F; i = 0; limit = N + decl
    while i < len(s) and len(buf) <= limit:
        flags = s[i]; i += 1
        bits = [(flags >> (7-k)) & 1 for k in range(8)] if flag_msb \
            else [(flags >> k) & 1 for k in range(8)]
        for b in bits:
            if i >= len(s) or len(buf) > limit: break
            if b:
                buf.append(s[i]); i += 1; r = (r+1) % N
            else:
                if i + 1 >= len(s): i = len(s); break
                b0, b1 = s[i], s[i+1]; i += 2
                pos = b0 | ((b1 & 0xF0) << 4); ln = (b1 & 0x0F) + thr + 1
                if pos >= N: return bytes(buf[N:]), i, False
                start = len(buf) - N + ((pos - r) % N)
                if start + ln <= len(buf):
                    buf += buf[start:start+ln]
                else:
                    for k in range(ln):
                        buf.append(buf[start + k])
                r = (r + ln) % N
    return bytes(buf[N:]), i, True

from multiprocessing import Pool as _Pool
def _d_one(args):
    idx,N,F,thr,init,fmsb,off=args
    s,decl=streams[idx]
    out,cons,ok=okumura(s[off:],decl,N,F,thr,init,fmsb,False)
    return idx,ok,len(out),cons+off
for idx in (2, 3):
    s, decl = streams[idx]; exact = 0; tries = 0; best = None
    _jobs=[(idx,N,F,thr,init,fmsb,off) for N in (2048,4096,8192)
           for F in (16,17,18) for thr in (1,2,3) for init in (0,0x20)
           for fmsb in (True,False) for off in range(17)]
    with _Pool(4) as _p:
        for _idx,ok,olen,cons in _p.imap_unordered(_d_one,_jobs,chunksize=16):
            tries+=1
            if ok and verdict(olen,cons,s,decl): exact+=1
            if ok and (best is None or abs(olen-decl)<best[0]):
                best=(abs(olen-decl),olen,cons)
    print(f"D okumura seg{idx} tries={tries} exact={exact} best={best}")
    continue
    for N in (2048, 4096, 8192):
        for F in (16, 17, 18):
            for thr in (1, 2, 3):
                for init in (0, 0x20):
                    for fmsb in (True, False):
                        for off in range(17):
                            tries += 1
                            out, cons, ok = okumura(s[off:], decl, N, F, thr, init, fmsb, False)
                            if ok and verdict(len(out), cons+off, s, decl):
                                exact += 1
                            if ok and (best is None or abs(len(out)-decl) < best[0]):
                                best = (abs(len(out)-decl), len(out), cons+off)
    print(f"D okumura seg{idx} tries={tries} exact={exact} best={best}")

# E LZF / FastLZ L1 / LZJB
def lzf(s, decl):
    i = 0; out = bytearray()
    while i < len(s) and len(out) <= decl:
        ctrl = s[i]; i += 1
        if ctrl < 32:
            ln = ctrl + 1
            if i + ln > len(s): break
            out += s[i:i+ln]; i += ln
        else:
            ln = ctrl >> 5
            if i >= len(s): break
            ref = len(out) - ((ctrl & 0x1F) << 8) - 1
            if ln == 7:
                if i >= len(s): break
                ln += s[i]; i += 1
            if i >= len(s): break
            ref -= s[i]; i += 1
            if ref < 0: return bytes(out), i, False
            for k in range(ln + 2):
                out.append(out[ref + k])
    return bytes(out), i, True

def fastlz1(s, decl):
    i = 0; out = bytearray()
    if not s: return b"", 0, False
    ctrl = s[i] & 31; i += 1
    while True:
        if ctrl >= 32:
            ln = ctrl >> 5; ref = (ctrl & 31) << 8
            if ln == 7:
                if i >= len(s): break
                ln += s[i]; i += 1
            if i >= len(s): break
            ref = len(out) - ref - s[i] - 1; i += 1
            if ref < 0: return bytes(out), i, False
            for k in range(ln + 2):
                out.append(out[ref + k])
        else:
            ln = ctrl + 1
            if i + ln > len(s): break
            out += s[i:i+ln]; i += ln
        if i >= len(s) or len(out) > decl: break
        ctrl = s[i]; i += 1
    return bytes(out), i, True

def lzjb(s, decl):
    i = 0; out = bytearray()
    while i < len(s) and len(out) <= decl:
        ctrl = s[i]; i += 1
        for k in range(8):
            if i >= len(s): break
            if ctrl & (1 << k):
                if i + 1 >= len(s): i = len(s); break
                mlen = (s[i] >> 2) + 3
                off = ((s[i] & 3) << 8) + s[i+1] + 1; i += 2
                ref = len(out) - off
                if ref < 0: return bytes(out), i, False
                for j in range(mlen):
                    out.append(out[ref + j])
            else:
                out.append(s[i]); i += 1
    return bytes(out), i, True

for name, fn in (("lzf", lzf), ("fastlz1", fastlz1), ("lzjb", lzjb)):
    for idx in (2, 3):
        s, decl = streams[idx]; exact = 0; best = None
        for off in range(17):
            out, cons, ok = fn(s[off:], decl)
            if ok and verdict(len(out), cons+off, s, decl):
                exact += 1
            if ok and (best is None or abs(len(out)-decl) < best[0]):
                best = (abs(len(out)-decl), len(out), cons+off)
        print(f"E {name} seg{idx} exact={exact} best={best}")
print("done")
