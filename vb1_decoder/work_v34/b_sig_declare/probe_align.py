#!/usr/bin/env python3
"""程序↔模板參數 run 順序對齊探針（GT 驗證）。靜態，不執行。
用法 probe_align.py <rel> <ver> <rt>"""
import collections, importlib.util, os, struct, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
spec = importlib.util.spec_from_file_location(
    "dec", os.path.join(ROOT, "vb1_decoder.py"))
DEC = importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
rel, ver, rt = sys.argv[1], int(sys.argv[2]), sys.argv[3]
exe = os.path.join(ROOT, rel)
r = DEC.analyze(exe, os.path.join(ROOT, rt))
ne = DEC.NEFile(open(exe, "rb").read(), os.path.basename(exe))
_f, _p, blob, _s = DEC._vb23_parse_forms(ne, ver)
tpls = DEC._vb28_heap_templates(blob)

def runs_of(img):
    words = [struct.unpack_from("<h", img, i)[0]
             for i in range(0, len(img) - 1, 2)]
    runs = []
    for i, w in enumerate(words):
        if w != 6:
            continue
        seq = [6]; j = i
        while j > 0:
            prev = words[j - 1]
            if prev > seq[0] and prev % 2 == 0 and \
                    prev - seq[0] in (2, 4, 8, 16) and prev <= 400:
                seq.insert(0, prev); j -= 1
            else:
                break
        runs.append(dict(start=j, end=i, seq=seq,
                         nxt=words[i + 1] if i + 1 < len(words) else None))
    return runs

# group procs by w10 preserving module/proc order
groups = collections.OrderedDict()
for mod in r.get("modules", []):
    for pr in mod.get("procs", []):
        words = (pr.get("descriptor") or {}).get("words") or []
        if len(words) <= 10:
            continue
        groups.setdefault(words[10], []).append((mod.get("name"), pr, words))

for key, items in groups.items():
    imgs = tpls.get(key, [])
    if not imgs:
        print(f"w10={key} procs={len(items)} NO TPL"); continue
    runs = runs_of(imgs[0])
    frames = [((w[7] >> 8) * 2) for _m, _p, w in items]
    print(f"w10={key} procs={len(items)} tpllen={len(imgs[0])} "
          f"runs={len(runs)} frames>0={sum(1 for f in frames if f)}")
    # DP alignment: proc i (frame f) -> run j if f==0: skip proc no run;
    # else run seq total: (seq[0]-6)+slot0 == f, slot0 in {2,4,8,16},
    # and internal diffs are slots. Count alignments (cap 2) + one example.
    def match(f, run):
        if not f:
            return False
        slot0 = f - (run["seq"][0] - 6)
        return slot0 in (2, 4, 8, 16)
    n, m = len(items), len(runs)
    # dp[i][j] = ways align procs[i:] with runs[j:] (cap 2)
    from functools import lru_cache
    sys.setrecursionlimit(10000)
    @lru_cache(maxsize=None)
    def dp(i, j):
        if i == n:
            return 1  # leftover runs allowed? count separately
        if frames[i] == 0:
            return dp(i + 1, j)
        total = 0
        for jj in range(j, m):
            if match(frames[i], runs[jj]):
                total += dp(i + 1, jj + 1)
                if total >= 2:
                    return 2
        return total
    ways = dp(0, 0)
    print(f"  alignments(cap2)={ways}")
    # greedy first alignment + GT check
    j = 0; ok = bad = unk = 0; examples = []
    for i, (modname, pr, w) in enumerate(items):
        f = frames[i]
        if not f:
            continue
        found = None
        while j < m:
            if match(f, runs[j]):
                found = runs[j]; j += 1; break
            j += 1
        sg = pr.get("signature") or {}
        if found is None:
            unk += 1; examples.append((pr.get("name"), f, "NORUN",
                                       sg.get("nparam")))
            continue
        nparam_run = len(found["seq"])
        if sg.get("nparam_proven") and sg.get("nparam") is not None:
            if sg["nparam"] == nparam_run:
                ok += 1
            else:
                bad += 1
                examples.append((pr.get("name"), f, found["seq"],
                                 sg.get("nparam"), sg.get("types_proven")))
        else:
            unk += 1
            examples.append((pr.get("name"), f, found["seq"],
                             sg.get("nparam"), "np_unproven"))
    print(f"  greedy GT ok={ok} bad={bad} unk/norun={unk} "
          f"runs_consumed={j}/{m}")
    for e in examples[:15]:
        print("   ", e)
