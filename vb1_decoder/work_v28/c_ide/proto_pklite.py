#!/usr/bin/env python3
"""PKLite NE 解壓原型（靜態，依 seg1 loader 反組譯 0x591 轉寫）。"""
import struct, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vb1_decoder as dec

class PkBits:
    def __init__(self, data, pos):
        self.d = data; self.pos = pos
        self.word = struct.unpack_from("<H", data, pos)[0]; self.pos += 2
        self.left = 16
    def bit(self):
        b = (self.word >> 15) & 1
        self.word = (self.word << 1) & 0xFFFF
        self.left -= 1
        if self.left == 0:
            self.word = struct.unpack_from("<H", self.d, self.pos)[0]
            self.pos += 2; self.left = 16
        return b
    def byte(self):
        b = self.d[self.pos]; self.pos += 1; return b

def pklite_decompress(data, pos, out, out_off=0):
    """回 (end_pos, out_len)。out 為 bytearray，寫入 out[out_off:]。"""
    r = PkBits(data, pos)
    oi = out_off
    while True:
        if r.bit() == 1:  # literal，取反
            out[oi] = r.byte() ^ 0xFF; oi += 1; continue
        cl = 0; dh = 0
        cl = (cl << 1) | r.bit()
        cl = (cl << 1) | r.bit()
        if cl == 2:
            length = 2
        elif cl == 3:
            length = 3
        else:
            cl = (cl << 1) | r.bit()
            if cl == 0:
                length = 4
            else:
                cl = (cl << 1) | r.bit()
                if cl >= 5:
                    length = cl
                else:
                    cl = (cl << 1) | r.bit()
                    if cl <= 6:
                        length = cl + 4
                    else:
                        cl = (cl << 1) | r.bit()
                        if cl > 16:
                            # 6d2: xchg dh,cl; 3 bits rcl dh; xchg; cl-=0x7b
                            v = cl
                            for _ in range(3):
                                v = ((v << 1) | r.bit()) & 0xFF
                            length = v - 0x7B
                        elif cl == 16:
                            b = r.byte()
                            if b == 0:
                                return r.pos, oi - out_off
                            length = b + 0x24
                        else:
                            length = cl - 3
        # 距離高位 dh（676）
        if length != 2:  # cl==2 直接 661，dh=0
            if r.bit() == 1:
                for _ in range(3):
                    dh = ((dh << 1) | r.bit()) & 0xFF
                if dh <= 1:
                    dh += 1
                else:
                    dh = ((dh << 1) | r.bit()) & 0xFF
                    if dh <= 7:
                        dh -= 1  # sub2, inc
                    else:
                        dh = ((dh << 1) | r.bit()) & 0xFF
                        if dh > 0x19:
                            dh -= 0x13
                        else:
                            dh = ((dh << 1) | r.bit()) & 0xFF
                            if dh <= 0x28:
                                dh -= 0x13
                            else:
                                dh = ((dh << 1) | r.bit()) & 0xFF
                                dh -= 0x3C
                                if dh > 0x20:
                                    dh = ((dh << 1) | r.bit()) & 0xFF
                                    if dh <= 0x4E:
                                        dh -= 0x21
                                    else:
                                        dh = ((dh << 1) | r.bit()) & 0xFF
                                        dh -= 0x70
        dl = r.byte()
        dist = ((dh << 8) | dl) + 1
        src = oi - dist
        if src < out_off and src < 0:
            raise ValueError(f"dist {dist} oi {oi}")
        for i in range(length):
            out[oi + i] = out[src + i]
        oi += length

for name in ["PKUNINST.EXE", "PKZIPW.EXE", "pk250w16.exe"]:
    data = open(os.path.join("samples", name), "rb").read()
    ne = dec._ne_parse(data)
    print(name, len(data), "align", ne["align"], "flags", hex(ne["flags"]),
          "nseg", ne["nseg"], "det", dec.detect_ne_packer(data)["name"])
    for seg in ne["segments"]:
        print(" seg", seg)
        if seg["index"] == 1 or not seg["offset"] or not seg["length"]:
            continue
        sd = data[seg["offset"]:seg["offset"] + seg["length"]]
        alloc = seg["minalloc"] or 0x10000
        print("   first16", sd[:16].hex(), "last8", sd[-8:].hex(), "alloc", alloc)
        # loader: 首 byte 0x80|n, n bytes 暫存後 append
        b0 = sd[0]
        print("   b0", hex(b0))
        if b0 & 0x80:
            n = b0 & 0x7F
            saved = sd[1:1 + n]
            buf = bytearray(alloc + 0x10000)
            try:
                end, dlen = pklite_decompress(sd, 1 + n, buf, 0)
                print(f"   decomp dlen={dlen} end={end}/{len(sd)} saved={n} "
                      f"total={dlen+n} alloc={alloc}")
                buf[dlen:dlen + n] = saved
                print("   head", bytes(buf[:32]).hex())
                print("   tail", bytes(buf[dlen + n - 16:dlen + n]).hex())
                # reloc count 候選: sd 最後 u16 / sd 後 u16
                print("   sd last u16", struct.unpack_from("<H", sd, len(sd) - 2)[0],
                      "after sd u16",
                      struct.unpack_from("<H", data, seg["offset"] + seg["length"])[0]
                      if seg["offset"] + seg["length"] + 2 <= len(data) else None)
            except Exception as e:
                print("   FAIL", e)
