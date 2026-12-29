# VB 解碼器第二十二輪研究 C：新盲測一批（21 支全新樣本）

日期：2026-12-29。工作目錄 `work_v22/c_blind/`。樣本與 runtime/VBX 只靜態分析、絕不執行；樣本不打包、不上傳；主程式未修改（修法只在 `patched/` 副本，patch 見下）。

## 結論先行

- 新找 VB1/VB2/VB3 各 7 支，共 21 支，遊戲 10／應用 5／工具 6，全部以 NE import（VBRUN100/200/300）驗證版本，exe SHA-256 不在既有盤點 369 個 hash 中（比只避開正式 126 支語料更嚴）。
- v21 本體盲測：restored 47,641/54,403 = 87.57%，desync 5/3,342 程序，表單預覽九維度等權 proven 47.90%、coverage 99.62%。
- 通用缺口主因：ComboBox 空 Text 序列化變體（36 串流）、新 VBX 類別屬性文法未登錄（Mh3dLabel/MhTimer/ToolButton/FXLabel/FXImage，parse_error 共 92 例）、VB2/VB3 token operand 長度模擬缺口（desync 5）。
- 副本修法後：desync 5→0，restored 51,146/57,216 = 89.39%（分子 +3,505），九維度等權 proven 47.90→48.73%、coverage 99.62→99.90%，座標 proven 96.92→99.73%，parse_error 92→7（皆單例）。
- patch：`work_v22/c_blind/vb_decoder_v22_blind.patch`（237 行，SHA-256 2a7269ee5446d7b4d516c955702c96605ebfb9b90cf5648867f08c40fd330441）；副本在 `work_v22/c_blind/patched/`。主檔 hash 未變：vb1_decoder.py df5470b0…36f7f9、vb1_gui.py c24145a7…1af6f。
- 回歸：主 31 支 code 層修前修後對照，restored 43,175/46,532 → 43,176/46,533（92.79% 不變，desync 0→0）；唯一差異 3DXWD +1/+1（0x1A8F operand 修正後多解一敘述），無退步。表單層主 31 對照 controls/geometry/caption/parse_error 全相同（3798/2822/2280/6）。

## 方法

比照第二十輪盲測：archive.org 真樣本、NE import 驗版本、來源 URL／zip 與 exe bytes+SHA-256 登記 `sources.json`；先以 v21 本體盲測（restored、desync、表單預覽九維度 metric v4，proven/inferred/unresolved 分開，近似不計 proven），再分類通用缺口、只在副本修通用問題並同口徑量化修前修後。既有盤點見 `existing_inventory.json`（369 個 exe/dll/vbx/ocx hash、139 個已用 archive ID，自歷輪 sources.json 與全目錄掃描）。VB1 單一應用項目稀少（VBRUN100 搜尋全新單品僅 2 支可用），其餘取自 archive ID `630-windows-3x-games` 合輯未用內層 zip 兩批試取 125 個（多數非 VB，逐支結果在 `candidates_630_a.json`／`candidates_630.json`），完整 URL 與內層路徑在 `sources.json`。

## 樣本清單（21 支）

