#!/usr/bin/env python3
"""WinLite 串流統計校正 v34-C：in-sample order-1 條件熵有
嚴重估計偏差（256x256 聯合分布、樣本 6-15k），v33 以
5.65/4.05 bit/B 推「非加密」未扣偏差。本腳本以同 byte
直方圖洗牌基線對照：seg2 與洗牌無異（無 byte 對序列結構
證據）、seg3 顯著低於洗牌（真序列結構）。靜態、絕不執行。"""
import collections, math, random, sys
sys.path.insert(0, '.')
import vb1_decoder as D

data = open('../../work_v31/c_ide_ne/samples/WINLITE.EXE', 'rb').read()
ne = D._ne_parse(data)
lay = D.winlite_layout(data)
streams = {}
for seg, info in zip(ne['segments'], lay['segments']):
    streams[seg['index']] = (
        data[seg['offset']:seg['offset'] + info['stream_end_inferred']],
        seg['length'])


def cond(s):
    pair = collections.Counter(zip(s, s[1:]))
    single = collections.Counter(s)
    return -sum(c / (len(s) - 1) * math.log2(c / single[a])
                for (a, b), c in pair.items())


def mi(s, lag):
    base = collections.Counter(s)
    pair = collections.Counter(zip(s, s[lag:]))
    n = len(s) - lag
    return sum(v / n * math.log2(v * len(s) / (base[a] * base[b]))
               for (a, b), v in pair.items())


for idx in (1, 2, 3):
    s, decl = streams[idx]
    rng = random.Random(1)
    sh_cond = []
    sh_mi = {lag: [] for lag in (1, 2, 26)}
    for _ in range(5):
        sh = bytearray(s)
        rng.shuffle(sh)
        sh = bytes(sh)
        sh_cond.append(cond(sh))
        for lag in sh_mi:
            sh_mi[lag].append(mi(sh, lag))
    print(f"seg{idx} order1-cond in-sample={cond(s):.3f} "
          f"shuffled-baseline={sum(sh_cond)/len(sh_cond):.3f} "
          f"delta={sum(sh_cond)/len(sh_cond)-cond(s):+.3f} bit/B")
    for lag in (1, 2, 26):
        print(f"seg{idx} lag{lag} MI={mi(s, lag):.4f} "
              f"shuffled={sum(sh_mi[lag])/len(sh_mi[lag]):.4f}")
