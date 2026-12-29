# v26 B 路 census：99 支 VB2/VB3 Declare 呼叫點分類 + 未解窗口指令頻率
# 樣本/runtime 只靜態分析不執行。用法: python3 census_v26.py <decoder.py> <out.json>
import collections, importlib.util, json, os, sys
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
        imap = D._vb23_id2_indirect_map(ne, info, sd, D.VB23_INDIRECT_CALL_TOKEN[ver])
        forms, proj, blob, skip = D._vb23_parse_forms(ne, ver)
        pool = D._vb23_parse_declare_pool(blob)
        sym = {}; dllsym = {}
        if pool:
            for r in pool["records"]:
                s = 90 + r["off"] - pool["pool_start"]; sym[s] = r["name"]
                if r["is_dll"]: dllsym[s] = r["name"]
        ext = info["ext_records"]
        names = {o: sym.get(w[23]) for o, w in ext.items()}
        dlls = {o: dllsym.get(w[20]) for o, w in ext.items()}
        calls = []
        for d in sd:
            for p in d["procs"]:
                insns = p["insns"]
                tracked = D._vb23_declare_track_proc(insns, set(ext), D.VB23_DIRECT_CALL_TOKENS[ver],
                                                     D.VB23_INDIRECT_CALL_TOKEN[ver], imap, d["seg"]["index"])
                # 窗口指令：每個 declare CALL 前最近 BOS 起
                windows = []
                for i, ins in enumerate(insns):
                    tok = ins["token"]
                    if tok in D.VB23_DIRECT_CALL_TOKENS[ver] or tok == D.VB23_INDIRECT_CALL_TOKEN[ver]:
                        ops = ins["operands"]; tgt = ops[1] if len(ops) > 1 else None
                        desc = tgt if tok in D.VB23_DIRECT_CALL_TOKENS[ver] else imap.get((d["seg"]["index"], tgt))
                        if desc in ext:
                            j = i
                            while j > 0 and not (insns[j]["mnemonic"] or "").startswith("BOS"):
                                j -= 1
                            windows.append([x["mnemonic"] for x in insns[j:i]])
                for c, win in zip(tracked, windows):
                    st, solved = D._vb23_declare_solve_call(c)
                    calls.append(dict(sample=name, ver=ver, name=names.get(c["desc"]), dll=dlls.get(c["desc"]),
                                      desc=c["desc"], nargs=c["nargs"], frame=c["frame"], fixups=c["fixups"],
                                      popped=c["popped"], status=st,
                                      widths=solved["widths"] if solved else None,
                                      kinds=solved["kinds"] if solved else None,
                                      strpos=solved["strpos"] if solved else None,
                                      window=win if st != "unique" else None))
        return dict(name=name, ver=ver, calls=calls, error=None)
    except Exception as e:
        import traceback
        return dict(name=name, ver=ver, calls=[], error=repr(e), tb=traceback.format_exc()[-400:])

if __name__ == "__main__":
    dec = os.path.abspath(sys.argv[1]); out = sys.argv[2]
    items = [x for x in plan147() if x[2] in (2, 3)]
    print("items", len(items), flush=True)
    with Pool(4, initializer=init, initargs=(dec,)) as p:
        rows = [r for r in p.imap_unordered(one, items) if r]
    json.dump(rows, open(out, "w", encoding="utf-8"), ensure_ascii=False)
    calls = [c for r in rows for c in r["calls"]]
    print("rows", len(rows), "errors", [r["name"] for r in rows if r["error"]])
    print("calls", len(calls), collections.Counter(c["status"] for c in calls))
    print("by ver", {v: collections.Counter(c["status"] for c in calls if c["ver"] == v) for v in (2, 3)})
