# VB 解碼器第三十輪 C 路：IDE 可開證據 + NE packer（WinLite/Shrinker）

工作目錄 `work_v30/c_ide_ne/`。主程式未改（vb1_decoder.py
SHA-256 `910026a8234b757588f7c967887edcab98cf0aa1e44fb87febec2f6f6f32164a`）；
修正只在副本 `vb1_decoder.py`（SHA-256
`2bf898b67edac2aafa29c278aa1b4e5362e13966c425c3e1ba0fdd00a03ee7a8`）
與 `vb_decoder_v30_c.patch`（313 行，SHA-256
`cef1dae59ce999ea571e6cb937f3958589b59e6f48fd4a280901529799553cf7`，
apply 腳本與 patch 套用到乾淨主程式副本皆 byte-identical）。
樣本只靜態分析、絕不執行（含不以模擬器執行 loader）；
不打包、不發布。競品只學公開宣稱，未拆核心、不宣稱超越未實測。

**IDE 實開未測**：本機無 VB3/VB6 IDE。本輪只做格式規格對照 +
往返/strict 擴大檢查，**不得宣稱 IDE 可開已證實**。

## 結論

1. **Shrinker 真樣本 1→3 支，修資源尾段佈局**：語料全掃
   （2,657 支唯一 exe/dll、2,398 支 NE）新找到 CHINASOL.EXE、
   chsol.dll 兩支 Shrinker NE；原解包因資源資料在 segment
   之後被守衛拒絕（真 bug），本輪實作資源尾段搬移+sector
   更新，3 支全解包、DEFLATE 串流精確消耗、資源 byte-identical。
2. **WinLite 仍僅偵測，證據推進**：語料全掃僅 1 支
   （WINLITE.EXE，疑含 Virus Armor）；公開文件證實演算法
   LZ77 sliding dictionary、Virus Armor 為選配；boilerplate
   簽名識別、identity 加密區標記、`winlite_layout()` 佈局
   盤點與卡點清單。無 plain 樣本、token 格式未證實，不宣稱解包。
3. **MSLANGLOAD 誤判修正**：winfit.dll self-loading 為 MS
   FORTRAN APPLOADER（公開 LINK 文件），非 packer，改分類明標。
4. **匯出往返擴大 109→151 支**（補 v25 盲測 21 + v29 盲測 21），
   strict 125→127 種；修 VBX 清單掃描前綴假影（WTOOLBUTN/
   GTOOLBUTT 等 9 字檔名根因）、TabIndex 唯一改同容器範圍
   （跨容器重複 2 檔為原版合法）。

## 1. Shrinker NE 多真樣本驗證（實質修正）

語料全掃 `corpus_packer_scan.json`：2,657 支唯一
exe/dll/vbx/ocx/drv（雜湊去重）、2,398 支 NE、packer 命中
16（OPTLOADER 8、PKLite 3、Shrinker 3、WinLite 1、
self-loading 推定 1=winfit.dll 後改判 MSLANGLOAD）。

新真樣本（v29 盲測 ChinSoli 隨包，只靜態分析）：

| 樣本 | 大小 | segment | DEFLATE | 資源搬移 | reloc | 解包後 |
|---|---|---|---|---|---|---|
| SHRINK16.DLL | 58,224 | 6 | 4 精確 | 0（無資源） | 40 | 139,623 |
| CHINASOL.EXE | 148,101 | 18（1 空） | 16 精確 | 30 | 28 | 193,413 |
| chsol.dll | 156,784 | 4（1 空） | 2 精確 | 78 | 207 | 170,720 |

- 每支 DEFLATE segment 輸出恰等 minalloc、串流精確消耗
  （unused_tail=0）；stored/empty segment 正常；解包後
  re-detect=None、segment 異常 0、資源資料與原檔逐 byte 相同。
