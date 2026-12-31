# VB 解碼器第三十八輪 C 路報告（IDE 可開證據／WinLite token／VB5/VB6 轉介）

基底：v37 整合版（`backup_v37_decoder.py`＝主程式副本）。主程式
未直接修改；本路在 `work_v38/c_ide/` 副本上修改，產出 patch 供
整合。樣本/runtime 只靜態分析、絕不執行；競品僅學公開宣稱。
**IDE 實開未測**（本機無 VB3/VB6 IDE），格式對齊不宣稱 IDE 可開。
GUI 未改（與主程式 vb1_gui.py byte-identical，無 patch_gui.diff）。

## 1. 匯出驗證：全 298 支以整合版基底重新匯出

消除 v37 caveat（舊 277 strict 基底為 v36 C 路 exports、非整合版
匯出）：本輪 298 支（v23c8 8＋各盲測 290）全以整合版 v37 基底
＋本路風險盤點 patch 重新匯出＋roundtrip＋strict v38
（`export_validate_v38.py/json/log`）。

- strict v38：**2,288,826/2,288,853**（181 種；失敗 27＝
  TabIndex 同容器重複 22 原版值＋表單/模組同名 5 專案，見 §3）
- roundtrip：**296,082/296,104**（94 種；失敗 22 皆 TabIndex
  原版值；v37 296,032/296,054，分母 +50 為整合版重匯出差異）
- parsed 201,980、named 190,919、comment 11,062、lost 0、
  pictures 4,357；IDE 風險 **55 項**（tabindex_dup 28、
  contextual_name 9、passwordchar_unquoted 10、
  form_module_same_name 6、form_control_same_name 1、
  proc_control_same_name 1；v37 38 項）
- 分母 +43,983（strict）全為 §2 新檢查（TabIndex/Index max
  40,540 為主）與整合版重匯出，非匯出品質提升，不灌分。
- 執行備註：runtime restart 中斷首跑（187/298 已匯出），
  `export_resume_v38.py` 續跑（resumed 187＋fresh 111），
  strict/roundtrip 全 298 重算，errors 0。

## 2. strict 新檢查 10 種（171→181 種）

候選欄位先稽核 313 支匯出（`audit_fields_v38.py/json/log`：
v36 exports 277＋v37 exports 36；Charset 全 0、Small/LargeChange
2..5,000、捲軸 Min/Max/Value -5,000..30,000、DrawWidth 2..100、
BorderWidth 2..11、Index max 914、TabIndex max 406、表單/模組
同名 0、控制項/模組同名 0），再依公開規格加：

- `font_charset_range`（Font Charset 0..255，1,417/1,417；
  flat Charset 檢查試加未觸發——匯出 Charset 全在 Font 區塊，
  已移除不灌種類數）
- `frm_scrollbar_change_range`（Small/LargeChange 1..32,767）
- `frm_scrollbar_minmax_int16`（Min/Max/Value -32,768..32,767）
- `frm_scrollbar_value_in_range`（Value 在 Min/Max 區間內、
  任一方向；預設 Min=0/Max=32,767/Value=0 補齊，每捲軸 1 項）
- `frm_drawwidth_range`／`frm_borderwidth_range`（1..32,767）
- `frm_tabindex_max`／`frm_index_max`（≤32,767，Integer 上限）
- `proj_form_module_name_unique`／
  `proj_control_module_name_unique`（專案層，每專案各 1 項；
  模組名 VBP Module=/BAS Attribute/MAK 以 BAS 檔名 stem 代理明標）
- 修正：NegotiatePosition 移出布林檢查（實為 Menu 列舉 0..3，
  舊檢查值 1..3 會誤抓；稽核無例），布林擴列 NegotiateMenus/
  ShowInTaskbar/Moveable/HideSelection/CausesValidation/
  WhatsThisHelp/IntegralHeight（同 kind）。
- 否證記錄：捲軸 Min>Max 10/173 例為原版反向捲軸合法用法、
  Value 皆在區間內（0/173 區間外），不列風險；HelpContextID
  max 65,535 但 VB6 型別為 Long，不加 ≤65,535 檢查；
  Left/Top 負值 194 例為原版離屏/隱藏值，不列。

## 3. IDE 載入風險盤點深化（解碼器 patch）

`_exp_ide_risks(form_texts, module_names=None)` 新增 5 種
（原版值保留、僅盤點；export_project 傳入標準模組名）：
`scrollbar_value_out_of_range`（稽核 0 例，防護）、
`passwordchar_unquoted`（VB2/VB3 匯出 10 例皆 =1、VB6 目標
0 例；designer 字串形式容忍度未測）、`proc_control_same_name`
（EDM10 Sub FlashLabels(Index) 與 Label 陣列同名 1 例）、
`form_module_same_name`（6 項/5 專案：3DXWord124 XView、
RUMMY500/davedude Main、TAROPRO、WEBMANIA mdiMain+frmForm；
模組名已復原非生成名，疑為表單程式模組未配對之匯出產物，
非證實原版專案有同名模組，但匯出專案 IDE 開啟碰撞風險
真實存在，strict 同步抓 5/298 專案失敗）／
`control_module_same_name`（稽核 0 例，防護）。全 298 量化見 §1。

