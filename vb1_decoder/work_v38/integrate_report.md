# VB 解碼器第三十八輪整合報告（繼續加強＋加入 VB4 16-bit）

日期：2026-12-31。六路研究（a_tail、b_sig、c_ide、d_form、
e_blind、f_vb4）patch 依序 A→B→C→D→F 套入主程式（零 fuzz、
僅 offset；F 路一 hunk 與 C 路 VB40016 辨識重複，手動解為
保留 C 版同一行；D/F GUI 段套 vb1_gui.py；版號 v38，標題
「VB1–VB4 16-bit 萬用解碼器 v38（第三十八輪）」；整合修正：
GUI 無 procs 時以 pseudo_basic 鍵建樹節點，VB4 偽 Basic
骨架可點選）。備份 `backup_v37_decoder.py`/`backup_v37_gui.py`。
樣本/runtime/VBX 只靜態分析、未執行、未打包、未上傳（個人
整合包含 VBRUN100/200/300＋VB40016.DLL 只本地交付）。
競品 VB Source Code Recovery 只學公開宣稱功能面，未拆核心、
未找破解，不宣稱超越未實測。Windows 真機依指示本輪不做，
請張書維跑輕量包確認標題 v38。

## 量化（整合後 quant_v38，479 支 errors 0）

| 組 | v37 | v38 |
|---|---|---|
| 同 458 支 | 680,283/719,128＝94.60%，desync 0 | 680,519/719,129＝**94.63%**（+236、分母 +1 T&C40 BOS 還原），desync 0 |
| 全 479 支 | — | 699,670/739,874＝**94.57%**，desync **1**（WFORMAT） |
| 全 437 支 | 94.59% | **94.59%**（逐支全同） |
| 主 31 VB2/VB3 | 99.85% / 99.99% | **99.85% / 99.99%** |
| 新盲測 21 支 | 92.32%（v37 本體），desync 1 | **92.32%**（19,151/20,745，敘述無變化），desync **1**（WFORMAT 未解），表單 parse_error 5→3 |
| 分版（全 479） | VB1 81.37/VB2 99.70/VB3 99.83（458） | VB1 **81.17**/VB2 **99.79**/VB3 **99.83** |
| unknown/family | 70 / 250（全 458） | **0 / 0**（全 458）；全 479 為 20 / 29（新盲測） |

逐支對照 v37（458 支）：改善 2 支（WALLPIX +77、T&C40
+159）、退步 0 支、分母變化 1 支（T&C40 +1，BOS 還原）。

VB4 16-bit（另列分母，不混入敘述口徑，quant_vb4_v38.log）：
11 支辨識 11/11、表單 56（_IID_ 57）、控制項 1,260 全命名、
幾何 1,098、caption 935、選單 148、表單 caption 49/56、
字串字面值 11,153、公開成員 28、Declare 候選 16（推定）、
匯出 11/11、表單層 anomalies 0；**p-code 敘述 0% 未解**，
完成度 15.5%（容器/表單口徑）。

簽名/Declare（B 路同分母）：完整簽名證實
**4,188/4,228＝99.05%**（未完整 64→40）、含推定同為
99.05% 分開計；Declare 型別證實 46.32%（天花板）、含轉移
推定 **100%**（1,494/1,494）。
表單九維度（D 路，92 支同分母）：等權證實 **88.99%**
（保守 88.92% 並列不擇高；基線實測 88.92% 與交辦 88.93%
差異為撤銷假證實，已揭露）。
匯出（C 路 298 支整合版重匯出）：strict
**2,288,826/2,288,853**（181 種、失敗 27＝TabIndex 原版值
22＋表單/模組同名 5）、lost 0；**IDE 實開未測**。
WinLite 維持僅偵測。

測試：test_decoder 255 PASS、test_samples 215 PASS、
test_gui Xvfb 86 PASS（無期望更新；255 為 F 路新增 VB4 項）。
截圖 161–170（Xvfb 非真機，逐張分開、已親看，預覽標頭
v38 驗證；169 QUOTEDAY 表單預覽、170 QUOTEDAY 偽 Basic
骨架明標 p-code 未解），Windows 真機未測。

## 六路成果

- **A 敘述長尾**：unknown 70→0、family 250→0、restored +236；
  kind 入口/鏈首標籤補齊（WALLPIX UDT 定長字串、T&C40 Double）。
- **B 簽名/Declare**：DESC 上下文＋轉傳＋caller marker，
  完整簽名證實 98.49→99.05%；Declare 天花板維持、含推定 100%。
- **C IDE/WinLite**：匯出 298 支整合版重匯出、strict 181 種、
  IDE 風險盤點深化、VB40016 辨識標示；WinLite 全否證僅偵測；
  **IDE 實開未測明標**。
- **D 表單九維度**：新文法型別＋VBX 補齊/誤型修正，
  等權證實 88.99%（保守 88.92% 並列），假證實撤銷揭露。
- **E 盲測**：新 21 支 v37 本體 92.32%、desync 1（WFORMAT）、
  unknown 20/family 29，併入語料 479 支。
- **F VB4 16-bit**：容器/表單/控制項 partial（11 支、表單 56、
  控制項 1,260、p-code 敘述 0% 明標、完成度 15.5% 容器口徑）；
  SZDD cur0 修正連帶；VB40016.DLL 只進個人整合包本地。

## 競品對照（宣稱未實測，口徑不同明講）

領先：免費開源 MIT（競品 US$149 起）、繁中 GUI＋表單預覽、
479 支量化公開、AI 使用說明、證據分級明標。
做到：UPX/DOS/OPTLOADER/PKLite/Shrinker 解包、DLL/OCX、
散裝 .FRM、掃描/復原報告、VB5/VB6 辨識轉介（非整合）。
部分：VB4 16-bit 容器/表單 partial（p-code 未解，競品
VB4 支援宣稱未實測，不宣稱超越）；IDE 可開（strict
2,288,826/2,288,853，實開未測）。
接近：完整簽名證實 99.05%、VB1 真名 99.80%、
Declare 含推定 100%（證實 46.32% 分開計）。
差距：敘述嚴格口徑 94.57%（479 支）vs 宣稱 98.1%
（分母口徑不同；可執行口徑 v33 量測 99.52% 並列，競品
分母未知不宣稱超越；VB2 99.79%/VB3 99.83%）。
不宣稱超越未實測數字。

## 仍未解

VB4 p-code 敘述/token/handler、proc 切分/事件綁定/簽名、
完整屬性 propmap、OCX class 255、FRX 圖片匯出；WFORMAT
desync 1、WCUTIL unknown 0x4ed3×20、ARRAY_FAMILY 25；
IDE 實開、完整簽名未完整 40 支、Declare Alias 與證實率
天花板、WinLite token 文法、Tier B 猜測身分、z-order 推定、
字型預設、VB2/VB3 真名不在 exe、Windows 真機 GUI 未測。
