# 第二十＋二十一輪整合報告（A/B/C/D 四路彙整＋v21 追加）

日期：2026-12-29。分路報告：`work_v20/a_longtail/report.md`、
`work_v20/b_form/report.md`、`work_v20/c_semantic/report.md`、
`work_v20/d_blind/report.md`。樣本/runtime/VBX 全程只靜態分析、
絕不執行；樣本不打包、不上傳。版號 v21（第二十一輪）。

## 整合動作

1. 依序套 A→B→C→D patch 到主程式。衝突處理：D patch 的
   decoder `_fp_pt` 區塊因 fuzz 插入 `_FP_PROP_TYPES` 定義前
   （import NameError），人工移至與 GUI 相同位置（VBMailslots
   後）；decoder/GUI 共用 `_fp_*` 函式 43 支逐字一致、
   `_FP_PROP_TYPES` 742 項兩檔相等、其餘 `_FP_*` dict 相等。
   A 與 D 同改 VB2 0x28E3（A 定名 TEXT_HEIGHT_FN、D override
   長度 2）一致無衝突。C 守衛整合後補 DUP_SELECT 豁免
   （合法 dup select 值非運算元遺失，Select 結構化測試回歸）。
2. 版號同步：GUI `GUI_VERSION = "v21（第二十一輪）"`、
   `啟動GUI.bat`、`先看我.txt`、README 標題與第二十一輪節、
   GUI_README。LICENSE 原文（MIT，Copyright (c) 2026
   game76420，與公開 repo 現行 LICENSE 逐字相同）補入根目錄，
   完整包與輕量包都放。
3. 第二十一輪追加：字族度量對映擴充、VBX 外觀分支、
   疊頁預設頁探索（負結果：全語料偽 Basic 無 `.Visible`
   指派行，屬性名為身分名，無證據不猜）、語意抽查擴大三倍。

## 量化（同口徑 v19 → v21）

| 組 | v19 | v21 | desync |
|---|---|---|---|
| 全 92 支 | 149,522/169,802＝88.06% | 164,422/180,769＝90.96% | 30→4 |
| 主 31 支 | 43,179/46,528＝92.80% | 43,175/46,532＝92.79% | 0 |
| 主31 VB2/VB3/VB1 | 96.51/98.85/85.43% | 96.70/98.75/85.43% | 0 |
| 新盲測 34 支 | 43,587/52,051＝83.74% | 47,668/54,719＝87.11% | 13→0 |
| 全 126 支 | — | 212,090/235,488＝90.06% | 4 |

表單全 126 支：1,068 表單、23,762 控制項、有幾何 16,739、
clean drawn 14,942、重疊新口徑 2,938（排除祖孫 1,449）、
文字溢出換行感知 312/9,547＝3.27%。92 支重疊 3,218→2,090、
溢出 3.67%→3.56%、九維度 48.61/99.91（measure_preview 重跑）。
量化腳本 `collect126.py`/`stats126.py`，產出 quant_v21.json、
stats126_*.json、census126.json、preview_v21_92.json。

## 語意抽查擴大（seed 20270111）

VB2+VB3 n=210（108+102，配額三倍）：加權可接受 99.66%
（VB2 100%、VB3 99.55%），未加權 209/210，Wilson 95% CI
97.4–99.9%。唯一錯誤 E_EXPR_OPERAND_LOST_RESID1
（VB3-094 ElseIf Sgn 運算元遺失）。VB1 n=36 雙軌舊 74.73%/
新 87.48%。判定固化 `verdicts_v21.json`，樣本
`manual_samples_v21.json/.txt`、`pools_v21.json`。

## 測試與截圖

test_decoder 252 PASS、test_samples 215 PASS（KINGCORN/
3DXWD/AMAZONS 下限依 C 守衛實測調整並註明）、test_gui
（Xvfb）86 PASS，0 FAIL。截圖 gui_screenshots/49–54 逐張：
VB1 PrefList、VB2 WavSorter MainForm、FontMonster MainForm
修後（隱藏 80）、偽 Basic BCRYP、HebrewCalendar cfs
（ctCHECK 核取）、WinCraps aboutfrm 零控制項。Xvfb 無視窗
管理員標題列不入鏡，標題程式驗證 v21。

## 仍未解

Tier B 2,503 occ 身分/方向；desync 剩 4；resid=1 運算元
遺失；VB1 Return/Exit；TxtWnd EV 槽；MMControl/
CommonDialog 版本變體；SSRibbon prop66 等 D 路未解；
z-order 推定；疊頁預設頁不猜；VB2/VB3 真名不在 exe；
Windows 真機未測。
