#!/usr/bin/env python3
"""v31A 普查:VB1 pseudo stats/降級行聚類 + VB23 indirect 未解槽。
用法 harvest_v31.py <decoder> <out.json>。只靜態分析。"""
import collections, importlib.util, json, os, re, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v30"))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v24"))
import collect as C
from quant_v30 import plan311
DEC = None

def load(p):
    s = importlib.util.spec_from_file_location("dec_mod", p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

def norm(text):
    t = re.sub(r"\s+' @[0-9a-fA-F]+$", "", text.strip())
    t = re.sub(r'"[^"]*"', '"S"', t)
    t = re.sub(r"\b[A-Za-z_][\w$]*", lambda m: m.group(0)
               if m.group(0) in KEYWORDS else "ID", t)
    t = re.sub(r"\b\d+(\.\d+)?#?\b", "N", t)
    t = re.sub(r"@[0-9a-fA-F]+", "@H", t)
    t = re.sub(r"\s+", " ", t)
    return t[:160]

KEYWORDS = set("""If Then Else ElseIf End For To Step Next While Wend Do Loop
Select Case Dim As Const Set Let Call Exit Sub Function GoTo On Error Resume
Return Print Open Close Input Output Append Random Binary Access Read Write
Lock Unlock Seek Get Put Line Circle PSet Point Scale Width Height Caption
Text Value Index ListCount ListIndex Enabled Visible True False Not And Or
Xor Mod Is Like New ReDim Preserve Erase Static Public Private Declare Lib
Alias ByVal ByRef Optional ParamArray With Type Property Get Let Set
Me Form Screen Printer App Clipboard Debug Err Resume Next""".split())

def init(dec):
    global DEC; DEC = load(dec)

def one(item):
    name, rel, ver, grp = item
    exe = os.path.join(ROOT, rel); rt = os.path.join(ROOT, C.RT[ver])
    try:
        r = DEC.analyze(exe, rt)
    except Exception as e:
        return dict(name=name, ver=ver, error=repr(e))
    out = dict(name=name, rel=rel, ver=ver, group=grp,
               totals={k: v for k, v in (r.get("totals") or {}).items()
                       if isinstance(v, (int, float))})
    if ver == 1:
        stats = collections.Counter()
        clusters = collections.Counter(); examples = {}
        flag_clusters = collections.Counter()
        for mod in r.get("modules", []):
            ps = (mod.get("stats") or {}).get("pseudo") or {}
            stats.update(ps)
            for proc, lines in (mod.get("pseudo_basic") or {}).items():
                for ln in lines:
                    text = ln.strip()
                    if not text or text.startswith(("Sub ", "Function ",
                                                   "End Sub", "End Function")):
                        continue
                    flags = DEC.classify_vb1_strict(
                        re.sub(r"\s+' @[0-9a-fA-F]+$", "", text))
                    bad = flags & set(DEC.VB1_STRICT_FLAGS)
                    if bad or "未還原" in text:
                        key = norm(text)
                        clusters[key] += 1
                        examples.setdefault(key, (name, proc, text[:220]))
                        for f in bad:
                            flag_clusters[f] += 1
        out["vb1_stats"] = dict(stats)
        out["clusters"] = clusters.most_common(400)
        out["examples"] = {k: examples[k] for k, _ in clusters.most_common(400)}
        out["flag_clusters"] = dict(flag_clusters)
    else:
        slots = collections.Counter(); ex = {}
        for mod in r.get("modules", []):
            for proc, lines in (mod.get("pseudo_basic") or {}).items() \
                    if isinstance(mod.get("pseudo_basic"), dict) else []:
                for ln in lines:
                    for m in re.finditer(r"indirect_(\d+)_(\d+)\(([^)]*)\)", ln):
                        key = f"seg{m.group(1)}_slot{m.group(2)}_nargs{0 if not m.group(3).strip() else m.group(3).count(',')+1}"
                        slots[key] += 1
                        ex.setdefault(key, (proc, ln.strip()[:220]))
        out["indirect_slots"] = slots.most_common(200)
        out["indirect_examples"] = {k: ex[k] for k, _ in slots.most_common(200)}
    return out

def main():
    dec = os.path.abspath(sys.argv[1]); outp = sys.argv[2]
    with Pool(4, initializer=init, initargs=(dec,)) as pool:
        samples = pool.map(one, plan311())
    vb1 = [s for s in samples if s.get("ver") == 1 and "error" not in s]
    agg_stats = collections.Counter()
    clusters = collections.Counter(); examples = {}
    for s in vb1:
        agg_stats.update(s["vb1_stats"])
        for k, v in s["clusters"]:
            clusters[k] += v
            examples.setdefault(k, s["examples"][k])
    vb23 = [s for s in samples if s.get("ver") in (2, 3) and "error" not in s]
    ind = sorted(((s["name"], s["ver"], s["totals"].get("calls_indirect"),
                   s["totals"].get("calls_indirect_resolved"),
                   s["totals"].get("pseudo_restored"),
                   s["totals"].get("pseudo_statements")) for s in vb23),
                 key=lambda x: -((x[2] or 0) - (x[3] or 0)))
    res = dict(samples=samples, vb1_agg_stats=dict(agg_stats.most_common()),
               vb1_clusters=clusters.most_common(300),
               vb1_examples={k: examples[k] for k, _ in clusters.most_common(300)},
               indirect_by_sample=ind[:60],
               errors=[s["name"] for s in samples if "error" in s])
    json.dump(res, open(outp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("vb1 stats", dict(agg_stats.most_common(40)))
    print("top clusters")
    for k, v in clusters.most_common(50):
        print(v, k, "|", examples[k])
    print("indirect top", ind[:30])
    print("errors", res["errors"])

if __name__ == "__main__":
    main()
