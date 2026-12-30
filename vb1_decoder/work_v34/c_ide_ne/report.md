# VB 解碼器第三十四輪 C 路：IDE 可開證據 / WinLite / VB5-VB6 轉介

工作目錄 `work_v34/c_ide_ne/`。主程式未改（vb1_decoder.py
SHA-256 `0e23540f…b985`、vb1_gui.py `ef961aa9…eca`，開工基線）；
修正只在副本與 patch：`patch_decoder.diff`（解碼器段）、
`patch_gui.diff`（GUI 段，分開標明）。樣本/runtime 只靜態
分析、絕不執行（含不模擬 loader）；不打包、不上傳；patch
不含樣本二進位。競品只學公開宣稱。

**IDE 實開未測**：本機無 VB3/VB6 IDE。本輪只做真 designer
檔逐欄對照 + 公開規格 + 往返/strict 擴大檢查，**不得宣稱
IDE 可開已證實**。

## 結論

1. **匯出驗證擴大 214→235 支**（補 v33 盲測 21 支），strict
   150→**157 種**（全觸發）、往返 87→**92 種**：strict
   **1,464,706/1,464,727**（失敗 21＝原版 TabIndex 同容器
   重複 20 + DISKERS 同名無 Index 1，保留不假修）、往返
   **230,251/230,271**（失敗 TabIndex 20；見 §1.3）。
2. **實質修正四項**：
   - 設計屬性**字母序排序**（真 designer FRM 13 檔 220 區塊
     全字母序證據；舊匯出沿串流序）+ FRX 記錄依參照出現序
     重排、offset 改寫（單調遞增，記錄內容不變）。
   - VBX 數字前綴 cohort 去假影：PLANNER
     `7CMDIALOG/7MHGCMB/7MHGTXT/7SBCHOOK`、HotButton
     `7MHVIEW` 全數還原（strict 失敗 19 中可修的 1 項
     `7CMDIALOG.VBX` 非 8.3 已修）；CommonDialog→
     CMDIALOG.VBX 對映補齊（真 MAK FCCTST.MAK 證據）。
   - `parse_exported_project`/strict checker `splitlines()`
     假行界根因修正：latin1 byte 0x85（NEL）被 Python 當
     行界截斷字串字面值（ENCRYP 往返假失敗 1 項），改
     `split("\n")`。
   - VB5/VB6 轉介體驗：delay-load import 辨識、無 .DLL
     後綴 import 正規化、文字 FRM VERSION 5.00 與 .vbp
     專案檔轉介（版本未區分明示）、`referral_url` 結構
     欄位、GUI 精確版本顯示 + 複製網址按鈕、VB4 明示
     未支援且不假轉介。
3. **WinLite 仍僅偵測**，新假設全否證（flag-byte LZSS
   88 組×2 segment、LZ4/Snappy/LZNT1、LZMA filter 鏈）；
   **統計校正**：v33 order-1 條件熵未扣估計偏差，洗牌
   基線對照後 seg2 與洗牌無異（5.650 vs 5.664 bit/B），
   「非加密」推定對 seg2 **撤回**；seg3 顯著低於洗牌
   （4.052 vs 4.662）+ 尾段週期重複，序列結構證實維持。
   blocker 文字已同步修正。

## 1. IDE 匯出證據

### 1.1 真 designer 檔逐欄對照（本輪新增證據面）

語料 loose 文字專案檔（`groundtruth_v34.py`）：13 檔
VERSION 2.00 FRM + 10 檔 MAK（BIMPZIP/DPMCSORD 範例/
FSTEST/NIFTODEM/FCCTST/WALLPEEP/PWBROWSE）。

| 欄位慣例 | 真檔證據 | 匯出對照 |
|---|---|---|
| 設計屬性字母序 | 220/220 區塊 | 本輪改字母序（舊約 4%） |
| 布林值 -1/0（預設省略） | AutoSize -1×28、Enabled 0×8 等全 -1/0 | 一致（strict 擴 Stretch/Sorted/WindowList/NegotiatePosition） |
| 顏色 `&H…&` | 39/39 帶 & | 一致 |
| FRX 參照不加引號、offset 大寫 4 位 | 9/9（VB3 形） | 一致 |
| CRLF | 23/23 | 一致 |
| Attribute/Object 行 | VB3 真檔皆無 | VB3 匯出無、VB6 匯出有（目標差異） |
| MAK Title/ExeName/IconForm 引號、ProjWin 裸值 | 9/9、7/7 引號 | 一致（新 strict mak_meta_quoted） |
| MAK VBX 行可為全路徑 | FSSOCKET.VBX 全路徑 2 例 | 匯出裸檔名（IDE 搜尋路徑推定，未實測） |
| CMDIALOG.VBX 為真檔名 | FCCTST.MAK | 對映補齊 + 前綴還原 |
| TabIndex 同表單唯一 | 13 表單 188 個無重複 | 匯出重複者為原版二進位值，保留明列 |