- 修正：`unpack_shrinker_ne` 資源守衛改為資源表解析+
  尾段搬移（資源資料起至 EOF 整段搬移、起點對齊
  max(segment unit, resource shift)、sector 精確更新、
  nonresident name 表位移同步）；資源與 segment 交錯或
  資源表不在 prefix 仍 raise 明標。`info["resources_moved"]`
  新增。align/rshift 組合驗證：CHINASOL 8/8、chsol 4/4、
  SHRINK16 空資源表（resource_tab=resident_tab）維持。
- loader seg1 三支同為 3,067B、BootApp=980/LoadAppSeg=340
  一致（內容因專案參數表不同而雜湊不同），格式一致性證據。
- SHR3@48 推定型維持僅偵測（無真樣本）。

## 2. WinLite（證據推進，格式仍未解）

- 真樣本仍僅 WINLITE.EXE（30,224B）；語料全掃無第二支，
  網路公開資料無 plain WinLite 封裝檔可下載對照（搜尋
  紀錄：fileformats 條目僅識別 boilerplate、演算法未文件化）。
- 公開文件新證據：WinLite 說明文件稱壓縮演算法為
  「standard public domain LZ77 sliding dictionary」，
  選項含壓縮 bitmap/系統/使用者資源與「Add Virus Armor」
  （選配、須授權）。即本樣本 INT3 逐 byte 解密 loader
  疑為 Virus Armor 附加層（推定），plain WinLite segment
  應為 LZ77 token 串流，但 token 編碼（flag/距離/長度
  位寬）無公開規格、無 plain 樣本可對照。
- 識別強化：seg1 boilerplate
  `41 30 c3 17 ff ff 00 00 ff ff 00 00`（公開 fileformats
  條目）納入命名條件（無 Rosenthal 字串亦可命名）；
  identity byte 序長段（enc[i]==i&0xFF，WINLITE.EXE
  0x58..0x715 共 1,726B）標記為 Virus Armor INT3 解密
  加密區特徵（推定）。
- `winlite_layout()` 靜態盤點：seg2 檔案空間推定
  15,472B→宣告 24,128B；seg3 6,128B→52,668B（autodata，
  多零值推定）；seg1 loader 3,929B+15 reloc；資源 10 筆
  @27,136 起至 EOF 精確（icon/dialog/menu/string，
  flags 0x1c30）。邊界為次一 segment/資源推定，串流終點/
  reloc 位置在加密 loader 內、未證實明標。
- 已知 LZ 格式試解皆不符（靜態試解、非執行）：raw DEFLATE
  offset 0..3 皆錯誤、PackWin LZ 距離越界、OPTLOADER LZ
  距離越界、MS LZSS 輸出為 ring 空白假影（seg3 僅
  22,263/52,668 且空白佔多數）——皆非 WinLite 格式證據。
- 卡點：(1) LZ77 token 格式未證實；(2) 串流終點/reloc
  表位置在加密 loader 內；(3) loader 本體 INT3 解密
  靜態轉寫未完成、不模擬執行；(4) 僅 1 支疑含 Virus
  Armor 樣本。**僅偵測維持，不宣稱解包。**

## 3. MSLANGLOAD 非 packer 分類（實質修正）

winfit.dll（51,352B）self-loading seg1 含 `MSLANGLOAD`
字串；公開 LINK 文件 APPLOADER 條目：`__MSLANGLOAD` 為
MS FORTRAN runtime 自訂 loader（Win3.0 huge static data），
非封裝。segment length≈minalloc、stored 佈局、無異常。
`detect_ne_packer` 改判 `NE self-loading（MSLANGLOAD）`、
`packer=False`；`unpack_ne_packed` 明標非封裝不需解包。

## 4. IDE 匯出證據（實質修正 + 檢查擴項）

### 4.1 往返擴大與基線量化

