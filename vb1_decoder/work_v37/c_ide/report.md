# VB 解碼器第三十七輪 C 路報告（IDE 可開證據／WinLite token）

基底：v36 整合版（`work_v37/backup_v36_decoder.py`）。主程式未
直接修改；本路在 `work_v37/c_ide/` 副本上修改，產出 patch 供
整合。樣本/runtime 只靜態分析、絕不執行；競品僅學公開宣稱。
**IDE 實開未測**（本機無 VB3/VB6 IDE），以下格式對齊不宣稱
IDE 可開。GUI 未改（與 backup_v36_gui byte-identical，無
patch_gui.diff）。

## 1. 匯出驗證擴大 277→298 支

- 新增 v36 盲測 21 支全匯出驗證（`export_validate_v37.py/json/log`）：
  errors 0、parsed_props 12,768、exported_named 12,220
  （95.71%）、comment 548、lost 0、pictures 321。
  - 新 21：strict **146,205/146,206**（觸發 165 種）、
    roundtrip 18,181/18,182（91 種）；失敗 1 皆 TabIndex
    同容器重複（原版值保留，IDE 風險盤點揭露）。
- 舊 277：以 strict v37 對 v36 exports 目錄重查（本輪解碼器
  僅改 IDE 風險盤點與 WinLite blocker 文字，未改匯出邏輯；
  抽查見 §3）：strict **2,098,643/2,098,664**（171 種），
  失敗 21 皆 TabIndex 同容器重複（原版值，v36 已稽核）。
- 全 298：strict **2,244,848/2,244,870**（171 種，失敗 22
  皆 TabIndex 原版值）、roundtrip **296,032/296,054**
  （舊 277 沿用 v36 量測 277,851/277,872＋新 21 實測，
  分開揭露）、lost 0。
- 分母說明：舊 277 strict 分母 2,044,981→2,098,664
  （+53,683）全為 §2 新檢查，非匯出品質提升，不灌分。

## 2. strict 新檢查 8 種（163→171 種）

候選欄位先稽核 v36 exports 277 支（`audit_fields_v37.py/json/log`：
FRM 1,918＋BAS 418；名稱 37,244 識別字不良 0、名長 max 29；
TabIndex/Index 負值 0；同名 Index 重複 0；程序重名 0/24,190；
行長 max 994；單表單控制項名 max 154），再依公開規格加：

- `frm_tabindex_nonneg`（全類別含 VBX）：舊 27,047/27,047、
  新 1,732/1,732。
- `frm_index_nonneg`＋`frm_index_unique`（同表單同名 Index
  不重複）：舊各 10,897/10,897、新各 860/860。
- `frm_interval_max`（Timer Interval ≤65,535）：舊 340/340、
  新 40/40。`frm_maxlength_max`（TextBox MaxLength ≤65,535）：
  舊 248/248、新 24/24。
- `frm_line_length`/`bas_line_length`（行長 ≤1,024，每檔計
  1 項避免灌分母）：舊 1,918/1,918＋418/418、新 121/121＋23/23。
- `frm_control_name_count`（單表單控制項名 ≤254，每表單
  1 項）：舊 1,918/1,918、新 121/121。
- 新檢查全過、零誤抓；負例測試見 §5。

## 3. IDE 載入風險盤點深化（解碼器 patch）

`_exp_ide_risks` 新增 7 種（原版值保留、僅盤點）：
`invalid_name`（非識別字或名長 >40）、`tabindex_negative`、
`index_negative`、`index_dup`（同名 Index 重複）、
`control_name_count_over`（>254）、`duplicate_proc`
（同表單程序重名）、`long_line`（>1,024 字元）。
TabIndex 缺號稽核 725/1,918 表單普遍存在（原版常態），
判定非風險、不列（否證記錄）。
量化：全 298 共 **38 項**（tabindex_dup 28、contextual_name 9、
form_control_same_name 1；新 7 種觸發 0，為未來樣本防護）。
抽查（`spotcheck_v37.py/log`）：12 支舊樣本（VB1/2/3 各 4）
以 v37 副本重匯出與 v36 exports 逐檔比對 231 檔相同、
10 檔不同——差異皆 BAS/FRM 程式碼段簽名型別
（Variant→Integer 等 B 路 v36 整合改進，v36 C 路 exports
基於 v35 故未含），設計段與本路匯出邏輯無差異；此亦表示
舊 277 strict 重查基底為 v36 C 路 exports，整合版匯出
strict 數字可能微異，明標。

