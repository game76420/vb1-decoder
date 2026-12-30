# VB 解碼器第三十一輪整合報告（原則一樣，各項超越競品）

日期：2026-12-30。五路研究（a_vb1、b_sig_declare、c_ide_ne、
d_form、e_blind）patch 依序 A→B→C→D→E 套入主程式（D 路 GUI
段套 vb1_gui.py；五路 patch 皆乾淨套用無衝突；test_decoder
VB3_CALL_TOKENS 預期更新為含入口鏈變體 6 token）。
備份 `backup_v30_decoder.py`/`backup_v30_gui.py`。
樣本/runtime/VBX 只靜態分析、未執行、未打包、未上傳（個人
整合包含 runtime 只本地交付）。競品 VB Source Code Recovery
只學公開宣稱功能面，未拆核心、未找破解，不宣稱超越未實測。
Windows 真機驗證依指示本輪不做。

## 量化（整合後 quant_v31，332 支 desync 0、errors 0）

| 組 | v30 | v31 |
|---|---|---|
| 全 311 支 restored | 502,869/532,310＝94.47% | 503,743/532,310＝**94.63%**（+874） |
| 全 290 支 | 94.43% | **94.60%**（461,236/487,545） |
| 主 31 VB2/VB3 | 99.68% / 99.91% | **99.75% / 99.91%** |
| 新盲測 21 支 | 89.90%（v30 本體） | **90.31%**（27,615/30,579） |
| 全 332 支 | — | 531,358/562,889＝**94.40%**，desync 0 |

逐支對 v30（311 支）：restored 無一下降（合計 +874）。
分版（全 332）：VB1 80.83%（110 支）、VB2 99.03%（109）、
VB3 99.31%（113）。測試：test_decoder 254 PASS、
test_samples 215 PASS、test_gui Xvfb 86 PASS 全 ALL PASS。
截圖 105–112（Xvfb 非真機，逐張分開、已親看，預覽標頭
v31 驗證），Windows 真機未測。

## 五路成果

- **A VB1/call_indirect**：call_indirect_unresolved
  **956→102（−854）**，三根因證實（CALL_PROC_C 入口鏈
  變體 token 未進投票、模組鏈 w29=4352 誤斷、鏈首由
  w15 指向）；VB1 分版 80.36% 不變，差距組成定案：
  缺口 25,306 = comment_only 25,055 + partial 251，
  可執行寬鬆口徑 99.76%，未改分母灌分；VB1 陣列
  load/store 全家族入渲染（strict +66 分開計）。
- **B 完整簽名/Declare**：簽名證實 90.94→**90.96%**
  （3,846/4,228，未完整 383→382，推定層分開計
  92.65%）；Declare 型別證實 43.51% 不變、含轉移
  推定 98.66→**99.06%**（剩 20→14 支）；負結果：
  heap 模板無型別編碼、空處理器放寬誤判過高不採。
- **C IDE/WinLite**：匯出 151→172 支、strict 127→137 種
  **789,416/789,426**（剩 10 項原版 TabIndex 值保留
  明列）；parse_text_frm VERSION 誤判真 bug 修正；
  **IDE 實開未測明標**。WinLite 明文 reloc 表定位、
  token 約 1.8 萬組合試解負結果（疑加密），維持僅偵測。
- **D 表單**：九維度新鏡像 87.79→**88.00%**（保守口徑
  87.79% 並列不擇高，pooled 87.61%，證實 +154）；
  重疊 2,057、溢出 4.99% 不變；z-order 維持推定；
  字型缺存預設等查證後維持推定不灌分。
- **E 盲測**：新 21 支 v30 本體 89.90%→整合 **90.31%**，
  desync 0、unknown 92→0、family 28→0；VB2 98.94%、
  VB3 98.32%（整合口徑）；VB1 84.26%（comment_only
  占比高拉低）。

## 競品對照（宣稱未實測，口徑不同明講）

領先：免費開源 MIT（競品 US$149 起）、繁中 GUI＋表單預覽、
332 支量化公開、AI 使用說明、證據分級明標。
做到：UPX/DOS/OPTLOADER/PKLite/Shrinker 解包、DLL/OCX、
散裝 .FRM、掃描/復原報告。
接近：完整簽名證實 90.96%、VB1 真名 99.80%（口徑不同）、
Declare 含推定 99.06%（證實 43.51% 分開計）。
部分：IDE 可開（strict 789,416/789,426，實開未測）。
差距：敘述全語料 94.40% vs 宣稱 98.1%（分母口徑不同；
VB2 99.03%/VB3 99.31% 分版口徑，VB1 80.83% 主因
comment_only 編譯器標記敘述佔分母）。
不宣稱超越未實測數字。

## 仍未解

IDE 實開、完整簽名未完整 382 支、Declare Alias（格式未存）
與剩 14 支第三方 DLL 型別、WinLite token 格式（疑加密）、
call_indirect_unresolved 殘 102、expr_operand_lost 693、
unknown 208、family 201、z-order 推定、VB1 partial 251、
VB2/VB3 真名不在 exe、Windows 真機 GUI 未測。
