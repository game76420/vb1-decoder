#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""patched 副本回歸 sanity：既有語料每版 3 支（test_samples
下限）+ form_preview_data 不崩潰。只靜態分析。"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(HERE, "patched"))
import vb1_decoder as D  # noqa: E402
import vb1_gui as G  # noqa: E402

CASES = [
    (1, "work_v3/orig/rodent.exe", 98.3, "work_v3/orig/vbrun100.dll"),
    (1, "work_v5/newsamples/samples/FONTER.EXE", 98.0,
     "work_v3/orig/vbrun100.dll"),
    (1, "work_v5/newsamples/samples/VBDIAL.EXE", 97.6,
     "work_v3/orig/vbrun100.dll"),
    (2, "work_v6/samples/vb2/hangem/HANGEM.EXE", 99.7,
     "work_v6/runtime/VBRUN200.DLL"),
    (2, "work_v6/samples/vb2/double-match/DBLMATCH.EXE", 98.2,
     "work_v6/runtime/VBRUN200.DLL"),
    (2, "work_v6/samples/vb2/kings-corners/KINGCORN.EXE", 99.2,
     "work_v6/runtime/VBRUN200.DLL"),
    (3, "work_v6/samples/vb3/cyberspace-crossword/3DXWD.EXE", 99.2,
     "work_v6/runtime/VBRUN300.DLL"),
    (3, "work_v6/samples/vb3/swatm/SWATM.EXE", 99.9,
     "work_v6/runtime/VBRUN300.DLL"),
    (3, "work_v6/samples/vb3/bcryp/BCRYP.EXE", 99.9,
     "work_v6/runtime/VBRUN300.DLL"),
]


def run(case):
    ver, rel, min_pct, rt = case
    exe = os.path.join(ROOT, rel)
    if not os.path.exists(exe):
        return {"sample": rel, "skip": True}
    rep = D.analyze(exe, os.path.join(ROOT, rt))
    forms = G.form_preview_data(rep, exe)
    t = rep["totals"]
    return {"sample": rel, "version": rep.get("vb_version"),
            "expected_version": ver, "desyncs": t.get("desyncs"),
            "procs": t.get("procs"), "procs_ok": t.get("procs_ok"),
            "completion": rep["completion"]["percent"],
            "min_completion": min_pct - 0.2, "forms": len(forms),
            "pass": rep.get("vb_version") == ver
            and t.get("desyncs") == 0
            and rep["completion"]["percent"] >= min_pct - 0.2}


if __name__ == "__main__":
    import multiprocessing as mp
    with mp.Pool(3) as pool:
        rows = pool.map(run, CASES)
    # _fp 共用段同步檢查：兩檔新增區塊文字一致
    dec = open(os.path.join(HERE, "patched", "vb1_decoder.py"),
               encoding="utf-8").read()
    gui = open(os.path.join(HERE, "patched", "vb1_gui.py"),
               encoding="utf-8").read()
    marker = "# 第二十輪盲測（work_v20/d_blind，34 支全新樣本）"
    sync = marker in dec and marker in gui and \
        dec.count('VBX:ctCHECK') == gui.count('VBX:ctCHECK')
    out = {"rows": rows, "fp_block_sync": sync,
           "all_pass": all(r.get("pass") for r in rows if not r.get("skip"))
           and sync}
    json.dump(out, open(os.path.join(HERE, "regression_patched.json"), "w"),
              ensure_ascii=False, indent=1)
    for r in rows:
        print(r)
    print("fp_block_sync", sync, "ALL_PASS", out["all_pass"])
