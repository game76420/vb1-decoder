#!/usr/bin/env python3
"""WinLite token 文法再攻 v36-C (靜態, 絕不執行/模擬 loader)。
既有否證: byte/bit/flag LZSS, LZW, RLE, DEFLATE, LZ4/Snappy/
LZNT1, LZMA filter, 週期 keystream, escape-byte, nibble, LZRW1,
Elias gamma, byte 變換 flag-LZSS (v31-v35)。
本輪新家族:
A OPTLOADER LZ 文法重用 (解碼器 _opt_lz_decompress, offset 0-16)
B PKLite NE 文法重用 (補 0x80 頭變體, offset 0-16)
C PackWin LZ 文法重用 (offset 0-16)
D LZO1X-1 形 (自寫解碼器, 手工向量自測後試解, offset 0-16)
E word-token LZ (u16 flag bit + literal/copy 分割網格)
F LZ78 (index,char) 對形
G BPE (byte-pair 表頭變體)
H 預置字典 flag-byte LZSS (字典=seg1 明文尾/零/空白)
I raw DEFLATE + 預置字典 seg1 (zlib zdict, offset 0-16)
判準: 消耗全部輸入 (容許尾 <=16B) 且輸出恰等 declared。"""
import sys, zlib
sys.path.insert(0, '.')
import vb1_decoder as D

data = open('../../work_v31/c_ide_ne/samples/WINLITE.EXE', 'rb').read()
ne = D._ne_parse(data); lay = D.winlite_layout(data)
streams = {}
for seg, info in zip(ne['segments'], lay['segments']):
    streams[seg['index']] = (
        data[seg['offset']:seg['offset'] + info['stream_end_inferred']],
        seg['length'])
seg1 = streams[1][0]
for idx in (2, 3):
    s, decl = streams[idx]
    print(f"seg{idx} stream={len(s)} declared={decl} ratio={decl/len(s):.3f}")

def verdict(out_len, consumed, s, decl):
    return out_len == decl and consumed >= len(s) - 16

# A OPTLOADER
for idx in (2, 3):
    s, decl = streams[idx]; exact = 0; notes = []
    for off in range(17):
        try:
            out = bytearray(decl)
            cons, olen = D._opt_lz_decompress(s, off, out, 0)
            notes.append((off, cons, olen))
            if verdict(olen, cons, s, decl): exact += 1
        except Exception as e:
            notes.append((off, type(e).__name__))
    print(f"A optloader seg{idx} exact={exact} {notes[:4]}")

# B PKLite NE (補頭: saved_n=0)
for idx in (2, 3):
    s, decl = streams[idx]; exact = 0; notes = []
    for off in range(17):
        for hdr in (b'\x80', b''):
            try:
                plain, cons, _n = D._pklite_ne_decompress(
                    hdr + s[off:], decl)
                notes.append((off, len(hdr), cons, len(plain)))
                if verdict(len(plain), cons - len(hdr) + off, s, decl):
                    exact += 1
            except Exception as e:
                pass
    print(f"B pklite_ne seg{idx} exact={exact} ok_notes={notes[:4]}")

# C PackWin
for idx in (2, 3):
    s, decl = streams[idx]; exact = 0; notes = []
    for off in range(17):
        try:
            out = D.decompress_packwin_lz(s[off:], decl)
            notes.append((off, len(out) if out else None))
            if out and len(out) == decl: exact += 1
        except Exception:
            pass
    print(f"C packwin seg{idx} exact={exact} ok_notes={notes[:4]}")

# D LZO1X-1
def lzo1x(s, decl):
    ip = 0; out = bytearray()
    def copy_match(dist, ln):
        if dist <= 0 or dist > len(out) or len(out) + ln > decl:
            raise ValueError('match')
        start = len(out) - dist
        for i in range(ln):
            out.append(out[start + i])
    if not s: raise ValueError('empty')
    if s[0] > 17:
        t = s[0] - 17; ip = 1
        if t < 4:
            # match_next with t literals handled below via state
            out += s[ip:ip + t]; ip += t
            state = t
            goto_match_next = True
        else:
            out += s[ip:ip + t]; ip += t
            goto_match_next = False
            state = 0
            # first_literal_run
            t = s[ip]; ip += 1
            if t < 16:
                dist = 1 + (t >> 2) + (s[ip] << 2); ip += 1
                copy_match(dist, 3)
                state = t & 3
                goto_match_next = True
            else:
                goto_match_next = False
                # fallthrough to match with t
                return _lzo_match(s, ip, out, decl, t, copy_match)
        if goto_match_next:
            return _lzo_match_next(s, ip, out, decl, state, copy_match)
    return _lzo_loop(s, ip, out, decl, copy_match)

def _lzo_match_next(s, ip, out, decl, state, copy_match):
    # state = literal count already copied (0-3); next token is match
    while True:
        if state == 0:
            return _lzo_loop(s, ip, out, decl, copy_match)
        t = s[ip]; ip += 1
        out += s[ip:ip + state]; ip += state
        # now match token t
        ip2, state = _lzo_one_match(s, ip, out, decl, t, copy_match)
        ip = ip2
        if ip is None:
            return bytes(out), ip2