公開規格（fileformats.org VB6 forms/projects，v33 已查證）
本輪新增對照：Font 七欄序 Name/Size/Charset/Weight/
Underline/Italic/Strikethrough（稽核 1,148/1,148）、
VBP 設計器數值欄不加引號（每欄 71/71）、設計段 Index
整數、VB 字串字面值不得跨行（80,857 行稽核全閉合）。

已知偏差（不假修、明列）：屬性對齊填充（真檔
`Icon            =   SPLASH.FRX:0000`，匯出無填充，格式層
非必要推定）；VB6 表單 Client* 幾何語意（v33 明列）；
List 空記錄 2B/4B 規格不一致（v33 明列）。

### 1.2 strict 擴項 150→157 種、往返擴項

strict 新增 7 種：`frm_design_props_alpha`（每區塊）、
`frm_font_field_order`、`frx_offset_monotonic`（每 FRM）、
`code_string_literals_closed`（每 FRM/BAS 1 項，避免逐行
灌分母）、`mak_meta_quoted`、`vbp_field_value_format`、
`frm_index_integer`；`frm_boolean_value` 擴 4 屬性。
往返（parse_exported_project）新增 5 種：
`frm_design_props_alpha`、`frm_font_field_order`、
`frx_offset_monotonic`、`frm_attribute_boolean_values`、
`code_string_literals_closed`。負例測試證明新檢查會抓
（`test_ide_v34.py`）。

### 1.3 量化（235 支 = v33 的 214 + v33 盲測 21）

| 指標 | v33（214 支，C 副本基線） | v34 舊214子集（整合基線） | v34（235 支） |
|---|---|---|---|
| 樣本 | VB1 71/VB2 71/VB3 72 | 同左 | VB1 78/VB2 78/VB3 79 |
| parsed props | 144,021 | 152,841 | 161,068 |
| exported named/comment/lost | 136,291/7,731/0 | 144,610/8,232/0 | 152,389/8,680/0 |
| named ratio / name-known | 0.9463/0.9592 | 0.9461/0.9596 | 0.9461/0.9592 |
| pictures | 3,239 | 3,427 | 3,673 |
| 往返 | 174,255/174,274（87 種） | 217,789/217,807（92 種） | **230,251/230,271（92 種）** |
| strict | 1,271,123/1,271,142（150 種） | 1,390,822/1,390,841（157 種） | **1,464,706/1,464,727（157 種全觸發）** |
| strict 失敗 | 19（TabIndex 18 + 8.3 檔名 1） | 19（TabIndex 18 + 同名無 Index 1） | 21（TabIndex 20 + 同名無 Index 1） |

注意：舊214子集分母大幅增加（parsed +8,820、strict
分母 +119,699）主因 v34 基線為 v33 四路整合後主程式
（B 路 0x80 表單型回收使 DISKERS 等表單數增加），非本輪
檢查擴項灌分；v33-C 匯出為整合前副本。DISKERS
`dup_name_has_index` 1 項（Progres2.FRM 表單 Progress 與
Label Progress 同名無 Index）即整合基線新回收表單帶入之
原版同名，保留明列。新盲測 21 支：strict
73,884/73,886（152 種觸發，失敗 TabIndex 2）、往返
12,462/12,464（SCHNEEM 字串串接檢查器假陽性修正後；
驗證 json 原始 12,461，修正後單支重驗 rt 1.0）。
errors 全空、lost 0。

strict 失敗 19 歸屬結論：TabIndex 同容器重複 18 項為
原版二進位值（真 designer 檔無此現象，IDE 載入容忍度
無證據，保留不改值）；`7CMDIALOG.VBX` 1 項為清單掃描
前綴假影，已修（cohort 證據：同清單 THREED/MCI 已證
去前綴、stem>8 在 8.3 不可能、真 MAK CMDIALOG.VBX）。
ENCRYP 往返 string 格式 1 項為檢查器 splitlines 假行界，
已修（rt 1.0）；PLANNER strict 1.0、MAK 五支 VBX 全還原
（CMDIALOG/THREED/MHGCMB/MHGTXT/SBCHOOK），HotButton
MHVIEW.VBX 還原。

## 2. WinLite 再攻（新假設檢驗 + 統計校正）

真樣本 WINLITE.EXE 靜態（`winlite_probe_v34.py`、
`winlite_stats_v34.py`）：seg2 14,837B→24,128（1.626×）、
seg3 6,104B→52,668（8.628×）。

1. **flag-byte LZSS 否證**：88 組×2 segment（flag bit 序 ×
   literal bit × offset 10–14 bit × minlen 2/3 × bias 0/1
   + Okumura 經典 ring 形 fill 0/空白），exact=0；seg2 無
   全消耗候選、seg3 全消耗最佳長度誤差 30,502。
