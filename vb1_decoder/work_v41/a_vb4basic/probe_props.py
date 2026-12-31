#!/usr/bin/env python3
import collections, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vb1_decoder as D
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RT = os.path.join(ROOT, "work_v38/personal_src/runtime/VB40016.DLL")
from quantify import SAMPLES as OLD11
src = json.load(open(os.path.join(ROOT, "work_v40/f_blind/sources.json")))
BLIND6 = [(s["name"], s["exe_path"]) for s in src["selected"] if s["vb_version"] == 4]
vals = collections.defaultdict(collections.Counter)
named = collections.defaultdict(dict)
for name, rel in OLD11 + BLIND6:
    p = rel if os.path.isabs(rel) else os.path.join(ROOT, rel)
    rep = D.analyze(p, RT)
    for form in rep.get("forms", []):
        streams = [(form.get("appearance") or {}, "Form")] + [
            (c.get("appearance") or {}, c["class_guess"]) for c in form["control_records"]]
        for app, cls in streams:
            for pid, val in (app.get("props") or {}).items():
                pid = int(pid)
                nm = D._vb4_prop_name(cls, pid)
                if nm: named[cls][pid] = nm
                else: vals[(cls, pid)][repr(val)[:40]] += 1
for cls in sorted(named):
    print(cls, sorted(named[cls].items()))
print()
for (cls, pid), c in sorted(vals.items(), key=lambda kv: -sum(kv[1].values())):
    typ = D._VB4_PROP_OVERRIDES.get((cls, pid)) or D._FP_PROP_TYPES.get((cls, pid))
    print(f"{cls} pid={pid} type={typ} n={sum(c.values())} vals={c.most_common(8)}")
# VB3 propmap names for these pids in other classes / VB2?
print("\nexp_prop_name check:")
for cls, pid in sorted(vals):
    print(cls, pid, [D._exp_prop_name(v, cls, pid) for v in (1, 2, 3)])