def _lzo_loop(s, ip, out, decl, copy_match):
    while True:
        t = s[ip]; ip += 1
        if t >= 16:
            ip, state = _lzo_one_match(s, ip, out, decl, t, copy_match)
            if ip is None: return bytes(out), len(s)
            # match_done: state literals then match
            while state:
                t = s[ip]; ip += 1
                out += s[ip:ip + state]; ip += state
                ip, state = _lzo_one_match(s, ip, out, decl, t, copy_match)
                if ip is None: return bytes(out), len(s)
            continue
        # literal run
        if t == 0:
            while s[ip] == 0:
                t += 255; ip += 1
            t += 15 + s[ip]; ip += 1
        ln = t + 3
        out += s[ip:ip + ln]; ip += ln
        if len(out) > decl: raise ValueError('over')
        # first_literal_run
        t = s[ip]; ip += 1
        if t >= 16:
            ip, state = _lzo_one_match(s, ip, out, decl, t, copy_match)
            if ip is None: return bytes(out), len(s)
            while state:
                t = s[ip]; ip += 1
                out += s[ip:ip + state]; ip += state
                ip, state = _lzo_one_match(s, ip, out, decl, t, copy_match)
                if ip is None: return bytes(out), len(s)
            continue
        dist = 1 + (t >> 2) + (s[ip] << 2); ip += 1
        copy_match(dist, 3)
        state = t & 3
        while state:
            t = s[ip]; ip += 1
            out += s[ip:ip + state]; ip += state
            ip, state = _lzo_one_match(s, ip, out, decl, t, copy_match)
            if ip is None: return bytes(out), len(s)

def _lzo_match(s, ip, out, decl, t, copy_match):
    ip, state = _lzo_one_match(s, ip, out, decl, t, copy_match)
    if ip is None: return bytes(out), len(s)
    while state:
        t = s[ip]; ip += 1
        out += s[ip:ip + state]; ip += state
        ip, state = _lzo_one_match(s, ip, out, decl, t, copy_match)
        if ip is None: return bytes(out), len(s)
    return _lzo_loop(s, ip, out, decl, copy_match)

def _lzo_one_match(s, ip, out, decl, t, copy_match):
    """回 (ip or None=end, state literals)."""
    if t >= 64:
        ln = (t >> 5) + 1
        dist = 1 + ((t >> 2) & 7) + (s[ip] << 3); ip += 1
        copy_match(dist, ln)
        return ip, t & 3
    if t >= 32:
        ln = t & 31
        if ln == 0:
            while s[ip] == 0:
                ln += 255; ip += 1
            ln += 31 + s[ip]; ip += 1
        w = s[ip] | (s[ip + 1] << 8); ip += 2
        dist = 1 + (w >> 2)
        copy_match(dist, ln + 2)
        return ip, w & 3
    if t >= 16:
        ln = t & 7
        dist_hi = (t & 8) << 11
        if ln == 0:
            while s[ip] == 0:
                ln += 255; ip += 1
            ln += 7 + s[ip]; ip += 1
        w = s[ip] | (s[ip + 1] << 8); ip += 2
        dist = dist_hi + (w >> 2)
        if dist == 0:
            return None, 0  # end marker
        copy_match(dist, ln + 2)
        return ip, w & 3
    raise ValueError('not match')

# 手工向量: literal run "ABCD" (首 byte 17+4=21) + end marker 17,0,0
try:
    o, c = lzo1x(bytes([21]) + b'ABCD' + bytes([17, 0, 0]), 4)
    print('D lzo1x selftest', o, c)
except Exception as e:
    print('D lzo1x selftest FAIL', e)
for idx in (2, 3):
    s, decl = streams[idx]; exact = 0; notes = []
    for off in range(17):
        try:
            out, cons = lzo1x(s[off:], decl)
            notes.append((off, cons, len(out)))
            if verdict(len(out), cons + off, s, decl): exact += 1
        except Exception:
            pass
    print(f"D lzo1x seg{idx} exact={exact} ok_notes={notes[:4]}")

def copy(out, dist, ln, decl):
    if dist <= 0 or dist > len(out) or len(out) + ln > decl:
        return False
    start = len(out) - dist
    for i in range(ln):
        out.append(out[start + i])
    return True

# E word-token LZ
for idx in (2, 3):
    s, decl = streams[idx]; exact = 0; combos = 0; best = None
    for endian in ('little', 'big'):
        for flag_bit in (15, 0):
            for lit_bit in (0, 1):
                for off_bits, len_bits in ((11, 4), (12, 3), (10, 5), (13, 2)):
                    for lb in (0, 1, 2, 3):
                        for ob in (0, 1):
                            combos += 1
                            out = bytearray(); i = 0; ok = True
                            while i + 2 <= len(s):
                                w = int.from_bytes(s[i:i+2], endian); i += 2
                                bit = (w >> flag_bit) & 1
                                rest = w & ~(1 << flag_bit)
                                if bit == lit_bit:
                                    out.append(rest & 0xFF)
                                    if len(out) > decl: ok = False; break
                                else:
                                    # rest 高位 offset, 低位 length
                                    ln = (rest & ((1 << len_bits) - 1)) + lb
                                    dist = (rest >> len_bits) + ob
                                    if not copy(out, dist, ln, decl):
                                        ok = False; break
                            if not ok: continue
                            if verdict(len(out), i, s, decl): exact += 1
                            if i >= len(s) - 16:
                                err = abs(len(out) - decl)
                                if best is None or err < best[0]:
                                    best = (err, len(out))
    print(f"E wordtoken seg{idx} combos={combos} exact={exact} best_full={best}")

