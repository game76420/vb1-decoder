#!/usr/bin/env python3
"""單支/多支 targeted 量化：probe_v29.py <decoder> <name_substr,...>"""
import collections, importlib.util, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v24"))
sys.path.insert(0, HERE)
import collect as C
from quant_v29 import plan269

def load(p):
    s = importlib.util.spec_from_file_location("dec_probe", p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

if __name__ == "__main__":
    dec = load(os.path.abspath(sys.argv[1]))
    want = sys.argv[2].split(",")
    for name, rel, ver, grp in plan269():
        if not any(w.lower() in name.lower() for w in want):
            continue
        t0 = time.time()
        r = dec.analyze(os.path.join(ROOT, rel), os.path.join(ROOT, C.RT[ver]))
        t = r["totals"]; reasons = collections.Counter()
        for mod in r.get("modules", []):
            ps = (mod.get("stats") or {}).get("pseudo") or {}
            for k, v in ps.items():
                if k.startswith("reason_"):
                    reasons[k[7:]] += v
        print(f"{name} VB{ver} {grp} restored={t.get('pseudo_restored')}/"
              f"{t.get('pseudo_statements')} partial={t.get('pseudo_partial')} "
              f"desync={t.get('desyncs')} exec={t.get('pseudo_statements_exec')} "
              f"comment={t.get('pseudo_comment_only')} {time.time()-t0:.1f}s")
        print("  ", reasons.most_common(14))
