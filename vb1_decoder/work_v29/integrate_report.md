# VB 解碼器第二十九輪整合報告（各項朝超越競品）

日期：2026-12-30。五路研究（a_tail、b_sig_declare、c_ide_ne、
d_form、e_blind）patch 依序 A→B→C→D→E 套入主程式（D 路 GUI
段套 vb1_gui.py；GUI 以 import 使用 decoder 核心，A/E token
語意自動同步，表單預覽共用段由 D 路 GUI patch 同步），
無 reject，E 路定案標籤區塊接在 A 路區塊之後、無同 token
覆寫衝突。備份 `backup_v28_decoder.py`/`backup_v28_gui.py`。
樣本/runtime/VBX 只靜態分析、未執行、未打包、未上傳（個人
整合包含 runtime 只本地交付）。競品 VB Source Code Recovery
只學公開宣稱功能面，未拆核心、未找破解，不宣稱超越未實測。
Windows 真機驗證依指示本輪不做。

## 量化（整合後 quant_v29，290 支 desync 0、errors 0）

| 組 | v28 | v29 |
|---|---|---|
| 全 269 支 restored | 439,172/468,529＝93.73% | 439,602/468,541＝**93.82%**（+430） |
| 全 248 支 | 93.76% | **93.85%**（412,029/439,023） |
| 主 31 VB2/VB3 | 99.65% / 99.71% | **99.65% / 99.73%** |
| 新盲測 21 支 | 91.20%（v28 本體，desync 2） | **92.78%**（17,629/19,000），desync 0 |
| 全 290 支 | — | 457,231/487,541＝**93.78%**，desync 0 |

逐支對 v28（269 支）：restored 無一下降（68 支上升、合計
+430＝A +385＋E token 對舊語料 +45；新盲測整合 +56 於 E 路
單獨結果）；statements 分母變化 6 支（GradeBook +2、
GradeBook302 +1、FontMonster31 +3、MatchIt +1、
SimpleLauncher +2、CRIBBAGE +3）皆 oplen 切分修正，
該 6 支 restored 亦皆上升。誠實降級：A 路 expr_operand_lost
+37（GUESS 定案後堆疊殘留守衛改誠實降級）、B 路 Alias 推定
候選 49→44（擴池衝突移除）、引數名衝突 6 條移除。

測試：test_decoder 255 PASS、test_samples 215 PASS、
test_gui Xvfb 86 PASS。截圖 90–96（Xvfb 非真機，逐張分開、
已親看，預覽標頭與視窗標題 v29 驗證），Windows 真機未測。

## 五路成果

- **A Tier B 長尾**：14 類定案（VB2 8 入口、VB3 19 入口），
  LODS_OP_GUESS 246→3，269 支 +385、逐支無退步、desync 0；
  exec 對齊口徑整合後 439,602/446,287＝98.50% 僅供對照，
  競品 98.1% 分母定義未知，**不宣稱超越**。
- **B 完整簽名/Declare**：簽名證實 90.94% 不變（不灌分），
  呼叫端標記推定層 +29 分開計（與 v27 層重疊未合併）；
  Declare 型別證實 43.4→**43.5%**、含轉移推定
  95.2→**97.5%** 分開計（E/D 層外部宣告未實測明標）；
  Alias 格式未存維持。
- **C IDE/NE packer**：**Shrinker NE 解包完成**（真樣本
  SHRINK16.DLL 4 segment 精確消耗＋1 stored、reloc 40/40）；
  WinLite 僅偵測（INT3 加密 loader 證據推進）；匯出擴至
  109 支、strict 125 種 **435,778/435,789**（剩 11 項原版
  證據值）、MAK 8.3 檔名修正；**IDE 實開未測明標**。
- **D 表單**：九維度新鏡像 85.78→**86.76%**（保守口徑
  85.78% 並列不擇高，pooled 86.29%）；重疊 2,057、溢出
  4.99% 不變（設計疊放/裁切主體）；z-order 推定（無顯式欄）；
  SSRibbon AutoSize 解析＋GUI 置中真繪製修正。
- **E 盲測**：新 21 支 v28 本體 91.20%（desync 2）→E 路
  92.49%→整合 **92.78%**，desync 0、unknown 111→2。

## 競品對照（宣稱未實測，口徑不同明講）

領先：免費開源 MIT（競品 US$149 起）、繁中 GUI＋表單預覽、
290 支量化公開、AI 使用說明、證據分級明標。
做到：UPX/DOS/OPTLOADER/PKLite/Shrinker 解包、DLL/OCX、
散裝 .FRM、掃描/復原報告。
接近：完整簽名證實 90.94%、VB1 真名 99.80%（口徑不同）、
Declare 含推定 97.5%（證實 43.5% 分開計）。
部分：IDE 可開（strict 435,778/435,789，實開未測）。
差距：敘述全語料 93.78% vs 宣稱 98.1%（分母口徑不同）。
不宣稱超越未實測數字。

## 仍未解

IDE 實開、完整簽名未完整 383 支、Declare Alias（格式未存）
與剩 37 支第三方 DLL 型別、WinLite NE segment、Shrinker
僅 1 真樣本、LODS_OP 殘 3（VB3 0x4B28）、DISPATCH_75/33/69
等 dispatch 身分、z-order 推定、字型缺存預設、VB2/VB3
真名不在 exe、Windows 真機 GUI 未測。
