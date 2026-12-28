#!/usr/bin/env python3
"""第七輪 16 支量化：與第六輪 README 及三線報告對照。"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
import vb1_decoder as D

SAMPLES = [
    (2, "Hangem", "hangem/HANGEM.EXE", 70.7), (2, "Ball Climber", "ball-climber/BALLCLIM.EXE", 72.5),
    (2, "Four Seasons", "four-seasons/FS.EXE", 71.2), (2, "Double Match", "double-match/DBLMATCH.EXE", 72.5),
    (2, "Neural Ned", "neural-ned/NEDWORLD.EXE", 69.9), (2, "Zanti!", "zanti/ZANTI05.EXE", 73.4),
    (2, "King's Corners", "kings-corners/KINGCORN.EXE", 72.1), (2, "Icicle Solitaire", "icicle-solitaire/ICICLE.EXE", 69.8),
    (3, "Cyberspace Crossword", "cyberspace-crossword/3DXWD.EXE", 60.6), (3, "Bogle", "bogle/BOGLE.EXE", 60.4),
    (3, "Noisy Video Poker", "noisy-video-poker/NOISY.EXE", 61.0), (3, "Game of the Amazons", "game-of-the-amazons/AMAZONS.EXE", 59.8),
    (3, "Accordion Solitaire", "accordion-solitaire/ACCORD.EXE", 59.9), (3, "SWATM", "swatm/SWATM.EXE", 63.8),
    (3, "WinTriv", "wintriv/WINTRIV.EXE", 72.9), (3, "BCRYP", "bcryp/BCRYP.EXE", 64.6),
]
rows = []
for ver, title, rel, v6 in SAMPLES:
    exe = os.path.join(ROOT, "work_v6/samples", f"vb{ver}", rel)
    rt = os.path.join(ROOT, "work_v6/runtime", f"VBRUN{ver}00.DLL")
    r = D.analyze(exe, rt); t = r["totals"]; c = r["completion"]["components"]
    rows.append({"ver": ver, "title": title, "v6": v6,
                 "v7": r["completion"]["percent"],
                 "components": {k: v["value"] for k, v in c.items()},
                 "totals": t})
    print(f"VB{ver} {title:24s} {v6:5.1f} -> {r['completion']['percent']:5.1f}  "
          f"proc {t['procs_ok']}/{t['procs']} tok {t['tokens']} "
          f"precise {t['precise']/t['tokens']:.3f} fam {t['family']} "
          f"desc {t['slot_identity']}/{t['slot_ops']} true {t['slot_true_named']} "
          f"call {t['calls_named']}/{t['calls']} (直{t['calls_direct']}=程序{t['calls_proc_target']}+外部{t['calls_ext_target']}+其他{t['calls_other_target']},間{t['calls_indirect']}) "
          f"arr {t['array_access']} pseudo {t['pseudo_restored']}/{t['pseudo_statements']} "
          f"ev {t['events_named_control']}/{t['events_total']} "
          f"formcap {t['form_caption']}/{t['forms']} geom {t['form_geometry']} "
          f"ctlrec {t['control_records']}/{t['control_count_total']} "
          f"decl {t['declare_functions']} ext {t['ext_descriptors']} link {t['declare_link_matched']}")
for ver in (2, 3):
    rs = [r for r in rows if r["ver"] == ver]
    agg = {}
    for r in rs:
        for k, v in r["totals"].items():
            if isinstance(v, (int, float)):
                agg[k] = agg.get(k, 0) + v
    print(f"VB{ver} 合計 procs {agg['procs']} tokens {agg['tokens']} "
          f"precise {agg['precise']/agg['tokens']:.4f} known {(agg['precise']+agg['family'])/agg['tokens']:.4f} "
          f"desc {agg['slot_identity']}/{agg['slot_ops']}={agg['slot_identity']/agg['slot_ops']:.4f} true {agg['slot_true_named']} "
          f"call {agg['calls_named']}/{agg['calls']} pseudo {agg['pseudo_restored']}/{agg['pseudo_statements']}={agg['pseudo_restored']/agg['pseudo_statements']:.4f} "
          f"ev {agg['events_named_control']}/{agg['events_total']} decl {agg['declare_functions']} ext {agg['ext_descriptors']} link {agg['declare_link_matched']}")
with open(os.path.join(HERE, "stats_v7.json"), "w", encoding="utf-8") as f:
    json.dump(rows, f, ensure_ascii=False, indent=1)
