#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""定案選樣 -> sources.json（NE import 驗版、hash 全新檢查）。"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
# name -> (顯示名, 類別, 主 exe 檔名)
SELECT = {
    "MixCase136": ("MixCase136", "tool", "MIXCASE.EXE"),
    "IconChoice12": ("IconChoice12", "tool", "ICO-CHZ.EXE"),
    "G630_4PLAY10": ("FourPlay10", "game", "4PLAY.EXE"),
    "G630_GEMPW15": ("Empire15", "game", "EMPIRE.EXE"),
    "G630_GUESS1": ("GuessIt", "game", "GUESSIT!.EXE"),
    "G630_LIFEWRKS": ("LifeWorks", "app", "LIFEWS.EXE"),
    "G630_WINHAN": ("WinHangman", "game", "WINHANG.EXE"),
    "FoxFire13": ("FoxFire13", "game", "FF13.EXE"),
    "BBox10": ("BlackBox10", "game", "BLACKBOX.EXE"),
    "FootSteps10": ("FootBall10", "game", "FOOTBALL.EXE"),
    "GroceryManager202": ("GroceryManager202", "app", "GMW.EXE"),
    "WinBond31a": ("WinBond31a", "app", "WINBOND.EXE"),
    "ViaPrint": ("ViaPrint", "tool", "VIA.EXE"),
    "PrintSwitch13": ("PrintSwitch13", "tool", "PSWITCH.EXE"),
    "Spades27": ("Spades27", "game", "SPADES.EXE"),
    "CardsMore25": ("CardsMore25", "game", "CARDS.EXE"),
    "Solitaire09": ("AcesUp09", "game", "ACESUP.EXE"),
    "Kidware210": ("MathWiz210", "app", "MATHWIZ.EXE"),
    "GradeBook302": ("GradeBook302", "app", "GRADEBK.EXE"),
    "Measures11": ("Measures11", "tool", "measures.exe"),
    "TiffMaker12": ("TiffMaker12", "tool", "TIFMAKER.EXE"),
}
def load(fn):
    p = os.path.join(HERE, fn)
    return json.load(open(p)) if os.path.exists(p) else []
cands = {}
for fn in ("candidates.json", "candidates_630_a.json", "candidates_630.json"):
    for r in load(fn):
        cands[r["name"]] = r
inv = json.load(open(os.path.join(HERE, "existing_inventory.json")))
existing = set(inv["hashes"].keys())
selected, excluded = [], []
for key, (name, cat, exe) in SELECT.items():
    r = cands[key]
    e = next(x for x in r["exes"] if x["exe"].upper() == exe.upper())
    assert e["vb_version"] == r["expected_vb"], (key, e)
    assert e["sha256"] not in existing, (key, "hash dup")
    selected.append({
        "name": name, "title": r.get("title"), "category": cat,
        "fresh_blind": True, "archive_id": r["archive_id"],
        "inner_path": r.get("inner_path"), "url": r["url"],
        "zip": r["zip"], "zip_path": r["zip_path"],
        "zip_bytes": r["zip_bytes"], "zip_sha256": r["zip_sha256"],
        "exe": e["exe"], "exe_path": e["exe_path"],
        "exe_bytes": e["bytes"], "exe_sha256": e["sha256"],
        "ne_import": e["ne_import"], "vb_version": e["vb_version"],
        "imports": e["imports"],
        "note": "NE import 實測驗證；exe hash 不在既有 126 支語料與歷輪下載盤點（%d hash）中" % len(existing)})
# 排除記錄（摘要）
for key, reason in [
    ("QuickStudy30", "zip 內僅 WINSETUP.EXE，主程式未展開，排除"),
    ("CreditCardPlus12", "zip 內僅 SETUP.EXE 且無 VBRUN import，非 VB 主程式，排除"),
    ("WinWhatWhere20", "zip 內僅 SETUP.EXE，主程式未展開，排除"),
    ("GradeBook201", "與入選 GradeBook302 同程式不同版，為多樣性排除"),
    ("G630_CSHRTS37", "CSHEARTS.EXE hash 已在既有盤點，非全新，排除"),
    ("G630_ACC200", "ACCORD.EXE hash 已在既有盤點（主語料），排除"),
    ("G630_NEDWORLD", "NEDWORLD.EXE hash 已在既有盤點（主語料），排除"),
    ("G630_SWATM11", "SWATM.EXE hash 已在既有盤點（主語料），排除"),
]:
    if key in cands:
        excluded.append({"name": key, "archive_id": cands[key]["archive_id"], "reason": reason})
n630 = sum(1 for k in cands if k.startswith("G630_"))
excluded.append({"name": "630合輯其餘試取", "archive_id": "630-windows-3x-games",
                 "reason": "兩批共試取 %d 個未用內層 zip，多數 NE import 無 VBRUN（非 VB）或非 VB1，未入選；逐支結果見 candidates_630_a.json/candidates_630.json" % n630})
out = {"note": "第二十二輪 C 全新盲測：archive.org 來源（VB1 含 630-windows-3x-games 合輯 zip 內個別 zip 直連），NE import 驗證版本，樣本只靜態分析絕不執行、不打包、不上傳 GitHub。",
       "selected": selected, "excluded_candidates": excluded}
json.dump(out, open(os.path.join(HERE, "sources.json"), "w"), ensure_ascii=False, indent=1)
from collections import Counter
print(Counter((s["vb_version"], s["category"]) for s in selected), len(selected))
for s in selected:
    print(s["vb_version"], s["category"], s["name"], s["archive_id"], s["exe"], s["exe_bytes"], s["ne_import"])
