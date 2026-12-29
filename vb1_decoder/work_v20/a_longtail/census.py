#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二十輪 A：全 92 支 unknown/family token census。
用法 census.py <decoder_path> <out.json>
樣本/runtime 只靜態分析不執行。"""
import collections, hashlib, importlib.util, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
import collect as C  # plan() / RT

def load(path):
    spec = importlib.util.spec_from_file_location("dec_mod", path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def main():
    dec_path = os.path.abspath(sys.argv[1]); out = sys.argv[2]
    D = load(dec_path)
    toks = {}   # (ver,tok) -> dict
    samples = []
    for name, rel, ver, grp in C.plan():
        if ver == 1:
            continue
        exe = os.path.join(ROOT, rel); rt = os.path.join(ROOT, C.RT[ver])
        r = D.analyze(exe, rt)
        t = r["totals"]
        samples.append(dict(name=name, rel=rel, ver=ver, group=grp,
            statements=t.get("pseudo_statements"), restored=t.get("pseudo_restored"),
            desyncs=t.get("desyncs")))
        for mod in r.get("modules", []):
            for proc in mod.get("procs", []):
                insns = proc.get("instructions") or []
                for i, insn in enumerate(insns):
                    m = insn.get("mnemonic")
                    fam = bool(insn.get("family"))
                    if m and not fam:
                        continue
                    key = (ver, insn["token"])
                    e = toks.setdefault(key, dict(
                        ver=ver, token=f"{insn['token']:04X}",
                        kind="family" if fam else "unknown",
                        family_mnemonic=m, occ=0, samples=collections.Counter(),
                        groups=collections.Counter(), oplens=collections.Counter(),
                        operands=collections.Counter(), prev=collections.Counter(),
                        nxt=collections.Counter(), contexts=[]))
                    e["occ"] += 1
                    e["samples"][name] += 1
                    e["groups"][grp] += 1
                    e["oplens"][str(insn.get("oplen"))] += 1
                    e["operands"][",".join(f"{o:04X}" for o in insn.get("operands") or [])] += 1
                    pm = insns[i-1].get("mnemonic") if i else "<proc>"
                    nm = insns[i+1].get("mnemonic") if i+1 < len(insns) else "<end>"
                    e["prev"][pm or "UNKNOWN"] += 1
                    e["nxt"][nm or "UNKNOWN"] += 1
                    if len(e["contexts"]) < 3:
                        ctx = []
                        for j in range(max(0,i-3), min(len(insns), i+4)):
                            x = insns[j]
                            ctx.append(f"{x['token']:04X}:{x.get('mnemonic') or 'UNKNOWN'}"
                                       f"{x.get('operands') or []}"
                                       + ("*" if j == i else ""))
                        e["contexts"].append(f"{name} {proc.get('name')} :: " + " ".join(ctx))
        print(grp, ver, name, flush=True)
    lst = []
    for e in toks.values():
        e = dict(e)
        for k in ("samples","groups","oplens","operands","prev","nxt"):
            e[k] = dict(e[k].most_common(12))
        lst.append(e)
    lst.sort(key=lambda e: -e["occ"])
    meta = dict(decoder=dec_path,
                sha256=hashlib.sha256(open(dec_path,'rb').read()).hexdigest())
    json.dump(dict(meta=meta, samples=samples, tokens=lst),
              open(out,"w"), ensure_ascii=False, indent=1)
    tot = collections.Counter()
    for e in lst: tot[(e["ver"], e["kind"])] += e["occ"]
    print("distinct", len(lst), dict(tot), "total occ", sum(e["occ"] for e in lst))
    for e in lst[:80]:
        print(e["ver"], e["token"], e["kind"], e["family_mnemonic"], e["occ"],
              list(e["samples"].items())[:4], e["oplens"])
if __name__ == "__main__":
    main()
