# v27 B 路 Alias 證據探針：VB2/VB3 Declare 池/ext 是否存 Alias VB 端名
# 靜態分析不執行。用法: python3 alias_probe.py <decoder.py> <out.json>
import collections, importlib.util, json, os, re, struct, sys
from multiprocessing import Pool
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v22")); sys.path.insert(0, os.path.join(ROOT, "work_v19", "b")); sys.path.insert(0, os.path.join(ROOT, "work_v21"))
from collect147 import plan147
import collect as C
DEC = None
def load(p):
    s = importlib.util.spec_from_file_location("dec", p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def init(p):
    global DEC; DEC = load(p)
def one(item):
    name, rel, ver, grp = item
    if ver not in (2, 3): return None
    exe = os.path.join(ROOT, rel); D = DEC
    try:
        ne = D.NEFile(open(exe, "rb").read())
        handler, _, _ = D._load_runtime(os.path.join(ROOT, C.RT[ver]), ver)
        sd = []
        for seg in ne.segments:
            if seg["index"] < 4 or (seg["flags"] & 0x100): continue
            code = ne.segment_bytes(seg); insns, _ = D._vb23_decode_segment(code, handler, ver)
            sd.append({"seg": seg, "code": code, "insns": insns, "procs": D._vb23_split_procs(insns, len(code))})
        counts = {d["seg"]["index"]: len(d["procs"]) for d in sd}
        info = D._vb23_parse_seg3(ne, ver, counts)
        forms, proj, blob, skip = D._vb23_parse_forms(ne, ver)
        pool = D._vb23_parse_declare_pool(blob)
        out = dict(name=name, ver=ver, blob_len=len(blob) if blob else 0,
                   pool=None, ext_words=[], extra_strings=[])
        if pool and blob:
            recs = pool["records"]
            trail = collections.Counter()
            for r in recs:
                p = r["off"] + 1 + len(r["name"]) + 2
                trail[blob[p] if p < len(blob) else -1] += 1
            start = pool["pool_start"]
            end = recs[-1]["off"] + 1 + len(recs[-1]["name"]) + 3
            out["pool"] = dict(start=start, end=end, records=len(recs),
                               trail_bytes=dict(trail),
                               contiguous=all(b["off"] == a["off"] + 1 + len(a["name"]) + 3
                                              for a, b in zip(recs, recs[1:])),
                               before=blob[max(0, start - 8):start].hex(),
                               after=blob[end:end + 16].hex(),
                               names=[r["name"] for r in recs])
            # blob 內池區外可印字串（長>=3），排除池名本身
            poolnames = {r["name"] for r in recs}
            masked = bytearray(blob)
            for i in range(start, end): masked[i] = 0
            strs = [m.group().decode("latin1") for m in re.finditer(rb"[\x20-\x7e]{3,}", bytes(masked))]
            out["extra_strings"] = [s for s in strs if s not in poolnames][:200]
        out["ext_words"] = [list(w) for w in (info.get("ext_records") or {}).values()]
        return out
    except Exception as e:
        import traceback
        return dict(name=name, ver=ver, error=repr(e), tb=traceback.format_exc()[-300:])
if __name__ == "__main__":
    dec = os.path.abspath(sys.argv[1]); out = sys.argv[2]
    items = [x for x in plan147() if x[2] in (2, 3)]
    with Pool(4, initializer=init, initargs=(dec,)) as p:
        rows = [r for r in p.imap_unordered(one, items) if r]
    json.dump(rows, open(out, "w", encoding="utf-8"), ensure_ascii=False)
    ok = [r for r in rows if r.get("pool")]
    print("samples", len(rows), "with_pool", len(ok), "errors", [r["name"] for r in rows if "error" in r])
    print("records", sum(r["pool"]["records"] for r in ok),
          "contiguous", sum(1 for r in ok if r["pool"]["contiguous"]), "/", len(ok))
    trail = collections.Counter()
    for r in ok:
        for k, v in r["pool"]["trail_bytes"].items(): trail[k] += v
    print("trail_byte_after_link", dict(trail))
    # ext descriptor word variance
    words = [w for r in rows for w in r.get("ext_words") or []]
    print("ext_records", len(words), "word_len", collections.Counter(len(w) for w in words))
    if words:
        for i in range(min(len(w) for w in words)):
            vals = collections.Counter(w[i] for w in words)
            print(f"w{i} distinct={len(vals)} top={vals.most_common(3)}")
