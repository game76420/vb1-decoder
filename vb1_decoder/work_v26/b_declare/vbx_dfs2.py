# VBX 未解串流 DFS 型別搜尋（僅 73 條未解，整鏈走完+值域合理）
import importlib.util, os, json, collections, re, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("dec", os.path.join(HERE, "vb1_decoder.py"))
D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
streams = json.load(open(os.path.join(HERE, "vbx_streams.json")))
CANDS = ["u8", "bool", "u16", "i16", "i32", "color", "str", "font", "pic", "geom8"]

def plausible(typ, val):
    if typ == "bool":
        return val in (0, 1, 255)
    if typ == "str":
        return isinstance(val, str) and all(32 <= ord(c) < 127 or c in "\t\r\n" for c in val)
    if typ == "font":
        return isinstance(val, tuple) and val[0] and all(32 <= ord(c) < 127 for c in val[0]) and 1 <= val[1] <= 72
    if typ == "pic":
        return isinstance(val, tuple) and (val[1] in (-1, 0) or 0 < val[1] <= 200000)
    if typ == "geom8":
        return isinstance(val, list) and all(-3000 <= x <= 40000 for x in val) and val[2] >= 0 and val[3] >= 0
    return True

def search(stream, cls, override, deadline, depth=0):
    if time.time() > deadline:
        return [], True
    props, ok, err = D._fp_parse_props_once(stream, cls, False, override)
    if ok:
        for pid, typ in override.items():
            if pid in props and not plausible(typ, props[pid]):
                return [], False
        return [dict(override)], False
    if depth >= 5:
        return [], False
    m = re.match(r"unknown .* prop (\d+) @", err or "")
    if not m:
        return [], False
    pid = int(m.group(1))
    if pid in override:
        return [], False
    out, timed = [], False
    for typ in CANDS:
        ov = dict(override); ov[pid] = typ
        sols, t = search(stream, cls, ov, deadline, depth + 1)
        out += sols; timed = timed or t
        if len(out) > 12:
            break
    return out, timed

results = []
for s in streams:
    if s["parse_ok"]:
        continue
    stream = bytes.fromhex(s["stream"])
    sols, timed = search(stream, s["cls"], {}, time.time() + 20)
    results.append(dict(sample=s["sample"], cls=s["cls"], err=s["err"],
                        nsol=len(sols), timed_out=timed,
                        sols=[{str(k): v for k, v in sol.items()} for sol in sols[:12]]))
    print(s["sample"], s["cls"], s["err"], "nsol", len(sols), "timeout" if timed else "", sols[:3], flush=True)
json.dump(results, open(os.path.join(HERE, "vbx_search2.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("unresolved", len(results), "with sol", sum(1 for r in results if r["nsol"]),
      "unique sol", sum(1 for r in results if r["nsol"] == 1))
votes = collections.defaultdict(collections.Counter)
for r in results:
    if r["nsol"] == 1:
        for pid, typ in r["sols"][0].items():
            votes[(r["cls"], int(pid))][typ] += 1
for k in sorted(votes):
    print(k, dict(votes[k]))
