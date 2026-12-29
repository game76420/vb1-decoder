#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v26 C 路收集：以指定 pkg 目錄的 vb1_gui 收集 92 支同鏡像表單。
用法 collect_v26.py <pkg_dir> <out.pkl>。樣本只靜態分析不執行。
92 = main31 + blind_old4 + blind_new4 + v15new9 + v16all44，
與 v25 量測同分母（清單來源同 v25 報告口徑）。"""
import json, os, pickle, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
PKG = os.path.abspath(sys.argv[1]); OUT = sys.argv[2]
sys.path.insert(0, PKG)
import vb1_gui as gui  # noqa: E402
RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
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
VB23 = [("work_v6/samples/vb2/hangem/HANGEM.EXE", 2),
        ("work_v6/samples/vb2/ball-climber/BALLCLIM.EXE", 2),
        ("work_v6/samples/vb2/four-seasons/FS.EXE", 2),
        ("work_v6/samples/vb2/double-match/DBLMATCH.EXE", 2),
        ("work_v6/samples/vb2/neural-ned/NEDWORLD.EXE", 2),
        ("work_v6/samples/vb2/zanti/ZANTI05.EXE", 2),
        ("work_v6/samples/vb2/kings-corners/KINGCORN.EXE", 2),
        ("work_v6/samples/vb2/icicle-solitaire/ICICLE.EXE", 2),
        ("work_v7/blind/slgolf10/extracted/GOLF.EXE", 2),
        ("work_v6/samples/vb3/cyberspace-crossword/3DXWD.EXE", 3),
        ("work_v6/samples/vb3/bogle/BOGLE.EXE", 3),
        ("work_v6/samples/vb3/noisy-video-poker/NOISY.EXE", 3),
        ("work_v6/samples/vb3/game-of-the-amazons/AMAZONS.EXE", 3),
        ("work_v6/samples/vb3/accordion-solitaire/ACCORD.EXE", 3),
        ("work_v6/samples/vb3/swatm/SWATM.EXE", 3),
        ("work_v6/samples/vb3/wintriv/WINTRIV.EXE", 3),
        ("work_v6/samples/vb3/bcryp/BCRYP.EXE", 3),
        ("work_v7/blind/benware/extracted/KIDGAMES/CARDWAR2.EXE", 3),
        ("work_v7/blind/benware/extracted/KIDGAMES/CLOCKSOL.EXE", 3),
        ("work_v7/blind/benware/extracted/KIDGAMES/TTT.EXE", 3)]
BLIND = [("PIM", "work_v11/blind/samples/win3_3dcal/extracted/PIM.EXE", 2, "blind_old"),
         ("Subliminal", "work_v11/blind/samples/win3_sublim20/extracted/SUBLIMIN.EXE", 2, "blind_old"),
         ("BubbleChart", "work_v11/blind/samples/BUBBLE20_ZIP/extracted/BUBBLES.EXE", 3, "blind_old"),
         ("CalendarMaster", "work_v11/blind/samples/CALMAST_ZIP/extracted/CALMAST.EXE", 3, "blind_old"),
         ("PrintEnvelope", "work_v13/blind/samples/BENV232_ZIP/extracted/ENVELOPE.EXE", 2, "blind_new"),
         ("Infothek", "work_v13/blind/samples/INFOTK15_ZIP/extracted/INFOTHEK.EXE", 3, "blind_new"),
         ("HelpColr", "work_v13/blind/samples/HLPCOL_ZIP/extracted/HELPCOLR.EXE", 3, "blind_new"),
         ("SimpleLauncher", "work_v13/blind/samples/SL20_ZIP/extracted/SL.EXE", 2, "blind_new")]

def plan92():
    p = [(n, r, 1, "main31") for n, r in VB1]
    p += [(os.path.basename(r), r, v, "main31") for r, v in VB23]
    p += BLIND
    d = json.load(open(os.path.join(ROOT, "work_v15/blind/sources.json")))
    p += [(s["name"], s["exe_path"], s["vb_version"], "v15new9")
          for s in d["selected"]]
    for ver in (1, 2, 3):
        d = json.load(open(os.path.join(
            ROOT, f"work_v16/blind_vb{ver}/sources.json")))
        for v in d.values():
            if isinstance(v, list) and v and isinstance(v[0], dict) \
                    and "exe_path" in v[0]:
                p += [(s["name"], s["exe_path"], s["vb_version"],
                       "v16fresh" if s.get("fresh_blind") else "v16nonfresh")
                      for s in v]
    return p

def one(item):
    name, rel, ver, grp = item
    exe = os.path.join(ROOT, rel)
    try:
        rep = gui.decode_file(exe, os.path.join(ROOT, RT[ver]))
        forms = gui.form_preview_data(rep, exe)
        mods = [{"name": m.get("name"), "is_form": m.get("is_form"),
                 "runtime_captions": m.get("runtime_captions")}
                for m in rep.get("modules") or []]
    except Exception as exc:  # noqa: BLE001
        return {"sample": name, "ver": ver, "group": grp, "rel": rel,
                "error": repr(exc), "forms": [], "modules": []}
    for f in forms:
        for c in f["controls"]:
            for pic in c.get("pictures") or []:
                pic["payload_present"] = bool(pic.pop("payload", None))
        for pic in f.get("pictures") or []:
            pic["payload_present"] = bool(pic.pop("payload", None))
    return {"sample": name, "ver": ver, "group": grp, "rel": rel,
            "forms": forms, "modules": mods}

if __name__ == "__main__":
    plan = plan92()
    print("plan", len(plan), flush=True)
    with Pool(4) as pool:
        rows = pool.map(one, plan)
    pickle.dump(rows, open(OUT, "wb"))
    print("samples", len(rows),
          "errors", sum(1 for r in rows if r.get("error")),
          "forms", sum(len(r["forms"]) for r in rows),
          "controls", sum(len(f["controls"]) for r in rows
                          for f in r["forms"]))
