# VB 解碼器第三十九輪整合報告（繼續下一輪，VB4 p-code 第一優先）

日期：2026-12-31。六路研究（a_vb4pcode、b_vb4proc、c_tail、
d_sigide、e_form、f_blind）patch 依序 C→D→E→B→A 套入主程式；
A/B 在 analyze_vb4 衝突，手動合併（A p-code 解碼區塊＋B
描述子/事件/Declare/屬性/圖片，totals 合併、完成度組件改
A 口徑＋B 描述子 0.8）。整合另修 F 路 N1：VB4 record-list
文法變體 anomaly 時保留已解析 records 部分表單明標 partial，
不整張丟棄。版號 v39，標題「VB1–VB4 16-bit 萬用解碼器
v39（第三十九輪）」。備份 backup_v38_decoder.py/gui.py。
樣本/runtime/VBX 只靜態分析、未執行、未打包、未上傳（個人
整合包含 VBRUN100/200/300＋VB40016.DLL 只本地交付）。
競品只學公開宣稱，未拆核心、未找破解，不宣稱超越未實測。
Windows 真機本輪不做，請張書維跑輕量包確認標題 v39。

## 量化（整合後 quant_v39，494 支 errors 0）

| 組 | v38 | v39 |
|---|---|---|
| 同 479 支 | 699,670/739,874＝94.57%，desync 1 | **699,939/739,927＝94.60%**（+269、分母 +53），desync **0** |
| 全 494 支 | — | **713,647/753,844＝94.67%**，desync 0 |
| 主 31 VB2/VB3 | 99.85% / 99.99% | **99.88% / 100.00%** |
| 新盲測 15 支 VB1–3 | 98.45%（v38 本體） | **98.50%**（13,708/13,917），desync 0 |
| 分版（全 494） | VB1 81.17/VB2 99.79/VB3 99.83（479） | VB1 **81.15**/VB2 **99.83**/VB3 **99.84** |
| unknown/family | 20/29（全 479） | **0/0**（全 479）；全 494 family 44（新盲測 ONETOUCH/THUNKVB） |

VB4 16-bit（另列分母，不混入敘述口徑）：
舊 11 支 thunk 604、resolved 程序 589（97.5%）、unresolved
15、desync 程序 0；token 46,752、proven-oplen 46,734
（99.96%，token 對齊率非敘述還原率）、inferred 18；語意
證實 36,086（77.2%）/推定 10,106/未知 560；偽 Basic
restored 129/1,041（12.4%，BOS 切分嚴口徑）；描述子 853
（證實匹配 604/推定 110/歧義 139）、事件綁定 424/446
（命名證實 299）、Declare 完整 name+dll 40/44、屬性串流
整鏈 1,315/1,316、圖片 79 全辨識、表單 caption 51/56、
匯出 strict 自檢 300/300；程序簽名 0/604 未解。
新盲測 6 支辨識 6/6、表單 63/63（partial 7 張明標）、
控制項 799、選單 25、程序 374/382 resolved、desync 0
（iqan/selabd/prayers/HIDDEN 同族變體，多樣性明標）。

簽名/Declare（D 路同分母）：完整簽名證實維持
**4,188/4,228＝99.05%**（逐類普查無新證據不灌分）、含推定
99.31%（+11）分開計；Declare 型別證實 46.32%（天花板）、
含轉移推定 **100%**。表單九維度（E 路 92 支同分母）：
等權證實 **89.01%**（保守 88.99% 並列不擇高）。
匯出（D 路 298 支）：strict **2,289,023/2,289,045**
（失敗 22 僅 TabIndex 原版值，18/22 證實原版值）；**IDE
實開未測**。WinLite 維持僅偵測。

測試：test_decoder ALL PASS、test_samples ALL PASS、
test_gui Xvfb 86 PASS。截圖 171–179（Xvfb 非真機，逐張
分開、已親看，預覽標頭 v39 驗證；176 QUOTEDAY、177 iqan
偽 Basic 實解），Windows 真機未測。

## 六路成果

- **A VB4 p-code**：direct-threaded handler token=offset、
  thunk stride 切分、handler 符號模擬定 operand 長度、DP
  tiling；程序 589/604、token 對齊 99.96%、desync 0。
- **B VB4 周邊**：描述子→handler slot→stub→proc body 鏈、
  事件綁定 424/446、Declare 定案 40/44、屬性/圖片/匯出。
- **C 敘述長尾**：WFORMAT desync 根因（Select Case Currency
  分支族）通用修復；unknown/family 清零（全 479）。
- **D 簽名/IDE**：推定層 +11、表單拆段模組合併、strict
  失敗 27→22；證實層天花板維持不灌分；WinLite 全否證。
- **E 表單**：選單 prop11/12 文法、顏色對映補齊、誤對映
  撤銷；九維度 88.99→89.01%（保守 88.99% 並列）。
- **F 盲測**：新 21 支（VB1×2/VB2×7/VB3×6/VB4×6，VB1
  來源枯竭明標）；VB1–3 v38 本體 98.45%、desync 0；
  N1 VB4 主表單丟棄缺陷整合修復。

## 競品對照（宣稱未實測，口徑不同明講）

領先：免費開源 MIT（競品 US$149 起）、繁中 GUI＋表單預覽、
494 支量化公開（VB4 另列 17 支）、AI 使用說明、證據分級。
做到：UPX/DOS/OPTLOADER/PKLite/Shrinker 解包、DLL/OCX、
散裝 .FRM、掃描/復原報告、VB5/VB6 辨識轉介（非整合）。
部分→接近：VB4 16-bit 表單/事件/Declare＋p-code 實解
（token 對齊 99.96%、偽 Basic 嚴口徑 12.4%、程序名/簽名
未解）；IDE 可開（strict 2,289,023/2,289,045，實開未測）。
接近：完整簽名證實 99.05%（含推定 99.31%）、VB1 真名
99.80%、Declare 含推定 100%（證實 46.32% 分開計）。
差距：敘述嚴格口徑 94.67%（494 支）vs 宣稱 98.1%
（分母口徑不同；可執行口徑 v33 量測 99.52% 並列，競品
分母未知不宣稱超越；VB2 99.83%/VB3 99.84%）。
不宣稱超越未實測數字。

## 仍未解

VB4 程序名/簽名/事件參數/member 真名/call 目標身分、
unresolved thunk 15、推定語意 10,106、結構化 If/For、
描述子歧義 139、事件未命名 84、屬性未命名 613；
ONETOUCH/THUNKVB family 44、explicit GUESS 殘餘；
IDE 實開、完整簽名證實未完整 40、Declare Alias 與天花板、
WinLite 文法、z-order 推定、VB2/VB3 真名不在 exe、
VB1 新樣本來源枯竭、Windows 真機 GUI 未測。