| 樣本 | 版 | 類別 | Archive ID | 主 exe | exe bytes | NE import |
|---|---|---|---|---|---:|---|
| MixCase136 | VB1 | tool | win3_mixcs136 | MIXCASE.EXE | 57373 | VBRUN100 |
| IconChoice12 | VB1 | tool | win31_festival_ICOCHZ12 | ICO-CHZ.EXE | 47818 | VBRUN100 |
| FourPlay10 | VB1 | game | 630-windows-3x-games | 4PLAY.EXE | 36008 | VBRUN100 |
| Empire15 | VB1 | game | 630-windows-3x-games | EMPIRE.EXE | 158344 | VBRUN100 |
| GuessIt | VB1 | game | 630-windows-3x-games | GUESSIT!.EXE | 281315 | VBRUN100 |
| LifeWorks | VB1 | app | 630-windows-3x-games | LIFEWS.EXE | 51405 | VBRUN100 |
| WinHangman | VB1 | game | 630-windows-3x-games | WINHANG.EXE | 70544 | VBRUN100 |
| FoxFire13 | VB2 | game | FF13W102 | FF13.EXE | 108875 | VBRUN200 |
| BlackBox10 | VB2 | game | win3_b_box10 | BLACKBOX.EXE | 32034 | VBRUN200 |
| FootBall10 | VB2 | game | win3_footst10 | FOOTBALL.EXE | 182693 | VBRUN200 |
| GroceryManager202 | VB2 | app | GMW202_ZIP | GMW.EXE | 299338 | VBRUN200 |
| WinBond31a | VB2 | app | WBD31A_ZIP | WINBOND.EXE | 160295 | VBRUN200 |
| ViaPrint | VB2 | tool | VIAPRINT_ZIP | VIA.EXE | 363080 | VBRUN200 |
| PrintSwitch13 | VB2 | tool | PSW13_ZIP | PSWITCH.EXE | 33034 | VBRUN200 |
| Spades27 | VB3 | game | SPADES_201708 | SPADES.EXE | 457348 | VBRUN300 |
| CardsMore25 | VB3 | game | CARDSM25_ZIP | CARDS.EXE | 165647 | VBRUN300 |
| AcesUp09 | VB3 | game | win31_festival_SOLATR09 | ACESUP.EXE | 74027 | VBRUN300 |
| MathWiz210 | VB3 | app | KID210_ZIP | MATHWIZ.EXE | 24099 | VBRUN300 |
| GradeBook302 | VB3 | app | GB302_ZIP | GRADEBK.EXE | 469555 | VBRUN300 |
| Measures11 | VB3 | tool | MEASURES_ZIP | measures.exe | 199901 | VBRUN300 |
| TiffMaker12 | VB3 | tool | TIFFMK12_ZIP | TIFMAKER.EXE | 72772 | VBRUN300 |

排除候選（詳見 `sources.json` excluded_candidates）：QuickStudy30／WinWhatWhere20（僅 SETUP/WINSETUP，主程式未展開）、CreditCardPlus12（僅 SETUP 且無 VBRUN，非 VB）、GradeBook201（與入選 GradeBook302 同程式不同版）、630 合輯 CSHRTS37／ACC200／NEDWORLD／SWATM11（hash 已在既有盤點）及其餘試取非 VB／非 VB1。

## 盲測數字（v21 本體）

| 群組 | 樣本 | 程序 | desync | restored | 九維等權 proven% | coverage% |
|---|---:|---:|---:|---|---:|---:|
| VB1 | 7 | 388 | 0 | 5843/6770=86.31% | 50.90 | 100.00 |
| VB2 | 7 | 1330 | 1 | 18179/20291=89.59% | 47.96 | 99.92 |
| VB3 | 7 | 1624 | 4 | 23619/27342=86.38% | 46.30 | 99.34 |
| all | 21 | 3342 | 5 | 47641/54403=87.57% | 47.90 | 99.62 |
| game | 10 | 1187 | 1 | 17452/19846=87.94% | 48.56 | 99.05 |
| app | 5 | 1262 | 4 | 22414/25856=86.69% | 47.38 | 100.00 |
| tool | 6 | 893 | 0 | 7775/8701=89.36% | 46.81 | 99.87 |

九維度（分母、proven/inferred/unresolved、proven%）：

### VB1

| 維度 | 分母 | proven | inferred | unresolved | proven% |
|---|---:|---:|---:|---:|---:|
| 座標 | 521 | 521 | 0 | 0 | 100.00 |
| 尺寸 | 521 | 521 | 0 | 0 | 100.00 |
| Caption | 359 | 359 | 0 | 0 | 100.00 |
| 顏色 | 564 | 435 | 129 | 0 | 77.13 |
| 字型 | 377 | 0 | 377 | 0 | 0.00 |
| 邊框 | 471 | 0 | 471 | 0 | 0.00 |
| Z-order | 521 | 0 | 521 | 0 | 0.00 |
| 圖片模式 | 84 | 68 | 16 | 0 | 80.95 |
| 選單呈現 | 66 | 0 | 66 | 0 | 0.00 |

