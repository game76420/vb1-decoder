# VB 解碼器第三十三輪整合報告（加強不如競品的項目）

日期：2026-12-30。四路研究（a_statement、b_sig_declare、
c_ide_ne、d_blind）patch 依序 A→B→C→D 套入主程式（C 路 GUI
段套 vb1_gui.py；D 路第 4 hunk 與 A 路 NEXT_SINGLE 渲染重複，
A 路已含，略過不重套）。備份 `backup_v32_decoder.py`/
`backup_v32_gui.py`。樣本/runtime/VBX 只靜態分析、未執行、
未打包、未上傳（個人整合包含 runtime 只本地交付）。競品
VB Source Code Recovery 只學公開宣稱功能面，未拆核心、
未找破解，不宣稱超越未實測。Windows 真機依指示本輪不做。

## 量化（整合後 quant_v33，374 支 desync 0、errors 0）

| 組 | v32 | v33 |
|---|---|---|
| 全 353 支 restored | 568,444/602,494＝94.35% | 571,981/605,620＝**94.45%**（+3,537，分母 +3,126 敘述拆分） |
| 全 374 支 | — | 588,191/623,274＝**94.37%**，desync 0 |
| 主 31 VB2/VB3 | 99.77% / 99.91% | **99.80% / 99.94%** |
| 新盲測 21 支 | 91.49%（v32 本體） | **91.82%**（16,210/17,654），desync 0 |
| 分版（全 374） | VB1 81.65/VB2 99.28/VB3 99.43 | VB1 **81.64**/VB2 **99.38**/VB3 **99.49** |

測試：test_decoder 254 PASS、test_samples 215 PASS、
test_gui Xvfb 見 test_gui.log。截圖 121–128（Xvfb 非真機，
逐張分開、已親看，預覽標頭 v33 驗證），Windows 真機未測。

## 四路成果（對應不如競品六項）

- **A 敘述率/VB1 口徑**：雙口徑查證實作——嚴格口徑
  94.35→94.44%（A 路單獨，353 支），可執行口徑（分母僅扣
  編譯器標記 marker 30,815，真未還原註解 151 仍計分母，
  修正舊版灌分）**99.52%**，VB1 可執行 **99.73%**；標記佔
  VB1 分母 18.07%，落差幾乎全由標記分母造成。競品 98.1%
  分母定義未知，雙口徑並列對照、不宣稱超越。長尾：
  expr_operand_lost 277→113、underflow:array_idx 181→32、
  VB1 partial 319→230、unknown 108→86（整合後 79）、
  family 114→105。逐支退步 4 支皆 Dim 邊界修正明列。
- **B 完整簽名/Declare**：根因突破——VB2/VB3 表單定義
  第 4 byte 0x80 型此前漏收（59 張），事件處理器未綁定。
  完整簽名證實 90.96→**94.63%**（4,001/4,228，+155），
  證實＋任一推定 93.80→**97.09%**（推定分開計）；Declare
  新增 F 轉移層（第三方 DLL 本體靜態反組譯，推定分開計），
  證實 46.32% 不變、含轉移推定 99.13→**99.87%**（剩
  13→2 支 MhPeekByte/MhPokeByte 無本體未驗證不入表）。
  Alias 格式未存結論不變。
- **C IDE/WinLite/VB5-VB6**：匯出驗證 193→214 支、strict
  143→150 種 **1,271,123/1,271,142**（失敗 19＝原版
  TabIndex 重複 18＋非 8.3 VBX 名 1，保留不假修）；設計段
  獨立註解行約 5.5 萬行搬移程式碼段（資訊不遺失）；
  **IDE 實開未測明標**。WinLite 新假設（DEFLATE/LZSS/LZW/
  RLE）全否證、條件熵證據「疑加密」再減弱，維持僅偵測。
  VB5/VB6 辨識後 --scan/GUI 明示轉介張書維 VB6 反編譯器
  https://github.com/game76420/vb6-decompiler（不整合核心）。
- **D 盲測**：新 21 支（各版 7）v32 本體 91.49→91.68%
  （D 路單獨）→整合 91.82%，desync 0、unknown 11→2、
  family 26→0；NEXT_SINGLE/LONG、Environ$、Point、
  Neg Long 等 handler 定案。

## 競品對照（宣稱未實測，口徑不同明講）

領先：免費開源 MIT（競品 US$149 起）、繁中 GUI＋表單預覽、
374 支量化公開、AI 使用說明、證據分級明標。
做到：UPX/DOS/OPTLOADER/PKLite/Shrinker 解包、DLL/OCX、
散裝 .FRM、掃描/復原報告、VB5/VB6 辨識轉介（競品一支
搞定 VB1–VB6，我們 VB1–3＋VB6 另一支轉介，非整合）。
接近：完整簽名證實 94.63%（含推定 97.09% 分開計）、
VB1 真名 99.80%、Declare 含推定 99.87%（證實 46.32%
分開計）。
部分：IDE 可開（strict 1,271,123/1,271,142，實開未測）。
差距：敘述嚴格口徑 94.37% vs 宣稱 98.1%（分母口徑不同；
可執行口徑 99.52% 並列對照，競品分母未知不宣稱超越；
VB2 99.38%/VB3 99.49%）。
不宣稱超越未實測數字。

## 仍未解

IDE 實開、完整簽名未完整 227 支、Declare Alias（格式未存）
與剩 2 支第三方 DLL 型別、WinLite token 文法、unknown 79、
family 105、call_indirect 93（全 374）、VB1 partial 235、
z-order 推定、VB2/VB3 真名不在 exe、Windows 真機 GUI 未測。
