#!/usr/bin/env python3
"""v40-D 測試: 孤兒形狀推定擴充/本體模板同一性/placeholder 推定/
WinLite blocker。樣本只靜態分析。"""
import importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
s = importlib.util.spec_from_file_location(
    "dec", os.path.join(HERE, "vb1_decoder.py"))
D = importlib.util.module_from_spec(s); s.loader.exec_module(D)
PASS = FAIL = 0

def chk(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1; print("PASS", name)
    else:
        FAIL += 1; print("FAIL", name)

def sigs(rel, rt):
    r = D.analyze(os.path.join(ROOT, rel), os.path.join(ROOT, rt))
    out = {}
    for m in r.get("modules", []):
        for p in m.get("procs", []):
            out[p.get("name")] = p.get("signature") or {}
    return r, out

# CardsMore25: frame16 模板+形狀, frame20 arg1 存取形狀
r, sg = sigs("work_v22/c_blind/samples/CardsMore25/extracted/CARDS.EXE",
             "work_v6/runtime/VBRUN300.DLL")
for nm in ("Bizcard_Proc61", "Bizcard_Proc138"):
    chk(f"cards {nm} event_shape mouse",
        sg[nm].get("types_event_shape_inferred")
        == ["Integer", "Integer", "Single", "Single"]
        and sg[nm].get("complete_event_shape_inferred"))
    chk(f"cards {nm} template mouse",
        sg[nm].get("types_template_inferred")
        == ["Integer", "Integer", "Single", "Single"]
        and sg[nm].get("complete_template_inferred"))
    chk(f"cards {nm} not proven",
        not sg[nm].get("types_proven"))
chk("cards Editorform_Proc0 frame20 mouse array",
    sg["Editorform_Proc0"].get("types_event_shape_inferred")
    == ["Integer", "Integer", "Integer", "Single", "Single"])
chk("cards totals template=2",
    (r.get("totals") or {}).get("sig_full_template_inferred") == 2)
chk("cards totals event_shape=11",
    (r.get("totals") or {}).get(
        "sig_full_event_shape_inferred") == 11)

# FootBall10: frame16 空本體形狀 (模板不採 insns<6), frame8 形狀
r, sg = sigs(
    "work_v22/c_blind/samples/FootSteps10/extracted/FOOTBALL.EXE",
    "work_v6/runtime/VBRUN200.DLL")
chk("football Proc15 frame16 mouse shape",
    sg["MainWindow_Proc15"].get("types_event_shape_inferred")
    == ["Integer", "Integer", "Single", "Single"])
chk("football Proc15 template not applied (empty body)",
    not sg["MainWindow_Proc15"].get("complete_template_inferred"))
for nm in ("MainWindow_Proc38", "MainWindow_Proc46"):
    chk(f"football {nm} frame8 IntInt",
        sg[nm].get("types_event_shape_inferred")
        == ["Integer", "Integer"])
chk("football totals event_shape=16",
    (r.get("totals") or {}).get(
        "sig_full_event_shape_inferred") == 16)
chk("football proven unchanged 264",
    (r.get("totals") or {}).get("sig_full_proven") == 264)

# Spades27: placeholder Integer 合併推定; frmAbout 維持未解
r, sg = sigs("work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE",
             "work_v6/runtime/VBRUN300.DLL")
chk("spades seg5_Proc19 placeholder combined all Integer",
    sg["seg5_Proc19"].get("types_combined_inferred")
    == ["Integer"] * 6
    and sg["seg5_Proc19"].get("complete_combined_inferred"))
chk("spades seg5_Proc19 not proven",
    not sg["seg5_Proc19"].get("types_proven"))
for nm in ("frmAbout_Proc6", "frmAbout_Proc7"):
    chk(f"spades {nm} remains unresolved",
        not sg[nm].get("complete_combined_inferred")
        and not sg[nm].get("complete_event_shape_inferred")
        and not sg[nm].get("complete_template_inferred"))

# WinLite blocker 維持僅偵測
data = open(os.path.join(
    ROOT, "work_v31/c_ide_ne/samples/WINLITE.EXE"), "rb").read()
lay = D.winlite_layout(data)
chk("winlite detect only", lay is not None
    and lay["name"] == "WinLite" and bool(lay["blockers"]))

print(f"{PASS} PASS / {FAIL} FAIL")
sys.exit(1 if FAIL else 0)
