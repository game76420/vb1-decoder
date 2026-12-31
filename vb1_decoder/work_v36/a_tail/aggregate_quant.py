#!/usr/bin/env python3
"""彙總 quant_chunks -> quant_v36a.json，逐支對照 v35 quant。"""
import collections, hashlib, json, glob, os
samples = []
for f in sorted(glob.glob("quant_chunks/chunk_*.json")):
    samples += json.load(open(f))
agg = {}
def add(key, ss):
    a = dict(samples=len(ss), statements=sum(s["statements"] or 0 for s in ss),
             restored=sum(s["restored"] or 0 for s in ss),
             desyncs=sum(s["desyncs"] or 0 for s in ss),
             procs=sum(s["procs"] or 0 for s in ss),
             forms=sum(s.get("forms") or 0 for s in ss),
             controls=sum(s.get("controls") or 0 for s in ss),
             parse_error=sum(s.get("parse_error") or 0 for s in ss))
    a["pct"] = round(100*a["restored"]/a["statements"], 2) if a["statements"] else None
    rc = collections.Counter()
    for s in ss: rc.update(s.get("reasons") or {})
    a["reasons"] = dict(rc.most_common()); agg[key] = a
ok = [s for s in samples if "error" not in s]
for grp in sorted(set(s["group"] for s in ok)):
    add(grp, [s for s in ok if s["group"] == grp])
add("all416", ok)
add("all395", [s for s in ok if s["group"] != "v35blind21"])
add("all374", [s for s in ok if s["group"] not in ("v34blind21", "v35blind21")])
add("blind35", [s for s in ok if s["group"] == "v35blind21"])
add("main31", [s for s in ok if s["group"] == "main31"])
for ver in (1, 2, 3):
    add(f"all416_VB{ver}", [s for s in ok if s["ver"] == ver])
    add(f"all395_VB{ver}", [s for s in ok if s["ver"] == ver and s["group"] != "v35blind21"])
    add(f"blind35_VB{ver}", [s for s in ok if s["group"] == "v35blind21" and s["ver"] == ver])
    add(f"main31_VB{ver}", [s for s in ok if s["group"] == "main31" and s["ver"] == ver])
dec = os.path.abspath("vb1_decoder.py")
meta = dict(decoder=dec, sha256=hashlib.sha256(open(dec, 'rb').read()).hexdigest(),
            n=len(samples), errors=[s["name"] for s in samples if "error" in s],
            method="chunked Pool4 8x52, same plan/one() as quant_v35")
json.dump(dict(meta=meta, agg=agg, samples=samples),
          open("quant_v36a.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k in ("all416", "all395", "all374", "blind35", "main31",
          "all416_VB1", "all416_VB2", "all416_VB3"):
    a = agg[k]
    print(k, a["samples"], a["restored"], "/", a["statements"], a["pct"],
          "desync", a["desyncs"], list(a["reasons"].items())[:8])
base_list = json.load(open("../../work_v35/quant_v35.json"))["samples"]
base = {(s["name"], s["rel"]): s for s in base_list}
imp, reg, same, denom = [], [], 0, []
for s in ok:
    b = base[(s["name"], s["rel"])]
    d = s["restored"] - b["restored"]; ds = s["statements"] - b["statements"]
    dd = s["desyncs"] - b["desyncs"]
    if ds: denom.append((s["name"], ds))
    if d > 0: imp.append((s["name"], d, ds, dd))
    elif d < 0 or dd > 0: reg.append((s["name"], d, ds, dd))
    else: same += 1
print("improved", len(imp), imp)
print("regressions", len(reg), reg)
print("same restored", same, "denominator changes", denom)
br, nr = collections.Counter(), collections.Counter()
for s in base_list: br.update(s.get("reasons") or {})
for s in ok: nr.update(s.get("reasons") or {})
print("reason diffs", {k: nr.get(k, 0)-br.get(k, 0)
      for k in sorted(set(br) | set(nr)) if nr.get(k, 0) != br.get(k, 0)})
