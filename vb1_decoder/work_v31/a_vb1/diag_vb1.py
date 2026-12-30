#!/usr/bin/env python3
"""VB1 單樣本降級聚類:diag_vb1.py <decoder> <name-substr>"""
import collections, importlib.util, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v30"))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v24"))
import collect as C
from quant_v30 import plan311
from harvest_v31 import norm
s = importlib.util.spec_from_file_location("dec", os.path.abspath(sys.argv[1]))
D = importlib.util.module_from_spec(s); s.loader.exec_module(D)
pat = sys.argv[2].lower()
for name, rel, ver, grp in plan311():
    if pat not in name.lower() or ver != 1:
        continue
    r = D.analyze(os.path.join(ROOT, rel), os.path.join(ROOT, C.RT[ver]))
    print(name, r["totals"].get("pseudo_restored"), "/",
          r["totals"].get("pseudo_statements"),
          "strict", r["totals"].get("pseudo_restored_strict"),
          "exec", r["totals"].get("pseudo_restored_strict_exec"), "/",
          r["totals"].get("pseudo_statements_exec"),
          "comment", r["totals"].get("pseudo_comment_only"))
    stats = collections.Counter()
    clusters = collections.Counter(); ex = {}
    for mod in r.get("modules", []):
        stats.update((mod.get("stats") or {}).get("pseudo") or {})
        for proc, lines in (mod.get("pseudo_basic") or {}).items():
            for ln in lines:
                text = ln.strip()
                if not text:
                    continue
                flags = D.classify_vb1_strict(
                    re.sub(r"\s+' @[0-9a-fA-F]+$", "", text))
                if flags & set(D.VB1_STRICT_FLAGS) or "未還原" in text:
                    k = norm(text); clusters[k] += 1
                    ex.setdefault(k, (proc, text[:200]))
    print(" stats", dict(stats.most_common(30)))
    for k, v in clusters.most_common(40):
        print(v, k, "|", ex[k])