# F LZ78
for idx in (2, 3):
    s, decl = streams[idx]; exact = 0; combos = 0
    for endian in ('little', 'big'):
        for base in (0, 1):
            for order in ('ic', 'ci'):
                combos += 1
                entries = [b'']; out = bytearray(); i = 0; ok = True
                while i + 3 <= len(s):
                    if order == 'ic':
                        n = int.from_bytes(s[i:i+2], endian); ch = s[i+2]
                    else:
                        ch = s[i]; n = int.from_bytes(s[i+1:i+3], endian)
                    i += 3
                    n -= base
                    if n < 0 or n >= len(entries): ok = False; break
                    ent = entries[n] + bytes([ch])
                    entries.append(ent); out += ent
                    if len(out) > decl: ok = False; break
                if ok and verdict(len(out), i, s, decl): exact += 1
    print(f"F lz78 seg{idx} combos={combos} exact={exact}")

# G BPE: 表頭 256 對 (left,right) 或 count+對; stream byte 遞迴展開
for idx in (2, 3):
    s, decl = streams[idx]; exact = 0; combos = 0
    for hdr_form in range(3):
        combos += 1
        try:
            if hdr_form == 0:
                left, right = s[:256], s[256:512]; body = s[512:]
                table = list(zip(left, right))
            elif hdr_form == 1:
                table = [(s[2*i], s[2*i+1]) for i in range(256)]
                body = s[512:]
            else:
                n = s[0]
                table = [(s[1+2*i], s[2+2*i]) for i in range(n)]
                body = s[1+2*n:]
                table += [(i, i) for i in range(n, 256)]
            out = bytearray()
            stack = list(reversed(body))
            steps = 0
            while stack:
                b = stack.pop(); steps += 1
                if steps > decl * 4: raise ValueError('loop')
                a, bb = table[b]
                if a == b and bb == b:
                    out.append(b)
                    if len(out) > decl: raise ValueError('over')
                else:
                    stack.append(bb); stack.append(a)
            if len(out) == decl: exact += 1
        except Exception:
            pass
    print(f"G bpe seg{idx} combos={combos} exact={exact}")

# H 預置字典 flag-byte LZSS (flag 8bit, copy u16le/be off12/len4 變體)
for idx in (2, 3):
    s, decl = streams[idx]; exact = 0; combos = 0; best = None
    dicts = {'seg1tail': seg1[-4096:], 'zero': bytes(4096),
              'space': b' ' * 4096}
    for dname, preset in dicts.items():
        for msb in (0, 1):
            for lit_bit in (0, 1):
                for endian in ('little', 'big'):
                    for lb in (0, 2, 3):
                        for ob in (0, 1):
                            combos += 1
                            out = bytearray(preset); base = len(out)
                            i = 0; ok = True
                            while i < len(s):
                                flag = s[i]; i += 1
                                for k in range(8):
                                    if i >= len(s): break
                                    bit = (flag >> (7-k)) & 1 if msb else (flag >> k) & 1
                                    if bit == lit_bit:
                                        out.append(s[i]); i += 1
                                        if len(out) - base > decl: ok = False; break
                                    else:
                                        if i + 2 > len(s): i = len(s); break
                                        w = int.from_bytes(s[i:i+2], endian); i += 2
                                        dist = (w & 0xFFF) + ob
                                        ln = (w >> 12) + lb
                                        if not copy(out, dist, ln, base + decl):
                                            ok = False; break
                                if not ok: break
                            if not ok: continue
                            olen = len(out) - base
                            if verdict(olen, i, s, decl): exact += 1
                            if i >= len(s) - 16:
                                err = abs(olen - decl)
                                if best is None or err < best[0]:
                                    best = (err, olen, dname)
    print(f"H presetdict seg{idx} combos={combos} exact={exact} best_full={best}")

# I deflate + preset dict
for idx in (2, 3):
    s, decl = streams[idx]; exact = 0; notes = []
    for off in range(17):
        for zd in (seg1[-32768:], seg1):
            try:
                d = zlib.decompressobj(-15, zdict=zd)
                out = d.decompress(s[off:], decl + 1)
                if len(out) > 64: notes.append((off, len(out)))
                if len(out) == decl and d.eof: exact += 1
            except Exception:
                pass
    print(f"I deflate+zdict seg{idx} exact={exact} notes={notes[:4]}")
print('done: 維持僅偵測 (若 exact 全 0)')