### VB2

| 維度 | 分母 | proven | inferred | unresolved | proven% |
|---|---:|---:|---:|---:|---:|
| 座標 | 857 | 842 | 14 | 1 | 98.25 |
| 尺寸 | 857 | 842 | 14 | 1 | 98.25 |
| Caption | 540 | 455 | 85 | 0 | 84.26 |
| 顏色 | 906 | 778 | 126 | 2 | 85.87 |
| 字型 | 743 | 0 | 743 | 0 | 0.00 |
| 邊框 | 749 | 0 | 748 | 1 | 0.00 |
| Z-order | 857 | 0 | 856 | 1 | 0.00 |
| 圖片模式 | 60 | 39 | 21 | 0 | 65.00 |
| 選單呈現 | 77 | 0 | 77 | 0 | 0.00 |

### VB3

| 維度 | 分母 | proven | inferred | unresolved | proven% |
|---|---:|---:|---:|---:|---:|
| 座標 | 1609 | 1532 | 58 | 19 | 95.21 |
| 尺寸 | 1609 | 1532 | 58 | 19 | 95.21 |
| Caption | 1147 | 1039 | 108 | 0 | 90.58 |
| 顏色 | 1711 | 1168 | 524 | 19 | 68.26 |
| 字型 | 1398 | 0 | 1398 | 0 | 0.00 |
| 邊框 | 1435 | 0 | 1416 | 19 | 0.00 |
| Z-order | 1609 | 0 | 1590 | 19 | 0.00 |
| 圖片模式 | 83 | 56 | 27 | 0 | 67.47 |
| 選單呈現 | 381 | 0 | 381 | 0 | 0.00 |

### all

| 維度 | 分母 | proven | inferred | unresolved | proven% |
|---|---:|---:|---:|---:|---:|
| 座標 | 2987 | 2895 | 72 | 20 | 96.92 |
| 尺寸 | 2987 | 2895 | 72 | 20 | 96.92 |
| Caption | 2046 | 1853 | 193 | 0 | 90.57 |
| 顏色 | 3181 | 2381 | 779 | 21 | 74.85 |
| 字型 | 2518 | 0 | 2518 | 0 | 0.00 |
| 邊框 | 2655 | 0 | 2635 | 20 | 0.00 |
| Z-order | 2987 | 0 | 2967 | 20 | 0.00 |
| 圖片模式 | 227 | 163 | 64 | 0 | 71.81 |
| 選單呈現 | 524 | 0 | 524 | 0 | 0.00 |

字型／邊框／Z-order／選單呈現 proven 0% 是既有 metric 設計（計 inferred 不計 proven）；coverage 接近 100% 表示多數已有推定呈現。

### 逐支數字（盲測）