151 支 = v23 盲19 + v23-C 8 + v24 盲19 + **v25 盲21（補）**
+ v26 盲21 + v27 盲21 + v28 盲21 + **v29 盲21（新增）**；
VB1 50/VB2 50/VB3 51。基線（主程式匯出、strict v29
125 種）：往返 132,430/132,441、strict 655,204/655,217，
失敗 13 項 = TabIndex 重複 11 檔（v29 的 9 + arcshell/
GTG）+ VBX 9 字檔名 2。

### 4.2 strict 剩餘項逐項查（v29 的 11 項 + 新增 2 項）

TabIndex 重複 11 檔逐項（原版串流值，不改值）：

| 專案/表單 | 重複值 | 控制項 | 判定 |
|---|---|---|---|
| TRIO HallOfFa | 4 | Label PlayerName/Title4 | 同容器，原版值 |
| que Files_Box | 14 | Label5/List1 | 同容器，原版值 |
| BONDS add | 9,11 | Label×4 | 同容器，原版值（另缺號多） |
| BONDS Graph | 0 | SSPanel Xlabel/Command3 | 同容器，原版值 |
| BLINC CardFile | 5 | PIC_Cards（容器內）/PIC_StatusBar（表單層） | **跨容器，合法** |
| BLINC AddForm | 1 | TextBox/Label | 同容器，原版值 |
| BLINC FindForm | 1 | TextBox/Label | 同容器，原版值 |
| BLINC PageForm | 2 | Label×2 | 同容器，原版值 |
| BLINC GotoForm | 1 | TextBox/Label | 同容器，原版值 |
| arcshell Form1 | 13 | Label3/Label4 | 同容器，原版值 |
| GTG Program | 9 | Label3D7/PicBtn5（巢狀容器內） | **跨容器，合法** |

- 跨容器 2 檔：VB tab order 以容器為單位（Frame/
  PictureBox 子控制項獨立），舊全表單唯一口徑誤判；
  strict 與往返檢查器改同容器範圍（實質修正，非放寬
  同容器重複）。
- 同容器 9 檔：多為 Label（不取焦點）與他控制項或
  Label 間重複，且普遍缺號/起始非 0（BLINC 起始 1、
  BONDS add 最大 20 而僅 15 控制項），與 MS 文件
  「IDE 變更時自動重編號、最高=n-1」不符，顯示原版
  二進位表單值未經 IDE 重編號（或經其他工具生成）。
  IDE 載入文字 FRM 時容忍/自動重編號與否未測；保留
  原版值、strict 明列失敗，不自行改值。
- VBX 9 字檔名 2 項根因查明（非原版證據值）：RCDATA1
  專案表記錄 `C`+len+結構 byte 緊貼檔名，字串掃描把
  結構 byte 併入首字——GroceryMgr200 全 VBX 前綴 `W`
  （W3DLABEL/WSPIN/WGRID/WTOOLBUTN，真檔
  3DLABEL/SPIN/GRID/TOOLBUTN 隨包證實）、qfcs 前綴 `G`
  （GTOOLBUTT/GSTATUS，真檔 toolbutt.vbx 隨包）。
  修正：保守去前綴（去後屬已知 VBX 檔名宇宙且同前綴
  ≥2 項，或 stem>8 且去後合 8.3），計數
  `vbx_prefix_stripped` 明標推定。此修正同時消除
  WSPIN/WGRID/W3DLABEL 錯名 VBX 行（IDE 找不到檔案
  風險），strict 新增 `mak_vbx_no_prefix_dup` 抓此型。

### 4.3 strict 檢查擴項（125→127 種）

新增 `mak_vbx_no_prefix_dup`、`mak_meta_order`
（ProjWinSize<ProjWinShow<IconForm，PRONOM MAK 尾段
簽名對照）；`frm_tabindex_unique` 改同容器範圍。
格式逐欄對照公開規格見 `format_spec_audit.md`
（MAK/VBP/FRM/BAS/FRX 逐欄：形狀/依據/檢查對映，
推定欄明標）。

### 4.4 量化（151 支）