## 4. WinLite token 新假設（全否證，維持僅偵測）

`winlite_probe_v38.py/log`，判準消耗全部輸入（容許尾 ≤16B）
且輸出恰等 declared，seg2 14,837→24,128、seg3 6,104→52,668：

- LZEXE 0.91 bit 文法重用（flag 極性×短長交換×offset 0-16）：
  exact 0（全組合 dist 越界早退）。
- EXEPACK 反向 RLE 文法重用（正/反向×offset 0-16，34 組/segment）：
  exact 0。
- LArc -lz5-/-lzs- plain LZSS（公開規格：flag LSB first、絕對
  ring 位置、lz5 起點 4078＋固定初值圖樣；dicbit 11/12×初值
  3 型×flag 極性×offset 0-16，204 組/segment）：exact 0。
- LZH -lh5-/-lh4- static Huffman 自寫解碼器（公開參數
  NC=510/NT=19/NP=14、MSB bitstream；NP 14/15×offset 0-16）：
  exact 0、全組合表頭驗證失敗。**無真 lh5 樣本驗證自寫解碼器，
  否證強度受限明標**。
- 串流變換（pair-swap/bit-reverse/reverse/nibble-swap/xorFF）
  後 flag-LZSS（680 組/segment）：exact 0。
- 統計新證據：seg2 lag2 相等率 2.33%（346/14,835，基線
  lag1 0.46%、lag3 0.47%）、a?a 圖樣異常頻繁；seg3 lag3
  相等 508、2-gram 重複距離 3 共 386 次、尾段 `01 07 06`
  週期（3-byte token 圖樣）。文法仍未解。
- 未測明標：PKZIP Reduce、lh1 adaptive Huffman、DIET
  （規格複雜且無工具/樣本驗證自寫實作）。
- `winlite_layout` blocker 已同步本輪否證與統計證據。
  loader/Armor 僅靜態盤點，不模擬解密、不執行。

## 5. VB5/VB6 轉介擴項

- 文字 .bas（首行 Attribute VB_Name）：新增辨識
  format=text-bas、referral_kind=vb456（VB4 起、版本未區分，
  不假定；若為 VB5/VB6 轉介 VB6 反編譯器）。
- NE VB40016 import（VB4 16-bit）：detect_vb_version 補捕捉，
  scan 標 vb_version=4/referral_kind=vb4，只標示不假轉介
  （VB6 反編譯器支援 VB4 未驗證）。
- 文字 FRM Begin 搜尋範圍 4,096→65,536（長 Object 段表單
  不漏判）；.ctl（VERSION 5.00）走既有 text-frm 轉介路徑驗證。

## 6. 測試

- `test_ide_v38.py`：**220 PASS / 0 FAIL**（v37 200＋新 20：
  IDE 風險新種類、strict v38 負例、轉介擴項）。
- `test_decoder_v38.py` 副本版：**254 PASS / ALL PASS**
  （含 v37 跨 BOS 續接期望更新，與整合版 test_decoder 一致）。
- patch 套用驗證：`patch_decoder.diff`（相對 backup_v37）、
  `patch_strict.diff`（相對 strict_checker_v37）套回備份與
  副本 byte-identical（`apply_v38.py`、`verify/`）。GUI 未改。

## 7. 未解／推定／跳過

- **IDE 實開未測**；TabIndex 重複／PasswordChar 未加引號／
  程序與控制項同名／情境關鍵字名之 IDE 容忍度未解
  （已盤點揭露、原版值保留）。
- WinLite 文法未解，僅偵測；Reduce/lh1/DIET 未測明標；
  lh5 自寫解碼器無真樣本驗證；plain WinLite 樣本無來源。
- Windows 真機 GUI 未測；其他路 v38 變更未併入本路副本。

## 8. 檔案

`vb1_decoder.py`（副本）、`vb1_gui.py`（未改副本）、
`patch_decoder.diff`、`patch_strict.diff`、`apply_v38.py`、
`strict_checker_v38.py`、`test_ide_v38.py/log`、
`test_decoder_v38.py/log`、`audit_fields_v38.py/json/log`、
`export_validate_v38.py/json/log`、`export_resume_v38.py/log`、
`exports_v38/`（298 支）、
`quantify_v38.py/log`、`winlite_probe_v38.py/log`、`verify/`。
