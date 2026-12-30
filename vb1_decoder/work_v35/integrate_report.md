# VB 解碼器第三十五輪整合報告（繼續加強不如競品項目）

日期：2026-12-31。五路研究（a_tail、b_sig、c_ide、d_form、
e_blind）patch 依序 A→B→C→D 套入主程式（零 fuzz、僅 offset；
C/D 路 GUI 段套 vb1_gui.py；版號 v35，標題含版號）。備份
`backup_v34_decoder.py`/`backup_v34_gui.py`（SHA-256
1239653e…a51c2 / 45d421b4…7049）。樣本/runtime/VBX 只靜態
分析、未執行、未打包、未上傳（個人整合包含 runtime 只本地
交付）。競品 VB Source Code Recovery 只學公開宣稱功能面，
未拆核心、未找破解，不宣稱超越未實測。Windows 真機依指示
本輪不做，請張書維跑輕量包確認標題 v35。

## TIMEBILL desync 根因（整合輪修復）

VB1 條件分支入口以 mov ax,kind（3B 間隔）成組共用 handler
本體，operand 恆 1 word 標籤（假跳 je/jne/jcxz 至 2975
mov si,es:[si]、其餘 jmp 2990 add si,2 跳過；真跳組相反）。
oplen 模擬器在 x87/pop 序列前停步，Double 假跳組
（291C/291F/2925/2928）、Currency 假跳組（2901–290D）、
Long/Currency/Double/Variant 真跳組（29F9/29FC、2A09–2A0F、
2A1D–2A23、2A36–2A3C）共 20 入口誤判 oplen=0。TIMEBILL
Standard_Click 於 0x2928（kind49 Double ElseIf）起整段錯位。
修復：20 入口 override oplen=2＋語意命名＋IF/WHILE/DO_WHILE/
ELSEIF 集合（Currency 型別為 4-word 零測試推定明標）。
證據 `probe_timebill.py/.log`、`probe_timebill2.py/.log`。
連帶舊語料 ACCIS +1、BULMAK +2 restored。

## 量化（整合後 quant_v35，416 支 desync 0、errors 0）

| 組 | v34 | v35 |
|---|---|---|
| 全 395 支 | 619,356/655,763＝94.45% | 619,486/655,765＝**94.47%**（+130，逐支退步 0、改善 27 支） |
| 全 374 支 | 588,632/623,279＝94.44% | 588,674/623,281＝**94.45%**（+42） |
| 全 416 支 | — | 641,307/679,673＝**94.36%**，desync 0 |
| 主 31 VB2/VB3 | 99.80% / 99.97% | **99.80% / 99.97%** |
| 新盲測 21 支 | 91.11%（v34 本體，desync 1） | **91.27%**（21,821/23,908），desync 0 |
| 分版（全 416） | VB1 81.73/VB2 99.43/VB3 99.46（395） | VB1 **81.54**/VB2 **99.42**/VB3 **99.46** |
| unknown/family | 130 / 38（全 395） | **0 / 0**（全 395）；全 416 為 148 / 5（新盲測 VB3/VB2） |

新盲測分版：VB1 77.35%、VB2 98.29%、VB3 98.60%。
簽名/Declare（quant_sig_v35 整合實測）：完整簽名證實
**4,074/4,228＝96.36%**（未完整 154）、含推定 97.92% 分開計；
Declare 型別證實 46.32%（天花板）、含轉移推定 99.93%
（剩 1 支，推定衝突揭露）。
表單九維度（D 路量測；整合收集 92 支 errors 0、780 表單
同分母）：等權證實 **88.88%**（保守 88.83% 並列）。
匯出（整合實測 256 支）：strict **1,892,499/1,892,527**
（159 種、失敗 28 原版值保留）、roundtrip
258,521/258,542、lost 0；**IDE 實開未測**。

測試：test_decoder 254 PASS、test_samples 215 PASS、
test_gui Xvfb 86 PASS。截圖 137–144（Xvfb 非真機，逐張
分開、已親看，預覽標頭 v35 驗證；141 原 form_main 多隱藏
改 fm_sheet），Windows 真機未測。

## 五路成果

- **A 敘述長尾**：unknown 130→0、family 38→0、restored
  +127（全 395，ESUNITS +78）；OBJECT_ASSIGN 方向翻正
  （Set 方向文字修正、計數不變）；Tier B 猜測明標不計分。
- **B 簽名/Declare**：描述子掃描 v2（Variant/陣列/placeholder/
  槽 16）＋呼叫端標記嚴格升級（GT 0 例外），完整簽名證實
  94.73→96.36%；Declare 證實天花板再確認、含推定
  100→99.93%（衝突揭露）；Alias 格式未存再查證。
- **C IDE/WinLite/轉介**：匯出 256 支、strict 159 種、
  designer 對齊/LinkTopic 修正；**IDE 實開未測明標**。
  WinLite 新假設全否證，維持僅偵測。VB5/VB6 轉介＋
  VB4/.NET 區分、開啟網頁鈕。
- **D 表單九維度**：Form prop48 MDIChild、Data 類別碼、
  錨定救援等，等權證實 88.81→88.88%（保守 88.83% 並列）。
- **E 盲測**：新 21 支 v34 本體 91.11% desync 1 → 整合
  91.27% desync 0；unknown 148 集中 ADDER30/WINLABEL
  （VB3），family 5（VB2）。

## 競品對照（宣稱未實測，口徑不同明講）

領先：免費開源 MIT（競品 US$149 起）、繁中 GUI＋表單預覽、
416 支量化公開、AI 使用說明、證據分級明標。
做到：UPX/DOS/OPTLOADER/PKLite/Shrinker 解包、DLL/OCX、
散裝 .FRM、掃描/復原報告、VB5/VB6 辨識轉介（非整合）。
接近：完整簽名證實 96.36%（含推定 97.92% 分開計）、
VB1 真名 99.80%、Declare 含推定 99.93%（證實 46.32% 分開計）。
部分：IDE 可開（strict 1,892,499/1,892,527，實開未測）。
差距：敘述嚴格口徑 94.36%（416 支）vs 宣稱 98.1%
（分母口徑不同；可執行口徑 v33 量測 99.52% 並列，競品
分母未知不宣稱超越；VB2 99.42%/VB3 99.46%）。
不宣稱超越未實測數字。

## 仍未解

IDE 實開、完整簽名未完整 154 支、Declare Alias（格式未存）
與證實率天花板、WinLite token 文法、unknown 148/family 5
（新盲測）、Tier B 猜測身分、z-order 推定、字型預設、
VB2/VB3 真名不在 exe、Windows 真機 GUI 未測。
