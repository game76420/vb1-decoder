#!/usr/bin/env python3
"""Targeted probe: probe_v30.py name1,name2,... 比較 pkg_before/pkg_after。"""
import collections, importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b")); sys.path.insert(0, HERE)
import collect as C
from quant_v30 import plan269
def load(p, n):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
want = set(sys.argv[1].split(","))
plan = [x for x in plan269() if x[0] in want]
print("plan", [(x[0], x[2]) for x in plan])
for label, path in [("before", "pkg_before_decoder.py"), ("after", "pkg_after_decoder.py")]:
    D = load(os.path.join(HERE, path), "dec_" + label)
    for name, rel, ver, grp in plan:
        r = D.analyze(os.path.join(ROOT, rel), os.path.join(ROOT, C.RT[ver]))
        t = r["totals"]; reasons = collections.Counter()
        for mod in r.get("modules", []):
            ps = (mod.get("stats") or {}).get("pseudo") or {}
            for k, v in ps.items():
                if k.startswith("reason_"): reasons[k[7:]] += v
        print(label, name, f"{t.get('pseudo_restored')}/{t.get('pseudo_statements')}",
              "desync", t.get("desyncs"), dict(reasons.most_common(8)))
