# 第三十一輪 D 路報告（表單九維度）

## 結論

- 九維度新鏡像等權證實率 **88.00%**（修前 87.79%，+0.21 個百分點）；
  pooled **67,852/77,452 = 87.61%**（修前 67,698/77,452 = 87.41%，
  證實 +154）。
- 保守口徑（`MIRROR=v30conservative`，排除本輪新子帶與新證實）
  **87.79%**、pooled 67,698/77,452，逐數重現修前。兩口徑並列不擇高。
- 分母不變：92 支、760 表單、14,080 實例、visual 11,412、
  menus 2,532、pictures 1,327；收集 errors 0。
- 重疊對 2,057（不變）、文字溢出 276/5,527 = 4.99%（不變，
  同模型修前修後）；主體為設計疊放/裁切，不以模型調整壓低。
- 主程式未改（根目錄 SHA-256 與 backup 相同）、未打包、未上傳；
  樣本/runtime/VBX 只靜態分析，絕未執行。Windows 真機未測。

## 逐維度對照（修前 → 修後新鏡像；保守口徑 = 修前）

| 維度 | 分母 | 修前證實 | 修後證實 | 增量 | 修後推定/未解 |
|---|---|---|---|---|---|
| 座標 | 11,412 | 11,365（99.59%） | 11,368（99.61%） | +3 | 34 / 10 |
| 大小 | 11,412 | 11,365（99.59%） | 11,368（99.61%） | +3 | 34 / 10 |
| caption | 7,497 | 7,496（99.99%） | 7,496（99.99%） | 0 | 1 / 0 |
| 顏色 | 12,172 | 10,729（88.14%） | 10,805（88.77%） | +76 | 1,356 / 11 |
| 字型 | 9,116 | 4,463（48.96%） | 4,499（49.35%） | +36 | 4,616 / 1 |
| 邊框 | 10,572 | 10,508（99.39%） | 10,524（99.55%） | +16 | 38 / 10 |
| z-order | 11,412 | 8,141（71.34%） | 8,151（71.42%） | +10 | 3,251 / 10 |
| picture | 1,327 | 1,107（83.42%） | 1,113（83.87%） | +6 | 213 / 1 |
| menu | 2,532 | 2,524（99.68%） | 2,528（99.84%） | +4 | 4 / 0 |

增量合計 +154（pooled 口徑）。

## 本輪修正（證據與普查）

1. **SSRibbon AutoSize 漏讀（picture +6，真缺陷）**：tail parser
   舊版遇 Tag(0x0D str)/Value(0x0E)/GroupAllowAllUp(0x10) 即 break，
   且 PictureDnChange(0x13) 誤當 picture payload 截斷；補齊後
   TicTacDrop GridButton×3（AutoSize=2）、FontMonster
   Invent/Chart/SampleButton（AutoSize=0）讀出已存值。MODEL 序號
   +型別表（19 u8、語料值 0/1、71/71 parse 走完）為證據。
2. **ComboBox Text 缺存分級（字型 +36）**：Style=2 已存空 Text 98、
   缺存 2；Style 缺存（預設 0）已存空 0、缺存 38、Text=名照存 25；
   Style=1 已存空 0、缺存 1。非 Style2 者同 TextBox 空省略序列化，
   判空預設證實，入既有 `font_no_glyphs_text_empty_proven`；
   Style=2 缺存 2 例維持推定。
3. **選單 caption 缺存（menu +4）**：新子帶
   `menu_dropdown_caption_absent_empty_proven`。已存空 caption
   0 例；缺存且串流走完 4 例（SimpleLauncher L1–L4，空白+
   Ctrl+F2..F5，截圖可見）；缺存未走完 4 例（bogusmenu 等）
   維持推定。門檻：level≥1、unknown_tail 空、狀態欄全證實。
4. **未知 prop 型別補齊（座標/大小各 +3，連帶 not_drawn 證實）**：
   VScrollBar 19 Tag str（IconWorks Scrl_Zoom）、MMControl 19
   PlayVisible u8（WavSorter×2），文法走完、幾何錨定同意。
   TextBox 42 DataField 內容非文字串（11 bytes 含零/指標形），
   型別未證，**不加型別表**，維持推定。
