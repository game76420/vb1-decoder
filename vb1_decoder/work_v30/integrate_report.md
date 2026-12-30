# VB 解碼器第三十輪整合報告（各項朝超越競品）

日期：2026-12-30。五路研究（a_tail、b_sig_declare、c_ide_ne、
d_form、e_blind）patch 依序 A→B→C→D→E 套入主程式（D 路 GUI
段套 vb1_gui.py；E 路 BINOP hunk 與 A 路 CURRENCY_MUL 同行
衝突，手工合併 INT_XOR_B；VB2 0x3248 A/E 兩名，E 名
LOAD_DESC_REF_B 後套覆寫，整合量化逐支無退步驗證）。
備份 `backup_v29_decoder.py`/`backup_v29_gui.py`。
樣本/runtime/VBX 只靜態分析、未執行、未打包、未上傳（個人
整合包含 runtime 只本地交付）。競品 VB Source Code Recovery
只學公開宣稱功能面，未拆核心、未找破解，不宣稱超越未實測。
Windows 真機驗證依指示本輪不做。

## 量化（整合後 quant_v30，311 支 desync 0、errors 0）

| 組 | v29 | v30 |
|---|---|---|
| 全 290 支 restored | 457,231/487,541＝93.78% | 460,389/487,545＝**94.43%**（+3,158） |
| 全 269 支 | 93.82% | **94.45%**（442,536/468,545） |
| 主 31 VB2/VB3 | 99.65% / 99.73% | **99.68% / 99.91%** |
| 新盲測 21 支 | 93.11%（v29 本體） | **94.90%**（42,480/44,765） |
| 全 311 支 | — | 502,869/532,310＝**94.47%**，desync 0 |

逐支對 v29（290 支）：restored 無一下降（113 支上升、合計
+3,158；分母 +4 為 oplen 切分修正）。測試：test_decoder
254 PASS、test_samples 215 PASS、test_gui Xvfb 86 PASS 全
ALL PASS（Ball Climber partial 預期更新為全還原 205/205）。
截圖 97–104（Xvfb 非真機，逐張分開、已親看，預覽標頭
v30 驗證），Windows 真機未測。

## 五路成果

- **A 敘述長尾**：269 支 +2,177（93.82→94.29% 單路口徑）；
  VB3 0x3180/0x317D 誤標 STORE 更正 LOAD_GLOBAL_VARIANT_REF
  （call_arg 760→1 最大根因）、陣列元素 C 家族、TAG_STRING_B、
  oplen 四處、Circle 省略 color、CALL_METHOD 引數區上界；
  dispatch id75 Date/id33 Error$ 等推定明標不計證實。
- **B 完整簽名/Declare**：簽名證實 90.94% 不變（不灌分），
  事件形狀推定層 +31（ground truth 449 支全對 0 誤判，含任一
  推定層 92.62% 分開計）；Declare 型別證實 43.51% 不變、
  含轉移推定 97.5→**98.66%**（轉移守衛 ByRef 框寬 bug 修正
  +15、donor 補入 +3；皆未完整 37→20 支）；Alias 格式未存
  以位元組搜尋再查佐證。
- **C IDE/NE packer**：**Shrinker 真樣本 1→3 支**（資源尾段
  佈局修正，3 支全解包精確消耗）；VBX 清單前綴假影修正去
  8 項；匯出擴至 151 支、strict 127 種
  **655,450/655,459**（剩 9 項原版 TabIndex 值保留明列）；
  WinLite 證據推進仍僅偵測（LZ77 文件證實、token 格式未證）；
  **IDE 實開未測明標**。
- **D 表單**：九維度新鏡像 86.76→**87.79%**（保守口徑
  86.76% 並列不擇高，pooled 87.41%，證實 +861）；
  TextBox/ComboBox Text 從未繪出真缺陷修正（138 例假
  caption 抑制）；重疊 2,057、溢出 4.99% 不變（設計疊放/
  裁切主體）；z-order 維持推定。
- **E 盲測**：新 21 支 v29 本體 93.11%→單路 94.78%→整合
  **94.90%**，desync 0、unknown 286→3、family 235→8；
  VB3 93.26→99.73%、VB2 97.57→98.62%（整合口徑）。

## 競品對照（宣稱未實測，口徑不同明講）

領先：免費開源 MIT（競品 US$149 起）、繁中 GUI＋表單預覽、
311 支量化公開、AI 使用說明、證據分級明標。
做到：UPX/DOS/OPTLOADER/PKLite/Shrinker 解包、DLL/OCX、
散裝 .FRM、掃描/復原報告。
接近：完整簽名證實 90.94%（含推定層 92.62%）、VB1 真名
99.80%（口徑不同）、Declare 含推定 98.66%（證實 43.51%
分開計）。
部分：IDE 可開（strict 655,450/655,459，實開未測）。
差距：敘述全語料 94.47% vs 宣稱 98.1%（分母口徑不同；
VB2 98.91%/VB3 99.04% 分版口徑，VB1 80.36% 為主要差距）。
不宣稱超越未實測數字。

## 仍未解

IDE 實開、完整簽名未完整 383 支（239 支空處理器依賴事件
綁定）、Declare Alias（格式未存）與剩 20 支第三方 DLL 型別、
WinLite NE segment token 格式、call_indirect_unresolved 956、
expr_operand_lost 殘 688、LODS_OP 殘 3、DISPATCH_69/8/138
等身分、z-order 推定、VB1 解讀率 80.36%（舊口徑註解不計）、
VB2/VB3 真名不在 exe、Windows 真機 GUI 未測。
