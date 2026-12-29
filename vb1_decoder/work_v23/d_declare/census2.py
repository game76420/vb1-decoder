#!/usr/bin/env python3
"""Declare 普查 v2（平行）：147 支，含 VB23 呼叫點 nargs/frame 與 VB1 raw tail。
用法 census2.py <decoder> <out.json>。樣本只靜態分析。"""
import collections, importlib.util, json, os, sys
from multiprocessing import Pool
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v22"))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v21"))
from collect147 import plan147
import collect as C
DEC = None
def load(p):
    s = importlib.util.spec_from_file_location("dec", p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def init(p):
    global DEC; DEC = load(p)
def one(item):
    name, rel, ver, grp = item
    exe = os.path.join(ROOT, rel); rt = os.path.join(ROOT, C.RT[ver])
    try:
        r = DEC.analyze(exe, rt)
    except Exception as e:
        return dict(name=name, rel=rel, ver=ver, group=grp, error=repr(e))
    row = dict(name=name, rel=rel, ver=ver, group=grp)
    if ver == 1:
        decls = []
        for m in r.get("modules", []):
            decls += m.get("declares") or []
        row["declares"] = decls
        # raw tail: declare_raw in instructions
        tails = []
        for m in r.get("modules", []):
            for p in m.get("procs", []):
                for ins in p.get("instructions", []):
                    if ins.get("token") == 0x3721 and "declare_raw" in ins:
                        tails.append(ins["declare_raw"])
        row["declare_raw"] = tails
    else:
        row["declares"] = r.get("declares") or []
        row["ext_descriptors"] = r.get("ext_descriptors") or []
        row["declare_pool"] = r.get("declare_pool")
        # call sites to ext descriptors + indirect unresolved count
        ext_offs = {e["desc_off"] for e in row["ext_descriptors"]}
        calls = collections.defaultdict(list)
        indirect = []
        direct_tokens = DEC.VB23_DIRECT_CALL_TOKENS[ver]
        for m in r.get("modules", []):
            for p in m.get("procs", []):
                insns = p.get("instructions", [])
                for i, ins in enumerate(insns):
                    ops = ins.get("operands") or []
                    if ins.get("token") in direct_tokens and len(ops) >= 2 \
                            and ops[1] in ext_offs:
                        # preceding CALL_FRAME_PUSH operand (arg bytes)
                        frame = None
                        for j in range(i - 1, max(-1, i - 4), -1):
                            if insns[j].get("mnemonic") == "CALL_FRAME_PUSH" \
                                    and insns[j].get("operands"):
                                frame = insns[j]["operands"][0]; break
                        calls[str(ops[1])].append([ops[0], frame])
                    if ins.get("mnemonic") == "CALL_PROC_C" and len(ops) >= 2:
                        indirect.append(ops)
        row["ext_calls"] = dict(calls)
        row["indirect_calls"] = indirect
        row["totals"] = {k: v for k, v in (r.get("totals") or {}).items()
                         if isinstance(v, (int, float, str))}
    return row
def main():
    dec = os.path.abspath(sys.argv[1]); out = sys.argv[2]
    with Pool(4, initializer=init, initargs=(dec,)) as pool:
        rows = pool.map(one, plan147())
    json.dump(rows, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    for ver in (1, 2, 3):
        ss = [x for x in rows if x["ver"] == ver and "error" not in x]
        print(f"VB{ver}: samples={len(ss)} declares={sum(len(x['declares']) for x in ss)} "
              f"ext={sum(len(x.get('ext_descriptors') or []) for x in ss)} errors={sum(1 for x in rows if x['ver']==ver and 'error' in x)}")
if __name__ == "__main__":
    main()