| 樣本 | 版/類別 | 表單 | 視覺 | 選單 | 圖片 | VBX | 座標% | Caption% | 顏色% | 圖片% | restored | desync/程序 | 完成度% |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| MixCase136 | VB1/tool | 5 | 32 | 24 | 5 | 0 | 100.00 | 100.00 | 78.38 | 0.0 | 1039/1197=86.80% | 0/70 | 98.0 |
| IconChoice12 | VB1/tool | 3 | 78 | 10 | 25 | 0 | 100.00 | 100.00 | 95.06 | 92.0 | 320/388=82.47% | 0/40 | 97.4 |
| FourPlay10 | VB1/game | 3 | 53 | 3 | 1 | 26 | 100.00 | 100.00 | 100.00 | 0.0 | 122/139=87.77% | 0/15 | 98.2 |
| Empire15 | VB1/game | 7 | 161 | 0 | 7 | 0 | 100.00 | 100.00 | 65.48 | 71.43 | 3193/3708=86.11% | 0/148 | 97.9 |
| GuessIt | VB1/game | 11 | 95 | 14 | 38 | 0 | 100.00 | 100.00 | 66.04 | 97.37 | 295/356=82.87% | 0/41 | 97.4 |
| LifeWorks | VB1/app | 6 | 46 | 5 | 4 | 0 | 100.00 | 100.00 | 76.92 | 0.0 | 727/800=90.88% | 0/43 | 98.6 |
| WinHangman | VB1/game | 8 | 56 | 10 | 4 | 0 | 100.00 | 100.00 | 82.81 | 75.0 | 147/182=80.77% | 0/31 | 97.1 |
| FoxFire13 | VB2/game | 12 | 161 | 19 | 17 | 95 | 100.00 | 52.76 | 84.39 | 82.35 | 979/1038=94.32% | 0/93 | 98.9 |
| BlackBox10 | VB2/game | 4 | 51 | 18 | 5 | 0 | 100.00 | 96.88 | 81.82 | 80.0 | 478/511=93.54% | 0/36 | 99.0 |
| FootBall10 | VB2/game | 5 | 58 | 11 | 7 | 2 | 100.00 | 91.49 | 71.43 | 42.86 | 2773/3018=91.88% | 0/280 | 98.6 |
| GroceryManager202 | VB2/app | 2 | 23 | 5 | 8 | 8 | 78.26 | 86.67 | 68.00 | 12.5 | 6946/8072=86.05% | 1/433 | 95.3 |
| WinBond31a | VB2/app | 10 | 334 | 14 | 14 | 1 | 98.50 | 99.42 | 93.90 | 78.57 | 2530/2815=89.88% | 0/196 | 98.5 |
| ViaPrint | VB2/tool | 12 | 173 | 0 | 7 | 1 | 97.11 | 92.04 | 81.08 | 71.43 | 4086/4417=92.51% | 0/237 | 98.9 |
| PrintSwitch13 | VB2/tool | 4 | 57 | 10 | 2 | 3 | 100.00 | 76.47 | 85.25 | 50.0 | 387/420=92.14% | 0/55 | 98.8 |
| Spades27 | VB3/game | 10 | 312 | 51 | 7 | 0 | 98.40 | 79.23 | 87.58 | 85.71 | 5406/6546=82.58% | 1/264 | 94.1 |
| CardsMore25 | VB3/game | 3 | 31 | 0 | 3 | 1 | 100.00 | 70.00 | 88.24 | 66.67 | 3484/3730=93.40% | 0/232 | 98.4 |
| AcesUp09 | VB3/game | 8 | 74 | 19 | 2 | 24 | 68.92 | 58.33 | 58.54 | 0.0 | 575/618=93.04% | 0/47 | 97.8 |
| MathWiz210 | VB3/app | 6 | 45 | 35 | 2 | 0 | 100.00 | 85.71 | 80.39 | 50.0 | 325/343=94.75% | 0/36 | 99.2 |
| GradeBook302 | VB3/app | 47 | 537 | 97 | 13 | 1 | 93.85 | 98.73 | 74.49 | 76.92 | 11886/13826=85.97% | 3/554 | 95.2 |
| Measures11 | VB3/tool | 24 | 588 | 172 | 55 | 0 | 97.62 | 92.68 | 51.47 | 67.27 | 1605/1922=83.51% | 0/468 | 96.5 |
| TiffMaker12 | VB3/tool | 4 | 22 | 7 | 1 | 3 | 90.91 | 100.00 | 65.38 | 0.0 | 338/357=94.68% | 0/23 | 99.2 |

## 缺口分類