2. **LZ4 block / Snappy block / LZNT1 否證**：offset 0–16
   全數 exact=0。**LZMA2/BCJ+ LZMA1/delta+LZMA2 filter
   鏈** offset 0–8 無 >64B 輸出。brotli 模組存在但年代
   不符未測、zstandard 未安裝跳過（明列）。
3. **統計校正（撤回部分 v33 推定）**：in-sample order-1
   條件熵在 256×256 聯合分布、樣本 6–15k 下估計偏差
   約 3 bit，v33「5.65/4.05 遠低於隨機」未扣偏差。
   同 byte 直方圖洗牌基線（5 次平均）：seg1 2.644 vs
   3.942（明文結構）、**seg2 5.650 vs 5.664（無異，
   byte 對序列結構無證據）**、seg3 4.052 vs 4.662
   （真結構，delta 0.610 bit/B）。lag MI 同樣 seg2 與
   洗牌無異、seg3 顯著高於洗牌。結論修正：seg2 與
   加密或高熵壓縮（Huffman 類）皆一致、不可區分；
   seg3 非純加密（週期 token 重複 + 序列結構）。
   `winlite_layout` blocker 文字已同步。

**僅偵測維持，不宣稱解包。** 卡點不變：唯一真樣本、
loader 在 Armor 加密區、plain WinLite 無公開樣本。

## 3. VB5/VB6 辨識與轉介體驗

- 解碼器：`referral_url` 結構欄位（scan/PE 報告）；
  `_vb_runtime_version` 正規化（去路徑/去 .DLL 後綴/
  大小寫）；`_scan_pe` 新增 delay-load import 目錄解析
  （ImgDelayDescr，RVA/VA 兩形）；文字 FRM VERSION 5.00
  與 .vbp 專案檔轉介（VB5/VB6 同格式、版本未區分明示，
  vb_version 不假定）；VB4 scan 明示未支援且 VB6 反編譯
  器支援與否未驗證、不轉介。
- GUI：`vb56_scan_for_path` 回 (版本, 文字, 網址)，
  狀態列與錯誤訊息顯示精確版本（VB5/VB6 未區分時明示）；
  狀態列新增「複製 VB6 反編譯器網址」按鈕（無轉介停用，
  複製到剪貼簿）；VB4 專屬訊息。
- 邊界不變：僅文字轉介與網址，不整合 VB6 反編譯器核心、
  不複製其程式碼。

## 測試

- `test_ide_v34.py` **154 PASS / 0 FAIL**（v33 的 133 +
  v34 新增 21：字母序/FRX remap/0x85/轉介/delay-import/
  strict 負例）。
- 既有 `test_decoder.py` 副本版：**254 ALL PASS**。
- patch 套用驗證：兩 patch 套用到乾淨主程式副本
  byte-identical（cmp，`verify/`）。

## 推定 / 未解 / 跳過待證據

- 推定：字母序 + FRX 單調對齊 designer 有助 IDE 載入
  （無實測）；數字前綴 cohort 整組去前綴（MHGCMB/MHGTXT/
  SBCHOOK/MHVIEW 還原名為推定）；WinLite seg3 為未知
  byte 導向 token、seg2 加密/高熵壓縮不可區分。
- 未解：IDE 實開；WinLite token 文法與 plain 樣本；
  TabIndex 同容器重複 IDE 容忍度；List 空記錄 2B/4B；
  VB6 表單 Client* 幾何語意；MAK VBX 裸檔名 IDE 搜尋
  路徑。
- 跳過：真 IDE 實開（無 IDE）；Windows 真機 GUI；
  brotli/zstd（年代不符/未安裝）。

## 檔案

- `patch_decoder.diff` / `patch_gui.diff` — 主程式 patch
  （GUI 段分開，未套用主程式）
- `vb1_decoder.py` / `vb1_gui.py` — 修改後副本；
  `apply_v34.py` 套用腳本
- `strict_checker_v34.py`（157 種）、`apply_strict_v34.py`
- `export_validate_v34.py` / `.json` / `.log` /
  `exports_v34/`（235 支）
- `audit_v34.py` / `.log` — 214 支匯出逐欄稽核
- `groundtruth_v34.py` / `.log` — 真 designer 檔對照
- `winlite_probe_v34.py` / `.log`、`winlite_stats_v34.py`
  / `.log`
- `test_ide_v34.py` — 154 項；`make_test_v34.py`

整合注意：(1) strict checker 以 v34 取代 v33（157 種）；
(2) 設計屬性字母序 + FRX 記錄重排（值/記錄內容不變、
offset 改寫）；(3) VBX 數字前綴 cohort 去假影 +
CommonDialog 對映；(4) splitlines 假行界修正；
(5) VB5/VB6 轉介含 delay-load/文字 FRM/VBP、GUI 複製
網址按鈕；(6) WinLite 維持僅偵測，seg2 非加密推定
撤回；(7) IDE 實開仍未測，整合報告不得宣稱可開已證實。
