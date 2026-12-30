#!/usr/bin/env python3
"""模板 word 序列中參數 run（正偶數遞減至 6）探針。靜態，不執行。"""
import importlib.util, os, struct, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
spec = importlib.util.spec_from_file_location(
    "dec", os.path.join(ROOT, "vb1_decoder.py"))
DEC = importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
rel, ver = sys.argv[1], int(sys.argv[2])
exe = os.path.join(ROOT, rel)
ne = DEC.NEFile(open(exe, "rb").read(), os.path.basename(exe))
_f, _p, blob, _s = DEC._vb23_parse_forms(ne, ver)
tpls = DEC._vb28_heap_templates(blob)
for key in sorted(tpls):
    for img in tpls[key]:
        words = [struct.unpack_from("<h", img, i)[0]
                  for i in range(0, len(img) - 1, 2)]
        runs = []
        for i, w in enumerate(words):
            if w != 6:
                continue
            # extend backwards: strictly increasing going back, diffs in set
            seq = [6]
            j = i
            while j > 0:
                prev = words[j - 1]
                if prev > seq[0] and prev % 2 == 0 and \
                        prev - seq[0] in (2, 4, 8, 16) and prev <= 400:
                    seq.insert(0, prev); j -= 1
                else:
                    break
            # slot of first = ? total frame unknown; record seq + next word
            runs.append((j, seq, words[i + 1] if i + 1 < len(words) else None))
        print(f"tpl key={key} len={len(img)} words={len(words)} "
              f"runs_end6={len(runs)}")
        for j, seq, nxt in runs[:40]:
            print(f"  wordidx={j} byteoff={j*2} seq={seq} next={nxt}")