1. **ComboBox 空 Text 序列化變體（最大宗，36 串流）**：prop11 後無長度字節、直接接 font(0x0C，Measures/ViaPrint 16 例，誤讀為長度 12 字串後 prop105 未知）或 TabIndex(0x12) 後接 Tag/ff 尾段（GradeBook/Spades/WinBond/TiffMaker 20 例，str-overrun/trunc）。既有 v15 特殊案例只涵蓋 VB1「0b 12 u16 串流結束」。
2. **新 VBX 屬性文法未登錄**：Mh3dLabel 10、ToolButton 5、MhTimer 5、FXLabel 4、FXImage 2 例 parse_error，幾何因此多計 inferred/unresolved（AcesUp09 座標 proven 僅 68.92%、GroceryManager202 78.26%）。
3. **標準類別屬性缺口**：Drive/Dir/File prop8（WinBond 三類同型）、Dir/Drive prop26 與 File prop33 Tag="OLD"、File prop23 font（Spades）、CheckBox prop25（ViaPrint）。
4. **token operand 長度／desync**：VB3 GradeBook302 3、Spades27 1；VB2 GroceryManager202 1；VB1 0。根因見修法。
5. **顏色推定**：inferred 779 例多為近似配色/預設繪製推定（Measures 顏色 proven 51.47%、Empire/GuessIt 約 66%），本輪未動。
6. **偽 Basic 長尾**：partial 主因 unknown/未解、LODS_OP_GUESS 367、Str$ expr_operand_lost 283、堆疊殘留等 Tier B；本輪未動，避免灌分。

## 修法（只在副本）

屬性文法（`_fp_*` 共用段，decoder/gui 同步插入相同文字；證據分級：MODEL pprops 序號 + 整鏈走到 ff 尾段 = 證實寬度，FX 類無 MODEL 僅整鏈判讀 = 推定寬度，語意未定名者只定寬度）：

- ComboBox 空 Text 一般化：prop11 後接 0x0C/0x12 且後段整鏈可循序走完（試解析守衛）才判空字串。盤點主31+盲21 ComboBox 串流：真 Text 長度 12/18 零例，空 Text 後接 0x0C/0x12 共 47 例。
- 新 VBX（樣本附帶 VBX 之 MODEL 靜態解析，見 `vbx_models.json`）：Mh3dLabel（geom15、caption3、font9、TabIndex18、顏色 2/27/29/32/33/34 等）、MhTimer（Interval3=i32、Enabled2、geom6）、ToolButton（geom3、Picture17、HintMessage24、CustomCount18/CustomButton19=u16）。FXLabel（geom3、font10、caption20 及尾段型別鏈）、FXImage（geom3、Picture15 及尾段型別鏈）為整鏈判讀。
- caption 槽新增 Mh3dLabel=3、FXLabel=20；EV 槽新增 Mh3dLabel(6,21)、MhTimer(2,None)、ToolButton(7,8)（MODEL 證據）。註：metric v4 CAPTION_BEARING 未含此二類，caption 維度數字不變，整合時若升 metric 須重跑基線。
- 標準類別：Drive/Dir/File prop8=u8、Dir/Drive prop26=str、File prop23=font、File prop33=str、CheckBox prop25=u8。
- 未採單例：CommonDialog20/21、PictureBox96、Rotext、Mh3dMenu、MhIntInput、Grid48、ImageMan（雖多有 MODEL/整鏈線索，依慣例不以單例入表，留待下批盲測或跨語料驗證）。

token operand override（只在 decoder）：

- VB3 0x1A8F=4：FOR_LONG_SETUP handler lodsw 後尾 `mov si,es:[si]` 消費分支目標字（同 v20 0x1CBE 型態）；Spades27/GradeBook302 desync 3→0。
- VB3 0x6881=4：v20 未觀察之 ARG_FRAME_B 家族成員（mov dx,68ac/mov cx,5/jmp 684b 共通段，同 6845）；0x6934=2：mov cx,5 家族（同 6926，長度 4 亦重同步，採家族判讀 2，明標未證）。GradeBook302 剩餘 desync 1→0。
- VB2 0x0CBD=4：handler lodsw 後 xchg si,ax+dispatch，第二字語意未解；GroceryManager202 desync 1→0。
- 上述語意身分未定案者標 GUESS Tier B，不計 restored，避免灌分。

## 修前修後量化（同 21 支、同 metric v4）

| 群組 | desync | restored 修前 | restored 修後 | 等權 proven% | coverage% |
|---|---:|---|---|---|---|
| VB1 | 0→0 | 5843/6770=86.31% | 5843/6770=86.31% | 50.90→50.90 | 100.00→100.00 |
| VB2 | 1→0 | 18179/20291=89.59% | 18885/20755=90.99% | 47.96→48.36 | 99.92→99.92 |
| VB3 | 4→0 | 23619/27342=86.38% | 26418/29691=88.98% | 46.30→47.64 | 99.34→99.86 |
| all | 5→0 | 47641/54403=87.57% | 51146/57216=89.39% | 47.90→48.73 | 99.62→99.90 |

九維度變化（全批）：座標／尺寸 proven 2,895→2,979（96.92→99.73%，unresolved 20→5）、顏色 2,381→2,440（74.85→76.71%）、邊框／Z-order unresolved 20→5；Caption、字型、圖片模式、選單呈現不變。parse_error 92→7 例（`probe_defects.json`→`probe_defects_after.json`，剩皆單例）。

受影響樣本：GradeBook302 desync 3→0、restored 11,886/13,826→14,050/15,731、座標 93.85→99.81%；Spades27 1→0、5,406/6,546→6,038/6,989；GroceryManager202 1→0、6,946/8,072→7,652/8,536、座標 78.26→100.00%；AcesUp09 座標 68.92→95.95%（Mh3dLabel/FX 幾何錨定）；Measures11 座標 97.62→100.00%（ComboBox 空 Text）；WinBond31a 98.50→99.70%、ViaPrint 97.11→98.84%、TiffMaker12 90.91→95.45%。

回歸：主 31 支 code 層（`regress_main31_before.json`→`regress_main31_after.json`）restored 43,175/46,532=92.79% → 43,176/46,533=92.79%，desync 0→0，唯一差異 3DXWD +1 restored/+1 敘述，無退步。表單層主 31 對照 controls 3798、geometry 2822、caption 2280、parse_error 6，修前修後全相同。未跑完整 126 支回歸，整合前建議補跑（尤其 ComboBox 空 Text 守衛與 0x1A8F/0x0CBD override 在既有語料的出現）。

## 未解／未採

- 單例 VBX/屬性（CommonDialog、Rotext、Mh3dMenu、MhIntInput、ImageMan、Grid48、PictureBox96、Form114/143 頭段）未入表，parse_error 剩 7 例。
- FXLabel/FXImage 型別鏈無 MODEL 佐證，寬度為整鏈判讀推定；語意未定名。
- 0x6934 operand 2 vs 4、0x0CBD 第二字語意、ARG_FRAME 家族身分皆未定案，已明標 GUESS／不命名。
- 顏色近似配色、字型族替代、邊框語意、Z-order、選單呈現、表單圖示 fit、預設 caption 等 inferred 層未動。
- FoxFire13 Caption proven 52.76%（SS 類 caption 缺席推定為主）未查新槽。

## 產出檔案

- `sources.json`：21 支來源 URL、zip/exe bytes+SHA-256、NE import、排除候選。
- `quantify.json`／`quantify_after.json`／`compare_quantify.json`：修前修後量化。
- `probe_defects.json`／`probe_defects_after.json`：缺口探針。
- `solve_props_v22.py`／`proposed_props.json`、`dump_blocked.py`／`dump_blocked.txt`、`trial_props.py`：屬性求解與位元組判讀。
- `vbx_models.json`：樣本附帶 VBX 之 MODEL pprops 解析。
- `fetch_candidates.py`、`candidates.json`、`candidates_630_a.json`、`candidates_630.json`、`make_sources.py`、`existing_inventory.json`：選樣與避重盤點。
- `apply_patch_v22.py`、`patched/vb1_decoder.py`、`patched/vb1_gui.py`：副本與套用腳本。
- `vb_decoder_v22_blind.patch`：對主檔的 patch（未套用主檔）。
- `regress_main31_before.json`／`regress_main31_after.json`：主 31 回歸對照。
- 樣本在 `samples/`，只供本地盲測，不打包、不上傳。
