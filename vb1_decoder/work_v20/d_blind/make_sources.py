#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""由 candidates.json 選主 exe 產 sources.json（全新盲測登記）。
入選條件：NE import 與預期版一致、exe hash 不在既有語料/下載盤點、
非 SETUP/INSTALL 安裝程式（主程式壓縮未展開者排除並記錄）。"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = {  # 多 exe 包指定主程式
    "NCC1701": "NCC1701.EXE", "InContact": "CONTACT.EXE",
    "ScrollVB": "SCROLL-1.EXE", "TwoHandedSpades": "2hspades.exe",
    "Notebook23": "NOTEBOOK.EXE", "CtDiskCopy": "DISKCOPY.EXE",
    "AsciiConvert": "ASCIICON.EXE",
}
EXCLUDE_REASON = {
    "WinSimon": "NE import 無 VBRUN（KERNEL/GDI/USER/SOUND），非 VB，排除",
    "MemoryGame": "exe hash 已存在於 work_v6/tmp/x_MEMGM10（先前下載），非全新，排除",
    "NorskTranslator": "zip 內僅巢狀 PROGRAM.ZIP/INDEX.ZIP，無主 exe 展開，排除",
    "WizFormat": "主程式 WFORMAT.EX_ 壓縮未展開，且 work_v13 已下載過，排除",
    "WordGrid": "zip 內僅 SETUP.EXE，主程式壓縮未展開，排除",
    "BudgetMaker": "主程式 BUD5.EX_ 壓縮未展開，排除",
    "WinKillr": "zip 內僅 SETUPWK.EXE，主程式壓縮未展開，排除",
    "PrintersApprentice": "zip 內僅 INSTALL.EXE，主程式壓縮未展開，排除",
}
cands = json.load(open(os.path.join(HERE, "candidates.json")))
selected, excluded = [], []
for r in cands:
    if r["name"] in EXCLUDE_REASON:
        excluded.append({"name": r["name"], "archive_id": r["archive_id"],
                         "reason": EXCLUDE_REASON[r["name"]]})
        continue
    main = MAIN.get(r["name"])
    exes = [e for e in r["exes"]
            if e["vb_version"] == r["expected_vb"]
            and not e["already_in_corpus_hash"]
            and (main is None or e["exe"] == main)]
    assert len(exes) == 1, (r["name"], exes)
    e = exes[0]
    selected.append({
        "name": r["name"], "title": r.get("title"),
        "category": r["category"], "fresh_blind": True,
        "archive_id": r["archive_id"], "inner_path": r.get("inner_path"),
        "url": r["url"], "zip": r["zip"], "zip_path": r["zip_path"],
        "zip_bytes": r["zip_bytes"], "zip_sha256": r["zip_sha256"],
        "exe": e["exe"], "exe_path": e["exe_path"],
        "exe_bytes": e["bytes"], "exe_sha256": e["sha256"],
        "ne_import": e["ne_import"], "vb_version": e["vb_version"],
        "imports": e["imports"],
        "note": "NE import 實測驗證；exe hash 不在既有 92 支語料與"
                "歷輪下載盤點（303 hash）中",
    })
out = {
    "note": "第二十輪 D 全新盲測：archive.org 來源（VB1 含 "
            "630-windows-3x-games 合輯 zip 內個別 zip 直連），"
            "NE import 驗證版本，樣本只靜態分析絕不執行、不打包、"
            "不上傳 GitHub。",
    "selected": selected,
    "excluded_candidates": excluded,
}
json.dump(out, open(os.path.join(HERE, "sources.json"), "w"),
          ensure_ascii=False, indent=1)
import collections
print(collections.Counter((s["vb_version"], s["category"])
                          for s in selected), len(selected))
for s in selected:
    print(s["vb_version"], s["category"], s["name"], s["archive_id"],
          s["exe"], s["exe_bytes"])
print("excluded", len(excluded))