5. **顏色槽補齊與新子帶（顏色 +76）**：
   - `color_fixed_chrome_system_proven` +49：H/VScrollBar 無顏色
     屬性（runtime propmap 無 Back/ForeColor 槽、標準 Scrollbar
     視窗類別字串證實），系統固定色；exact shade 為系統色近似，
     同儲存系統色對映口徑，保守口徑排除。
   - `color_no_color_property_fixed_proven` +8：PictureClip/
     MhInvisible MODEL 無 Back/ForeColor 槽、文法走完。
   - MODEL 顏色槽：Mh3dButn/MhCommand Back3/Fore26、StatusBar
     Back2、MhState Back14、Gauge Back12/Fore13（已存值計證實；
     按鈕類底色預設可能被按鈕面覆寫，只列 ForeColor 預設證實，
     同 SSCommand 保留）。連同文法走完連帶，餘 +19。
6. **邊框新子帶（邊框 +16）**：
   - `border_bevel_colors_stored_proven` +12：Mh3dButn
     Light44/OuterFill45/Shadow46、MhThreed Shadow21/Light22/
     OuterFill23 已存色證實，GUI 改照值繪斜邊/底（舊版一律
     白/灰近似、忽略已存色；LabStats 工具列截圖）。
   - MhInvisible 入無邊框 MODEL 表 +1；文法走完連帶 +3。
7. **z 繪製子集擴充（z +10）**：新子帶
   `overlap_painted_subset_disjoint_v31_z_irrelevant` +7（Image
   crop 繪製子集不交、透明 Label 單行已存小字型字形帶下方不交，
   任一欄推定即不入帶）+ 文法走完 not_drawn 連帶 +3。

## 刻意不灌分（查證後維持推定）

- 字型缺存預設（有字 4,616 推定）：runtime 描述子無 font default
  dword；資料段 LOGFONT `System` 樣板用途未證（height=0）；
  form 字型繼承未證。不晉級。
- CommandButton BackColor 缺存 1,293：描述子預設 COLOR_WINDOW 與
  按鈕面灰覆寫語意未靜態證實；GUI 不改一律灰。
- Form icon fit 213：Win3.1 標題圖示縮放無靜態證據。
- z 一般重疊 3,251：無顯式 z 欄，記錄序推定；Frame 內部不交
  不計（視窗區域裁切，v30 定案維持）。
- 座標長尾 34：純掃描 VBX、ClfFld/TxtWnd prop2、MhInvisible
  錨定不一致、ComboBox str-overrun、Mh3dButn prop0 尾段、
  TextBox42 DataField 型別未證。
- Menu 推定剩 4（unknown_tail 假選單）、caption 推定 1。

## 驗證

- 合成測試 `synthetic_v31.py`：22 PASS / 0 FAIL（含排除例：
  Style=2 不入帶、menu unknown_tail 不入帶、Label 多行/字形帶
  相交不入 z 帶、parse 未走完不入顏色帶、bevel 缺色不入帶）。
- 回歸（pkg_after 副本）：test_decoder 254 PASS、test_gui
  （Xvfb）86 PASS、test_samples 215 PASS，FAIL 0（同 v30 整合數）。
- `apply_patch_v31d.py` 套用到 backup 副本與 pkg_after
  byte-identical（cmp 驗證）。
- 截圖（Xvfb，非 Windows 真機，逐張分開）：`shots/labstats_mainmenu.png`
  （Mh3dButn 工具列照已存色繪斜邊）、
  `shots/simplelauncher_slmform.png`（選單下拉空白列+Ctrl+F2..F5）。
  預覽標頭仍顯示 v30，版號由整合輪更新。
- decoder/GUI 共用段同步修改；GUI 專屬僅 Mh3dButn 斜邊繪製。

## 產出

- `patch_decoder.diff`（377 行，相對 `work_v31/backup_v30_decoder.py`）
- `patch_gui.diff`（411 行，相對 `work_v31/backup_v30_gui.py`）
- `apply_patch_v31d.py`、`measure_v31.py`（含 v30 保守鏡像）、
  `collect_v31.py`、`synthetic_v31.py`、`overflow_v31.py`、
  `analyze_v31.py`、`screenshot_v31.py`、rows/measure logs、shots/

## 未解

字型預設、CommandButton 底色、form icon、z 一般重疊、座標長尾
（見上）；Windows 真機 GUI 未測、IDE 實開未測（整合輪事項）。
