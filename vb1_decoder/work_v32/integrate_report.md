# VB 解碼器第三十二輪整合報告（原則一樣，各項超越競品）

日期：2026-12-30。五路研究（a_expr、b_sig_declare、c_ide_ne、
d_form、e_blind）patch 依序 A→B→C→D→E 套入主程式（D 路 GUI
段套 vb1_gui.py；五路 patch 皆乾淨套用無衝突）。
備份 `backup_v31_decoder.py`/`backup_v31_gui.py`。
樣本/runtime/VBX 只靜態分析、未執行、未打包、未上傳（個人
整合包含 runtime 只本地交付）。競品 VB Source Code Recovery
只學公開宣稱功能面，未拆核心、未找破解，不宣稱超越未實測。
Windows 真機驗證依指示本輪不做。

## 量化（整合後 quant_v32，353 支 desync 0、errors 0）

| 組 | v31 | v32 |
|---|---|---|
| 全 332 支 restored | 531,358/562,889＝94.40% | 532,191/562,904＝**94.54%**（+833，分母 +15） |
| 全 311 支 | 94.63% | **94.79%**（504,567/532,325） |
| 主 31 VB2/VB3 | 99.75% / 99.91% | **99.77% / 99.91%** |
| 新盲測 21 支 | 91.47%（v31 本體） | **91.57%**（36,253/39,590） |
| 全 353 支 | — | 568,444/602,494＝**94.35%**，desync 0 |

逐支對 v31（332 支）：2 支微降為誠實降級（SotCalc20
1825→1823、ZBWIN 1833→1832，舊版以殘留堆疊假值計
restored，修正後呈 `?` 降 partial），其餘無退步。
分版（全 353）：VB1 81.65%（117 支）、VB2 99.28%（116）、
VB3 99.43%（120）。測試：test_decoder 254 PASS、
test_samples 215 PASS、test_gui Xvfb 見 test_gui.log。
截圖 113–120（Xvfb 非真機，逐張分開、已親看，預覽標頭
v32 驗證），Windows 真機未測。

## 五路成果

- **A 敘述長尾**：all332 +811（A 路單獨口徑），
  expr_operand_lost 693→253、unknown 208→108、
  family 201→114、call_indirect_unresolved 102→7、
  spurious_literal 208→97、bare_residual_unconsumed
  189→114；根因多為堆疊模型少彈一格（索引屬性、
  Variant 暫存、回傳槽、STORE peek/pop 等 handler
  證實）。增加項明列：underflow:array_idx 155→181。
- **B 完整簽名/Declare**：簽名證實 90.96% 不變（無新
  證實來源不灌分），新「合併證據」推定層使任一推定
  去重 71→120、證實＋任一推定 92.65→**93.80%**
  （推定分開計，GT 631 支全對 0 誤判才採）；
  Declare 型別證實 46.32%（實測基線，v31 報告
  43.51% 為整合前口徑）、含轉移推定 99.06→
  **99.13%**（剩 14→13 支）；Alias 44→43 誠實降級。
- **C IDE/WinLite**：匯出 172→193 支、strict 137→143 種
  **1,170,144/1,170,156**（剩 12 項原版 TabIndex
  重複 11＋非 8.3 VBX 名 1，保留原版值不假修）；
  字串型屬性整數值不具名匯出修正；**IDE 實開未測
  明標**。WinLite 週期 XOR/add 與 checksum 假設
  否證，「疑加密」推定減弱，維持僅偵測。
- **D 表單**：九維度新鏡像 88.00→**88.23%**（保守
  口徑 88.00% 並列不擇高，pooled 87.61→87.90%，
  證實 +225）；重疊 2,057、溢出 4.99% 不變；
  z-order 維持推定。
- **E 盲測**：新 21 支 v31 本體 91.47%→整合
  **91.57%**，desync 0、unknown 5→0、family 33→0；
  VB2 Currency/SetAttr/GetAttr 等 handler 定案。

## 競品對照（宣稱未實測，口徑不同明講）

領先：免費開源 MIT（競品 US$149 起）、繁中 GUI＋表單預覽、
353 支量化公開、AI 使用說明、證據分級明標。
做到：UPX/DOS/OPTLOADER/PKLite/Shrinker 解包、DLL/OCX、
散裝 .FRM、掃描/復原報告。
接近：完整簽名證實 90.96%（含推定 93.80% 分開計）、
VB1 真名 99.80%（口徑不同）、Declare 含推定 99.13%
（證實 46.32% 分開計）。
部分：IDE 可開（strict 1,170,144/1,170,156，實開未測）。
差距：敘述全語料 94.35% vs 宣稱 98.1%（分母口徑不同；
VB2 99.28%/VB3 99.43% 分版口徑，VB1 81.65% 主因
comment_only 編譯器標記敘述佔分母）。
不宣稱超越未實測數字。

## 仍未解

IDE 實開、完整簽名未完整 382 支（262 支無推定層）、
Declare Alias（格式未存）與剩 13 支第三方 DLL 型別、
WinLite token 格式、expr_operand_lost 277、
underflow:array_idx 181、unknown 108、family 114、
call_indirect 殘 45（新盲 DAEDALUS 38 為主）、
z-order 推定、VB1 partial 319、VB2/VB3 真名不在 exe、
Windows 真機 GUI 未測。
