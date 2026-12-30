#!/usr/bin/env python3
"""VB1 103 支普查:census_vb1.py <decoder> <out.json>"""
import collections, importlib.util, json, os, re, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v30"))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v24"))
import collect as C
from quant_v30 import plan311
from harvest_v31 import norm
DEC = None

def init(p):
    global DEC
    s = importlib.util.spec_from_file_location("dec", p)
    DEC = importlib.util.module_from_spec(s); s.loader.exec_module(DEC)

def one(item):
    name, rel, ver, grp = item
    r = DEC.analyze(os.path.join(ROOT, rel), os.path.join(ROOT, C.RT[ver]))
    stats = collections.Counter()
    clusters = collections.Counter(); ex = {}
    method_codes = collections.Counter()
    for mod in r.get("modules", []):
        stats.update((mod.get("stats") or {}).get("pseudo") or {})
        for proc, lines in (mod.get("pseudo_basic") or {}).items():
            for ln in lines:
                text = ln.strip()
                if not text:
                    continue
                for m in re.finditer(r"\.Method_(\d+)\(([^)]*)\)", text):
                    method_codes[(int(m.group(1)),
                                  0 if not m.group(2).strip()
                                  else m.group(2).count(",") + 1)] += 1
                flags = DEC.classify_vb1_strict(
                    re.sub(r"\s+' @[0-9a-fA-F]+$", "", text))
                if flags & set(DEC.VB1_STRICT_FLAGS) or "未還原" in text:
                    k = norm(text); clusters[k] += 1
                    ex.setdefault(k, (name, proc, text[:200]))
    return dict(name=name, stats=dict(stats),
                clusters=clusters.most_common(300),
                examples={k: ex[k] for k, _ in clusters.most_common(300)},
                method_codes={f"{k[0]}/{k[1]}": v
                              for k, v in method_codes.items()})

if __name__ == "__main__":
    plan = [x for x in plan311() if x[2] == 1]
    with Pool(3, initializer=init,
              initargs=(os.path.abspath(sys.argv[1]),)) as pool:
        samples = pool.map(one, plan)
    agg = collections.Counter(); clusters = collections.Counter()
    ex = {}; mc = collections.Counter()
    for s in samples:
        agg.update(s["stats"]); mc.update(s["method_codes"])
        for k, v in s["clusters"]:
            clusters[k] += v; ex.setdefault(k, s["examples"][k])
    json.dump(dict(samples=samples, agg=dict(agg.most_common()),
                   clusters=clusters.most_common(300),
                   examples={k: ex[k] for k, _ in clusters.most_common(300)},
                   method_codes=dict(mc.most_common())),
              open(sys.argv[2], "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("agg", dict(agg.most_common(40)))
    print("method_codes", dict(mc.most_common(40)))
    for k, v in clusters.most_common(60):
        print(v, k, "|", ex[k])