| 指標 | 基線（主程式，strict 125 種） | 修正後（strict 127 種） |
|---|---|---|
| 樣本 | 151（VB1 50/VB2 50/VB3 51） | 151 |
| parsed props | 110,638 | 110,638 |
| exported named / comment / lost | 105,016 / 5,623 / 0 | 同左 |
| named ratio / name-known | 0.9492 / 0.9615 | 同左 |
| pictures | 2,634 | 2,634 |
| 往返（87 種） | 132,430/132,441 | 132,427/132,436 |
| strict | 655,204/655,217（125 種） | 655,450/655,459（127 種） |
| strict 失敗 | 13（TabIndex 11 + VBX 9 字 2） | 9（同容器 TabIndex 原版值） |
| vbx_prefix_stripped | 0 | 8（GroceryMgr200 4、Scramble 2、HotButton 1、qfcs 1） |

往返分母 -5 為去除重複/錯誤 VBX 行後對應檢查項減少
（非放寬）；strict 分母增加為新增 2 種檢查。
Scramble `_THREED/_GAUGE`→`THREED/GAUGE`、HotButton
`7MCI`→`MCI` 亦為同型前綴假影（已知 VBX 檔名+同前綴
≥2 條件）。

## 測試

- `test_ide_v30.py` **101 PASS / 0 FAIL**：v29 全部項目 +
  Shrinker 新真樣本 4 + WinLite boilerplate/layout 3 +
  MSLANGLOAD 2 + strict 容器 TabIndex/VBX 前綴 3。
- 既有 `test_decoder.py` 副本版：**254 ALL PASS**。
- patch/apply 套用驗證：套用到乾淨主程式副本 byte-identical（cmp）。
- 未跑 test_samples/test_gui（本輪只動 NE 解包/偵測、
  VBX 清單、TabIndex 檢查範圍；GUI 未受影響）。

## 推定 / 未解 / 跳過待證據

- 推定：VBX 去前綴（條件保守、計數明標）；WinLite
  Virus Armor 歸因與 identity 加密區特徵；MAK 8.3
  截斷、負尺寸註解、長行續行之 IDE 容忍度（未實測）；
  cp950 混合編碼（既有推定維持）。
- 未解：WinLite segment LZ77 token 格式（卡點如上）；
  Shrinker SHR3 推定型；PackWin NE 無真樣本（維持）；
  TabIndex 同容器重複 9 檔 IDE 容忍度；MDIForm 判定、
  VBX 裸檔名搜尋路徑、FRM 設計區註解行（既有風險）。
- 跳過：真 IDE 實開（無 IDE）；test_samples/test_gui 副本跑。

## 檔案

- `vb_decoder_v30_c.patch` — 主程式 patch（未套用主程式）
- `vb1_decoder.py` — 修改後副本
- `apply_ne_v30.py` / `apply_ide_v30.py` — 套用腳本（依序）
- `strict_checker_v30.py`（127 種）、`strict_on_exports.py`
- `export_validate_v30.py` / `.json` / `.log` / `exports_v30/`
  （151 支修正後）；`export_validate_v30_base.*` /
  `exports_v30_base/`（151 支基線）
- `format_spec_audit.md` — 格式逐欄對照公開規格
- `quant_v30_c.py` / `quant_v30_c.json` — 量化彙總
- `corpus_packer_scan.json` — 語料 packer 全掃（2,657 支）
- `test_ide_v30.py` — 101 項；`test_decoder_v30copy.py`/`.log`
- `verify/` — patch 套用驗證副本

整合注意：(1) strict checker 以 v30 取代 v29（127 種 +
TabIndex 容器範圍）；(2) Shrinker 真樣本 3 支、資源尾段
佈局已支援，README「Shrinker 僅 1 真樣本」需更新；
(3) WinLite 維持僅偵測、MSLANGLOAD 非 packer；
(4) IDE 實開仍未測，整合報告不得宣稱可開已證實。
