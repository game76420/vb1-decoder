#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二十輪任務 C 語意抽查：第十九輪（v19）現版輸出（同 work_v13/audit 方法）。
分層/配額/判準/分類函數與第十三輪抽查完全相同（category23_v11 原樣沿用）。
VB1 仍抽舊母體（含註解層，n=36）以保跨輪可比，另雙軌算新母體
（註解不計 restored，v13 report §7 建議）；見 summarize_v20.py。
seed：主抽查 20270109（新 seed 明標；歷輪語意抽查 seed v9 20261229/
v10 20261230/v11 20261231/v12 20270101/v13 20270102，本輪跳號至
20270109 對應第二十輪、避免與視覺抽查 seed 20270103 混淆）；另同場
加跑配對 seed 20270102（上次語意抽查主 seed 對 v19 母體重抽）敏感度，
一次收集、兩組抽樣，RNG 消耗順序與 audit_v13.py 相同。差異與判讀見 report.md。
產出 manual_samples_v20*.json/.txt、pools_v20*.json、verdicts_template_v20.json、
full_pool_v20.jsonl（守衛模擬/VB1 口徑用，不含 operand 明細）。
只靜態分析，絕不執行樣本；不改主檔。"""
import os, sys, json, collections, random, hashlib, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))  # work_v20/c_semantic -> vb1_decoder/
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "work_v9", "structure"))
import vb1_decoder as D                                  # noqa: E402
from common_v9 import VB23, VB1, category1               # noqa: E402

SEED = 20270109
SEED_PAIRED = 20270102
Q23 = {"assign": 10, "if_goto": 7, "goto": 4, "call": 4, "bare_expr": 4,
       "variant_op": 3, "method_placeholder": 2, "for_select_comment": 2}
TARGET23 = {2: 36, 3: 34}
Q1 = {"assign": 12, "if": 6, "structure": 5, "exit_error_goto": 4,
      "dim_const": 3, "call_or_expr": 4, "comment_only": 2}
OFF_RE = re.compile(r"'\s*(partial\s*)?@((?:0x)?[0-9a-fA-F]+)")  # VB1 @26cf 無 0x


def category23_v11(s):
    if re.match(r"If\b.*Then(\s+GoTo|\s*$)", s):
        return "if_goto"          # 含第九輪結構化 If（口徑調整，見 docstring）
    if re.match(r"GoTo\s", s):
        return "goto"
    if re.match(r"'\s*(FOR|NEXT|Select Case)", s):
        return "for_select_comment"
    if "variant_op" in s:
        return "variant_op"
    if ".method_" in s or "(...)" in s:
        return "method_placeholder"
    if re.match(r"Call\s", s):
        return "call"
    if "=" in s and not s.startswith("'"):
        return "assign"
    if s.startswith("'"):
        return "comment_only"
    return "bare_expr"


def collect(report, version, sample):
    stmts = []
    for m in report["modules"]:
        items = list(m["pseudo_basic"].items())
        for (key, lines), proc in zip(items, m["procs"]):
            insns = proc["instructions"]
            parsed = []
            for line in lines:
                mm = OFF_RE.search(line)
                if mm:
                    parsed.append({"off": int(mm.group(2), 16),  # 0x 與裸 hex 皆可
                                   "partial": bool(mm.group(1)),
                                   "text": line[:mm.start()].strip(),
                                   "note": line[mm.start():].strip()})
                else:
                    parsed.append({"off": None, "partial": False,
                                   "text": line.strip(), "note": None})
            idx = [i for i, p in enumerate(parsed) if p["off"] is not None]
            for pos, i in enumerate(idx):
                p = parsed[i]
                nxt = parsed[idx[pos + 1]]["off"] if pos + 1 < len(idx) else None
                if version == 1:
                    toks = [x for x in insns if p["off"] < x["off"]
                            and (nxt is None or x["off"] < nxt)]
                else:
                    toks = [x for x in insns if p["off"] <= x["off"]
                            and (nxt is None or x["off"] < nxt)]
                stmts.append({**p, "sample": sample, "version": version,
                              "module": m.get("name"), "proc": key,
                              "prev_text": parsed[idx[pos - 1]]["text"] if pos else None,
                              "next_text": parsed[idx[pos + 1]]["text"] if pos + 1 < len(idx) else None,
                              "tokens": [{"off": x["off"], "token": x["token"],
                                          "mnemonic": x["mnemonic"],
                                          "operands": x["operands"],
                                          **({"string": x["string"]} if "string" in x else {}),
                                          **({"family": True} if x.get("family") else {})}
                                         for x in toks]})
    return stmts


def agg_pseudo(r):
    out={}
    for m in r["modules"]:
        for k,v in (m["stats"].get("pseudo") or {}).items():
            if isinstance(v,(int,float)): out[k]=out.get(k,0)+v
    return out

def main():
    pools, totals, all23, all1 = {}, {}, [], []
    for ver, name, rel, blind in VB23:
        r = D.analyze(os.path.join(ROOT, rel),
                      os.path.join(ROOT, f"work_v6/runtime/VBRUN{ver}00.DLL"))
        stmts = collect(r, ver, name)
        all23 += stmts
        restored = sum(1 for s in stmts if not s["partial"])
        totals[name] = {"version": ver, "blind": bool(blind), "path": rel,
                        "sha256": hashlib.sha256(open(os.path.join(ROOT, rel), "rb").read()).hexdigest(),
                        "statements": r["totals"]["pseudo_statements"],
                        "restored": r["totals"]["pseudo_restored"],
                        "collected_restored": restored,
                        "collected_total": len(stmts),
                        "pseudo_agg": agg_pseudo(r),
                        "totals_extra": {k:r["totals"].get(k) for k in ("pseudo_restored_strict","pseudo_statements_exec","pseudo_restored_strict_exec","pseudo_identity_name_stmts","pseudo_partial","pseudo_comment_only","pseudo_restored_legacy_incl_comment")},
                        "completion": r.get("completion"),
                        "completion_strict": r.get("completion_strict"),
                        "completion_strict_exec": r.get("completion_strict_exec")}
        print(f"VB{ver} {name}: totals {r['totals']['pseudo_restored']}/"
              f"{r['totals']['pseudo_statements']} collected_restored={restored} "
              f"collected={len(stmts)}")
    for name, rel in VB1:
        r = D.analyze(os.path.join(ROOT, rel),
                      os.path.join(ROOT, "work_v3/orig/vbrun100.dll"))
        stmts = collect(r, 1, name)
        all1 += stmts
        totals[name] = {"version": 1, "path": rel,
                        "sha256": hashlib.sha256(open(os.path.join(ROOT, rel), "rb").read()).hexdigest(),
                        "statements": r["totals"]["pseudo_statements"],
                        "restored": r["totals"]["pseudo_restored"],
                        "strict_a": r["totals"].get("pseudo_restored_strict_a"),
                        "collected_restored": sum(1 for s in stmts if not s["partial"]),
                        "collected_total": len(stmts),
                        "pseudo_agg": agg_pseudo(r),
                        "totals_extra": {k:r["totals"].get(k) for k in ("pseudo_restored_strict","pseudo_statements_exec","pseudo_restored_strict_exec","pseudo_identity_name_stmts","pseudo_partial","pseudo_comment_only","pseudo_restored_legacy_incl_comment")},
                        "completion": r.get("completion"),
                        "completion_strict": r.get("completion_strict"),
                        "completion_strict_exec": r.get("completion_strict_exec")}
        print(f"VB1 {name}: {r['totals']['pseudo_restored']}/{r['totals']['pseudo_statements']}")

    def run_sample(seed, suffix):
        rng = random.Random(seed)
        pools, manual = {}, []

        def stratified(pool, quotas, catfn, prefix, target=None):
            by = collections.defaultdict(list)
            for s in pool:
                by[catfn(s["text"])].append(s)
            for cat in sorted(by):
                pools[f"{prefix}:{cat}"] = len(by[cat])
            quotas = dict(quotas)
            if target is not None:
                short = target - sum(min(n, len(by.get(c, []))) for c, n in quotas.items())
                if short > 0:
                    quotas["assign"] += short
                    print(suffix, prefix, "配額補入 assign +", short)
            out = []
            for cat, n in quotas.items():
                lst = sorted(by.get(cat, []),
                             key=lambda s: (s["sample"], s["proc"], s["off"]))
                picked = rng.sample(lst, min(n, len(lst)))
                for s in picked:
                    s2 = dict(s)
                    s2["category"] = cat
                    s2["id"] = f"{prefix}-{len(out) + 1:03d}"
                    out.append(s2)
                print(suffix, prefix, cat, f"{len(picked)}/{len(lst)}")
            return out

        manual += stratified([s for s in all23 if s["version"] == 2 and not s["partial"]],
                             Q23, category23_v11, "VB2", TARGET23[2])
        manual += stratified([s for s in all23 if s["version"] == 3 and not s["partial"]],
                             Q23, category23_v11, "VB3", TARGET23[3])
        manual += stratified(all1, Q1, category1, "VB1")
        for ver in (2, 3):
            pools[f"VB{ver}:restored_total"] = sum(
                1 for s in all23 if s["version"] == ver and not s["partial"])
        pools["VB1:restored_total"] = len(all1)
        with open(os.path.join(HERE, f"manual_samples_v20{suffix}.json"), "w", encoding="utf-8") as f:
            json.dump(manual, f, ensure_ascii=False, indent=1)
        with open(os.path.join(HERE, f"pools_v20{suffix}.json"), "w", encoding="utf-8") as f:
            json.dump({"seed": seed, "pools": pools, "totals": totals,
                       "quotas23": Q23, "target23": TARGET23, "quotas1": Q1,
                       "decoder_sha256": hashlib.sha256(open(os.path.join(ROOT, "vb1_decoder.py"), "rb").read()).hexdigest()},
                      f, ensure_ascii=False, indent=1)
        with open(os.path.join(HERE, f"manual_samples_v20{suffix}.txt"), "w", encoding="utf-8") as f:
            for s in manual:
                f.write(f"\n{s['id']} [{s['category']}] {s['sample']} {s['proc']} "
                        f"@{s['off']:#x} partial={s['partial']} note={s.get('note')}\n")
                f.write(f"  prev: {s['prev_text']}\n  text: {s['text']}\n  next: {s['next_text']}\n")
                f.write("  toks: " + " ; ".join(
                    f"{t['mnemonic'] or 'UNK_' + hex(t['token'])}{t['operands'] if t['operands'] else ''}"
                    + (f" str={t['string']!r}" if "string" in t else "")
                    + (" FAM" if t.get("family") else "") for t in s["tokens"]) + "\n")
        print(suffix, "wrote", len(manual), "pools", pools)
        return manual

    with open(os.path.join(HERE, "full_pool_v20.jsonl"), "w", encoding="utf-8") as f:
        for s_ in all23 + all1:
            f.write(json.dumps({k: s_[k] for k in
                    ("sample","version","module","proc","off","partial","text","prev_text","next_text")},
                    ensure_ascii=False) + "\n")
    manual = run_sample(SEED, "")
    run_sample(SEED_PAIRED, "_paired")
    with open(os.path.join(HERE, "verdicts_template_v20.json"), "w", encoding="utf-8") as f:
        json.dump({s["id"]: ["correct|identity|error", "error_code_or_null", "reason"]
                   for s in manual}, f, ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()
