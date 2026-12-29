# 探針：印出指定樣本 Declare 呼叫點前指令序列（靜態分析，不執行樣本）
import importlib.util, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v22")); sys.path.insert(0, os.path.join(ROOT, "work_v19", "b")); sys.path.insert(0, os.path.join(ROOT, "work_v21"))
from collect147 import plan147
import collect as C

def load(p):
    s = importlib.util.spec_from_file_location("dec", p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

D = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "vb1_decoder.py"))

def sample_data(name):
    for n, rel, ver, grp in plan147():
        if n == name:
            exe = os.path.join(ROOT, rel)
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
            return ver, sd, info, imap, names, dlls
    raise SystemExit(f"sample {name} not found")

def dump(name, target=None, limit=3, ctx=45):
    ver, sd, info, imap, names, dlls = sample_data(name)
    ext = info["ext_records"]; shown = 0
    for d in sd:
        for p in d["procs"]:
            insns = p["insns"]
            for i, ins in enumerate(insns):
                tok = ins["token"]
                if tok in D.VB23_DIRECT_CALL_TOKENS[ver] or tok == D.VB23_INDIRECT_CALL_TOKEN[ver]:
                    ops = ins["operands"]; tgt = ops[1] if len(ops) > 1 else None
                    desc = tgt if tok in D.VB23_DIRECT_CALL_TOKENS[ver] else imap.get((d["seg"]["index"], tgt))
                    if desc not in ext: continue
                    nm = names.get(desc)
                    if target and nm != target: continue
                    calls = D._vb23_declare_track_proc(insns, set(ext), D.VB23_DIRECT_CALL_TOKENS[ver],
                                                       D.VB23_INDIRECT_CALL_TOKEN[ver], imap, d["seg"]["index"])
                    print(f"=== {name} VB{ver} {nm} dll={dlls.get(desc)} seg={d['seg']['index']} insn#{i} ops={ops}")
                    for c in calls:
                        if c["desc"] == desc:
                            print("  tracked:", c, D._vb23_declare_solve_call(c)[0])
                    for j in range(max(0, i - ctx), min(len(insns), i + 3)):
                        x = insns[j]
                        print(f"  {j:4d} tok={x['token']:>6} {x['mnemonic']} {x['operands']}")
                    shown += 1
                    if shown >= limit: return
    print("shown", shown)

if __name__ == "__main__":
    dump(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None,
         int(sys.argv[3]) if len(sys.argv) > 3 else 3)
