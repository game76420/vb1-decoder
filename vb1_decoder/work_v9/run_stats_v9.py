#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第九輪量化：31 支樣本（VB1 11 + VB2/VB3 20）逐支第八→第九對照、
partial 根因分類變化、結構化率、VB1 三口徑。樣本只靜態分析。
產出同目錄 stats_v9.json。基線讀 vb1tighten/stats.json（第八輪）。"""
import collections
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
import vb1_decoder as D  # noqa: E402

RT = {1: "work_v3/orig/vbrun100.dll",
      2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}
VB1 = [("rodent", "work_v3/orig/rodent.exe"),
       ("Jigsawed", "work_v3/samples/jigsawed/JIGSAWED.EXE"),
       ("Rattler", "work_v3/samples/rattler/RATTLER.EXE"),
       ("Filer", "work_v3/samples/filer/FILER.EXE"),
       ("Rockford", "work_v3/samples/rockford/ROCKFORD.EXE"),
       ("BBRRW", "work_v5/newsamples/samples/BBRRW.EXE"),
       ("FONTER", "work_v5/newsamples/samples/FONTER.EXE"),
       ("GAPS", "work_v5/newsamples/samples/GAPS.EXE"),
       ("SOTCALC", "work_v5/newsamples/samples/SOTCALC.EXE"),
       ("VBDIAL", "work_v5/newsamples/samples/VBDIAL.EXE"),
       ("WINWIS", "work_v5/newsamples/samples/WINWIS.EXE")]
VB23 = [("work_v6/samples/vb2/hangem/HANGEM.EXE", 2, "known"),
        ("work_v6/samples/vb2/ball-climber/BALLCLIM.EXE", 2, "known"),
        ("work_v6/samples/vb2/four-seasons/FS.EXE", 2, "known"),
        ("work_v6/samples/vb2/double-match/DBLMATCH.EXE", 2, "known"),
        ("work_v6/samples/vb2/neural-ned/NEDWORLD.EXE", 2, "known"),
        ("work_v6/samples/vb2/zanti/ZANTI05.EXE", 2, "known"),
        ("work_v6/samples/vb2/kings-corners/KINGCORN.EXE", 2, "known"),
        ("work_v6/samples/vb2/icicle-solitaire/ICICLE.EXE", 2, "known"),
        ("work_v7/blind/slgolf10/extracted/GOLF.EXE", 2, "blind"),
        ("work_v6/samples/vb3/cyberspace-crossword/3DXWD.EXE", 3, "known"),
        ("work_v6/samples/vb3/bogle/BOGLE.EXE", 3, "known"),
        ("work_v6/samples/vb3/noisy-video-poker/NOISY.EXE", 3, "known"),
        ("work_v6/samples/vb3/game-of-the-amazons/AMAZONS.EXE", 3, "known"),
        ("work_v6/samples/vb3/accordion-solitaire/ACCORD.EXE", 3, "known"),
        ("work_v6/samples/vb3/swatm/SWATM.EXE", 3, "known"),
        ("work_v6/samples/vb3/wintriv/WINTRIV.EXE", 3, "known"),
        ("work_v6/samples/vb3/bcryp/BCRYP.EXE", 3, "known"),
        ("work_v7/blind/benware/extracted/KIDGAMES/CARDWAR2.EXE", 3, "blind"),
        ("work_v7/blind/benware/extracted/KIDGAMES/CLOCKSOL.EXE", 3, "blind"),
        ("work_v7/blind/benware/extracted/KIDGAMES/TTT.EXE", 3, "blind")]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def pct(a, b):
    return round(100.0 * a / b, 2) if b else 0.0


def main():
    base = json.load(open(os.path.join(HERE, "vb1tighten", "stats.json"),
                          encoding="utf-8"))
    base_vb1 = {x["name"]: x for x in base["vb1_per_sample"]}
    base_vb23 = {x["exe"]: x for x in base["vb23_per_sample"]}
    out = {"meta": {"decoder_sha256": sha256(os.path.join(ROOT, "vb1_decoder.py")),
                    "static_only": True,
                    "baseline": "work_v9/vb1tighten/stats.json（第八輪）"},
           "vb1_per_sample": [], "vb23_per_sample": []}
    # VB1
    tot = collections.Counter()
    for name, rel in VB1:
        r = D.analyze(os.path.join(ROOT, rel),
                      os.path.join(ROOT, RT[1]))
        t = r["totals"]
        b = base_vb1[name]
        rec = {"name": name, "exe": rel, "version": 1,
               "completion_loose": r["completion"]["percent"],
               "completion_strict": r["completion_strict"]["percent"],
               "completion_strict_exec":
                   r["completion_strict_exec"]["percent"],
               "statements": t["pseudo_statements"],
               "loose_restored": t["pseudo_restored"],
               "strict_restored": t["pseudo_restored_strict"],
               "strict_pct": pct(t["pseudo_restored_strict"],
                                 t["pseudo_statements"]),
               "exec_statements": t["pseudo_statements_exec"],
               "exec_strict_restored": t["pseudo_restored_strict_exec"],
               "exec_strict_pct": pct(t["pseudo_restored_strict_exec"],
                                      t["pseudo_statements_exec"]),
               "identity_name_stmts": t["pseudo_identity_name_stmts"],
               "desyncs": t["desyncs"],
               "v8_strict_restored": b["strict_restored"],
               "v8_exec_statements": b["exec_statements"],
               "delta_strict_vs_v8":
                   t["pseudo_restored_strict"] - b["strict_restored"]}
        out["vb1_per_sample"].append(rec)
        tot.update({k: rec[k] for k in
                    ("statements", "loose_restored", "strict_restored",
                     "exec_statements", "exec_strict_restored",
                     "identity_name_stmts", "desyncs",
                     "v8_strict_restored", "v8_exec_statements")})
        print(f"VB1 {name}: loose {rec['loose_restored']}/{rec['statements']}"
              f" strict {rec['strict_restored']} ({rec['strict_pct']}%)"
              f" exec {rec['exec_strict_restored']}/{rec['exec_statements']}"
              f" ({rec['exec_strict_pct']}%) delta_strict"
              f" {rec['delta_strict_vs_v8']:+d}")
    tot["strict_pct"] = pct(tot["strict_restored"], tot["statements"])
    tot["exec_strict_pct"] = pct(tot["exec_strict_restored"],
                                 tot["exec_statements"])
    tot["v8_strict_pct"] = pct(tot["v8_strict_restored"], tot["statements"])
    out["vb1_total"] = dict(tot)
    # VB2/VB3
    groups = {2: collections.Counter(), 3: collections.Counter()}
    reason_events = {2: collections.Counter(), 3: collections.Counter()}
    pseudo_keys = collections.Counter()
    for rel, ver, origin in VB23:
        r = D.analyze(os.path.join(ROOT, rel),
                      os.path.join(ROOT, RT[ver]))
        t = r["totals"]
        b = base_vb23[rel]
        rec = {"exe": rel, "name": os.path.basename(rel), "version": ver,
               "origin": origin,
               "completion": r["completion"]["percent"],
               "v8_completion": b["completion"],
               "statements": t["pseudo_statements"],
               "restored": t["pseudo_restored"],
               "partial": t["pseudo_statements"] - t["pseudo_restored"],
               "restored_pct": pct(t["pseudo_restored"],
                                   t["pseudo_statements"]),
               "v8_restored": b["restored"],
               "delta_restored_vs_v8": t["pseudo_restored"] - b["restored"],
               "desyncs": t["desyncs"],
               "structured_if": t.get("pseudo_structured_if", 0),
               "if_goto_total": t.get("pseudo_if_goto_total", 0),
               "retained_branch": t.get("pseudo_retained_branch", 0),
               "label_defs": t.get("pseudo_label_defs", 0),
               "for_paired": t.get("pseudo_for_paired", 0),
               "calls_indirect": t.get("calls_indirect", 0),
               "calls_indirect_resolved":
                   t.get("calls_indirect_resolved", 0),
               "calls_named": t.get("calls_named", 0),
               "calls": t.get("calls", 0)}
        out["vb23_per_sample"].append(rec)
        g = groups[ver]
        for k in ("statements", "restored", "partial", "v8_restored",
                  "desyncs", "structured_if", "if_goto_total",
                  "retained_branch", "label_defs", "for_paired",
                  "calls_indirect", "calls_indirect_resolved"):
            g[k] += rec[k]
        for m in r["modules"]:
            for k, v in (m["stats"].get("pseudo") or {}).items():
                pseudo_keys[k] += v
                if k.startswith("reason_"):
                    reason_events[ver][k[7:]] += v
        print(f"VB{ver} {rec['name']}: {rec['restored']}/{rec['statements']}"
              f" ({rec['restored_pct']}%) v8 {b['restored']}"
              f" delta {rec['delta_restored_vs_v8']:+d}"
              f" completion {rec['completion']}% (v8 {b['completion']}%)"
              f" structured {rec['structured_if']}/{rec['if_goto_total']}"
              f" indirect {rec['calls_indirect_resolved']}"
              f"/{rec['calls_indirect']}")
    out["vb23_groups"] = {}
    for ver in (2, 3):
        g = dict(groups[ver])
        g["restored_pct"] = pct(g["restored"], g["statements"])
        g["v8_restored_pct"] = pct(g["v8_restored"], g["statements"])
        g["delta_restored_vs_v8"] = g["restored"] - g["v8_restored"]
        g["structured_rate"] = pct(g["structured_if"], g["if_goto_total"])
        out["vb23_groups"][f"VB{ver}"] = g
    allg = collections.Counter()
    for ver in (2, 3):
        allg.update(groups[ver])
    allg = dict(allg)
    allg["restored_pct"] = pct(allg["restored"], allg["statements"])
    allg["v8_restored_pct"] = pct(allg["v8_restored"], allg["statements"])
    allg["delta_restored_vs_v8"] = allg["restored"] - allg["v8_restored"]
    allg["structured_rate"] = pct(allg["structured_if"],
                                  allg["if_goto_total"])
    out["vb23_groups"]["ALL"] = allg
    # partial 根因事件數對照（第八輪 stmt_with/token_events 見基線）
    base_reasons = base["vb23_groups"]["ALL"]["reasons"]
    reasons_all = collections.Counter()
    for ver in (2, 3):
        reasons_all.update(reason_events[ver])
    out["partial_reason_events"] = {
        "note": "第九輪為 token/事件計數（pseudo reason_* 合計）；"
                "第八輪欄位為含根因敘述數（stmt_with）與事件數"
                "（token_events），口徑不同不可直接相減，僅並列",
        "v9_events_all": dict(reasons_all.most_common()),
        "v9_events_vb2": dict(reason_events[2].most_common()),
        "v9_events_vb3": dict(reason_events[3].most_common()),
        "v8_stmt_with_all": {k: v["stmt_with"]
                             for k, v in base_reasons.items()},
        "v8_token_events_all": {k: v["token_events"]
                                for k, v in base_reasons.items()},
    }
    out["pseudo_event_counts"] = dict(pseudo_keys.most_common())
    with open(os.path.join(HERE, "stats_v9.json"), "w",
              encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(json.dumps({"vb1_total": out["vb1_total"],
                      "vb23_groups": out["vb23_groups"]},
                     ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
