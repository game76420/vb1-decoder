#!/usr/bin/env python3
"""WinLite escape 最佳候選洗牌基線：同直方圖隨機重排 seg2，
同參數 (esc=231, form2, bias0) 與 form2 全 esc/bias 最佳誤差分布。
靜態分析，不執行/模擬 loader。"""
import random, sys
sys.path.insert(0, '../..')
import vb1_decoder as D
data = open('../../work_v31/c_ide_ne/samples/WINLITE.EXE','rb').read()
ne = D._ne_parse(data); lay = D.winlite_layout(data)
seg = ne['segments'][1]; info = lay['segments'][1]
s = data[seg['offset']:seg['offset']+info['stream_end_inferred']]
decl = seg['length']

def escape2(s, esc, bias):
    out = bytearray(); i = 0
    while i < len(s):
        b = s[i]; i += 1
        if b != esc:
            out.append(b)
            if len(out) > decl: return None, i
            continue
        if i + 2 > len(s): break
        off = s[i] + 1; ln = s[i+1] + bias; i += 2
        if off <= 0 or off > len(out) or len(out) + ln > decl:
            return None, i
        if ln <= off:
            st = len(out) - off; out += out[st:st+ln]
        else:
            pat = bytes(out[-off:]); out += (pat * (ln//off + 1))[:ln]
    return bytes(out), i

out, cons = escape2(s, 231, 0)
print('real err', abs(len(out)-decl), 'out', len(out), 'cons', cons, '/', len(s))
rng = random.Random(35)
full = 0; errs = []
for t in range(200):
    b = bytearray(s); rng.shuffle(b)
    o, c = escape2(bytes(b), 231, 0)
    if o is not None and c >= len(s) - 16:
        full += 1; errs.append(abs(len(o)-decl))
print('same-param shuffled full-consume', full, '/200',
      'err min/med', (min(errs), sorted(errs)[len(errs)//2]) if errs else None)
best = []
for t in range(20):
    b = bytearray(s); rng.shuffle(b); b = bytes(b); bb = None
    for esc in range(256):
        for bias in (0,1,2,3):
            o, c = escape2(b, esc, bias)
            if o is not None and c >= len(s) - 16:
                e = abs(len(o)-decl)
                if bb is None or e < bb: bb = e
    best.append(bb)
print('form2 all-esc shuffled best errs (20 trials)', best)
