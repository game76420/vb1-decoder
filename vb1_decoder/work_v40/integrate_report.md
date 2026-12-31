# VB 解碼器第四十輪整合報告（繼續加強）

日期：2026-12-31。六路研究（a_vb4basic、b_vb4names、c_tail、
d_sigide、e_form、f_blind）patch 依序 C→D→E→F→B 套入，A 路
原代理中斷後由接手代理與 B 手動合併（merged/ 兩檔取代）。
版號 v40，標題「VB1–VB4 16-bit 萬用解碼器 v40（第四十輪）」。
備份 backup_v39_decoder.py/gui.py。樣本/runtime/VBX 只靜態
分析、未執行、未打包、未上傳（個人整合包含 VBRUN100/200/300
＋VB40016.DLL 只本地交付）。競品只學公開宣稱，未拆核心、未找
破解，不宣稱超越未實測。Windows 真機本輪不做，請張書維跑輕量
包確認標題 v40。

## 量化（整合後 quant_v40，509 支 errors 0）

| 組 | v39 | v40 |
|---|---|---|
| 同 494 支 | 713,647/753,844＝94.67%，desync 0 | **713,733/753,844＝94.68%**（+86），desync **0** |
| 同 479 支 | 699,939/739,927＝94.60% | **699,979/739,927＝94.60%**（+40），desync 0 |
| 全 509 支 | — | **752,597/795,149＝94.65%**，desync 0 |
| 主 31 VB2/VB3 | 99.88% / 100.00% | **99.88% / 100.00%** |
| 新盲測 15 支 VB1–3 | 93.97%（v39 本體） | **94.09%**（38,864/41,305），desync 0 |
| 分版（全 509） | VB1 81.15/VB2 99.83/VB3 99.84（494） | VB1 **81.19**/VB2 **99.84**/VB3 **99.33**（WINGEN 一支佔 VB3 新盲測分母大半，call_indirect 1,133） |
| unknown/family | 0/44（全 494） | **0/0**（全 494）；全 509 unknown 9/family 40（新盲測） |

VB4 16-bit（另列分母，不混入敘述口徑）：
舊 11 支 thunk resolved **600/604**（unresolved 4 為 T 變體
明標）、desync 0；語意證實/推定/未知 **49,611/601/227**
（v39 36,086/10,106/560）；偽 Basic restored
**949/1,232＝77.0%**（BOS 嚴口徑；v39 129/1,041，分母因
多解 11 支變大）；結構化 If 770/Else 130/Do 4/For 5/
Select 22，retained GoTo 346；描述子證實/推定/歧義
835/9/9、事件綁定 444/446 且命名證實 446/446、程序簽名
thunk 600/604、call_far 未解 0。wrapper 程序另列 restored
1,566/2,294。新盲測 VB4 6 支 thunk 128/131、token 8,815
全 proven、desync 0、restored 113/179（63.1%）、表單含
零控制項表單修復（F N1）。VB4 總計 23 支另列。

簽名/Declare（D 路同分母）：完整簽名證實維持
**4,188/4,228＝99.05%**（無新證據不灌分）、含推定
99.31→**99.79%**（推定層剩 9）；Declare 證實 46.32%
（天花板）、含轉移推定 **100%**。表單九維度（E 路 92 支
同分母）：等權證實 **89.01%**（pooled +2，保守 88.99%
並列）；VB4 預覽九維度證實 52.02%/覆蓋 99.39%（11 支
另列，顏色/邊框 pid 語意計推定）。匯出（D 路分批合併
明標）：355 支 strict **2,757,881/2,757,910**，TabIndex
失敗 25 全證實原版值；**IDE 實開未測**。WinLite 維持
僅偵測（新家族全否證）。

測試：test_decoder ALL PASS、test_samples ALL PASS、
test_gui Xvfb 86 PASS。截圖 180–187（Xvfb 非真機，逐張
分開，185 QUOTEDAY/186 MCI 為 VB4 偽 Basic 結構化實解），
Windows 真機未測。

## 六路成果

- **A VB4 偽 Basic＋結構化**：語意表 202→284 token（證實
  69→250）、結構化 If/Else/Do/For/Select 只轉可證等價者；
  與 B 合併裁決見 a_vb4basic/report.md；arg_bytes 否決條件
  移除回 BOS 口徑（診斷 mismatch 435）。
- **B VB4 真名/簽名**：NE reloc chain 定 segment、描述子
  link chain、事件命名 446/446、簽名 600/604、call 身分
  未解 0、embedded RTC 名表 185。
- **C 敘述長尾**：family 44→0、GUESS 定案 44 條（剩
  LODS_OP 3/RECORD_ELEM_LOAD 2/VARIANT_COMPARE 1 Tier B）；
  全 494 +86、逐支退步 0。
- **D 簽名/IDE**：推定層 +20（剩 9）、TabIndex 22/22 證實
  原版值、匯出覆蓋 298→355 支；WinLite 全否證。
- **E 表單**：九維度證實 +2 誠實小步；VB4 預覽 caption/
  顏色/邊框/字型接通（推定分級明標）。
- **F 盲測**：新 21 支（VB1×4/VB2×5/VB3×6/VB4×6，新來源
  CICA CD/書籍 CD，VB4 書籍範例多樣性明標）；v39 本體
  VB1–3 93.97%、desync 0；N1 零控制項表單修復併入。

## 競品對照（宣稱未實測，口徑不同明講）

領先：免費開源 MIT（競品 US$149 起）、繁中 GUI＋表單預覽、
509 支量化公開（VB4 另列 23 支）、AI 使用說明、證據分級。
做到：UPX/DOS/OPTLOADER/PKLite/Shrinker 解包、DLL/OCX、
散裝 .FRM、掃描/復原報告、VB5/VB6 辨識轉介（非整合）。
接近：VB4 16-bit（thunk 600/604、偽 Basic 77.0% 嚴口徑、
事件命名 446/446、簽名 600/604；member 真名未解）；
完整簽名證實 99.05%（含推定 99.79%）、VB1 真名 99.80%、
Declare 含推定 100%。部分：IDE 可開（strict
2,757,881/2,757,910 分批合併，實開未測）。差距：敘述嚴格
口徑 94.65%（509 支）vs 宣稱 98.1%（分母口徑不同；
可執行口徑 v33 量測 99.52% 並列，不宣稱超越；VB2
99.84%/VB3 99.33%）。不宣稱超越未實測數字。

## 仍未解

VB4 member 真名（IID+vtable 身分）、T 變體 4 支、語意推定
601＋未知 227、retained GoTo 346、arg_bytes 填充模型、
屬性未命名 613；新盲測 unknown 9/family 40、WINGEN
call_indirect 1,133、DW8000 parse_error 6；IDE 實開、
完整簽名證實未完整 40（推定剩 9）、Declare Alias 與
天花板、WinLite 文法、z-order 推定、VB2/VB3 真名不在
exe、Windows 真機 GUI 未測。