## 4. WinLite token 新假設（全否證，維持僅偵測）

`winlite_probe_v37.py/log`，判準消耗全部輸入（容許尾 ≤16B）
且輸出恰等 declared，seg2 14,837→24,128、seg3 6,104→52,668：

- 統計：seg2 熵 7.962、seg3 熵 7.609；seg3 尾段
  `06 01 07` 週期重複（8-byte 視窗重複 105 次），
  序列結構證實（與 v34 結論一致）。
- PKZIP legacy 經 Info-ZIP unzip 實解串流（非執行樣本）：
  Shrink(1)/Implode(6，含補 type/dict 頭 6 變體）×offset
  0–16，204 組/segment，exact 0。**Reduce(2–5) unzip
  COPYRIGHT_CLEAN 不支援，未測明標**。
- LZW 網格（bit order×early-change×max width 12/13/14×
  clear code 有/無×offset 0–16，408 組/segment，自寫解碼器
  手工向量自測通過）：exact 0、全組合無效碼流。
- Okumura ring-buffer LZSS（N 2048/4096/8192×F 16/17/18×
  threshold 1/2/3×init 0/0x20×flag 序×offset 0–16，
  1,836 組/segment）：exact 0（seg2 最佳輸出 declared+1
  但僅消耗約半串流，非候選）。
- LZF／FastLZ L1／LZJB（offset 0–16）：exact 0。
- 未測明標：PKZIP Reduce（工具不支援）、LZH lh1/lh5
  （無工具、自寫 Huffman 表格憑記憶風險高）、aPLib/BriefLZ/
  QuickLZ（格式細節未查證且年代晚於 WinLite）。
- `winlite_layout` blocker 已同步本輪否證。loader/Armor
  僅靜態盤點，不模擬解密、不執行。

## 5. 測試

- `test_ide_v37.py`：**200 PASS / 0 FAIL**（v36 187＋新 13：
  IDE 風險新種類觸發、strict v37 負例抓取、VBX 不誤抓）。
- `test_decoder_v37.py` 副本版：**254 PASS / ALL PASS**。
- patch 套用驗證：`patch_decoder.diff`（相對 backup_v36）、
  `patch_strict.diff`（相對 strict_checker_v36）套回備份與
  副本 byte-identical（`verify/`）。GUI 未改。

## 6. 未解／推定／跳過

- **IDE 實開未測**；TabIndex 重複 22 檔/表單控制項同名/
  情境關鍵字名之 IDE 容忍度未解（已盤點揭露、原版值保留）。
- 舊 277 strict 重查基底為 v36 C 路 exports（非整合版
  匯出），整合後量化可能微異（抽查差異僅簽名型別）。
- WinLite 文法未解，僅偵測；Reduce/LZH/aPLib 等未測明標；
  plain WinLite 樣本無來源。
- Windows 真機 GUI 未測；其他路 v37 變更未併入本路副本。

## 7. 檔案

`vb1_decoder.py`（副本）、`vb1_gui.py`（未改副本）、
`patch_decoder.diff`、`patch_strict.diff`、`apply_v37.py`、
`strict_checker_v37.py`、`test_ide_v37.py/log`、
`test_decoder_v37.py/log`、`audit_fields_v37.py/json/log`、
`export_validate_v37.py/json/log`、`exports_v37/`（新 21 支）、
`spotcheck_v37.py/log`、`spotcheck_v37/`、`quantify_v37.py/log`、
`winlite_probe_v37.py/log`、`verify/`。
