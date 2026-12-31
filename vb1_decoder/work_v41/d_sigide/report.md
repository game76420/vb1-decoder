# VB 解碼器第四十一輪 D 路報告（簽名／Declare／IDE／WinLite）

基底：v40 整合版（`work_v41/backup_v40_decoder.py`，SHA-256
`df871c01a814275ec82d6fbe12cb92867750af6663e2fc27dd63adcb1248391c`；
gui `f811a427725f257cb6e77ad5e09ffc15a2ce18f844d9095a7ad95ebc8e858c24`）。
修改只在 `work_v41/d_sigide/vb1_decoder.py` 副本，未動主程式；
`vb1_gui.py` 副本未改（GUI 不顯示簽名推定／Alias 欄位，
`patch_gui.diff` 為空）。樣本／runtime 只靜態分析，未執行；
競品只學公開宣稱。**IDE 實開未測**（本機無 VB3/VB6 IDE），
格式對齊不宣稱 IDE 可開。未打包、未發布、未改版號。

## 量化總表（同分母）

| 指標 | v40 基線 | 本輪 | 差 |
|---|---|---|---|
| 完整簽名證實（sig34） | 4,188/4,228＝99.05% | **4,188/4,228＝99.05%** | 0（證實層無新證據，不灌分） |
| 完整簽名含推定 either5 | 4,219/4,228＝99.79% | **4,221/4,228＝99.83%** | **+2**（Spades frmAbout_Proc6/7 currency 存取形 Long 合併推定） |
| 未完整（證實口徑） | 40 | 40 | 推定層剩 **7**（Grocery UDT 7） |
| Declare 型別證實（declare99） | 692/1,494＝46.32% | 692/1,494＝46.32% | 不變（天花板維持） |
| Declare 含 transfer 推定 | 1,494/1,494＝100% | 1,494/1,494＝100% | 不變 |
| Declare Alias 存在證實 | （無此層） | **10/1,494**（池名非合法 VB 識別字） | 新增證實層，VB 端名仍未解（推定名僅 3/10） |
| 匯出 strict | 2,757,881/2,757,910（355 支，失敗 29） | 新增 15 支 171,558/171,559（失敗 1 TabIndex）；合併 370 支 **2,929,439/2,929,469**（失敗 30，分批明標） | 覆蓋 355→370；FontSize 垃圾值守衛（strict 分母因註解行減少，見 §3.2） |
| TabIndex 重複原版值 | 22/22 檔＋GLVIDEO 3 檔 | +LASERLBL Form1（23×2 多重集一致） | 新增 1 檔證明 |
| WinLite | 僅偵測 | 僅偵測（deflate 偏移／bit-LZSS／byte-token 網格全 exact=0） | §4 |

## 1. 完整簽名未完整 40 支再攻

### 1.1 Spades27 frmAbout_Proc6/7 currency 存取形 Long 推定（推定層，+2）

v40 維持未解（LOAD_DESC_CURRENCY_B＋LONG_DIV/MOD，caller 僅
位址形，GT 同形證實例 0）。本輪 GT 普查
（`gt_access_v41.py/log/json`，census_sig34 存取形＋現行證實
狀態交叉）：存取集合恰為 {LOAD_DESC_CURRENCY_B} 的參數槽
sig34 共 6 槽，已證實 **4/4 皆 Long ByVal**（Spades27
seg7_Proc9 arg6、seg13_Proc0 arg2、frmTabDlg_Proc0 arg3，
皆呼叫端標記嚴格升級證實；GradeBook302 seg4_Proc8 arg1），
未證實 2 槽即 frmAbout_Proc6/7 本身。兩支皆 Function Long、
slot4 plain 描述子、本體以 LONG_DIV／LONG_MOD 消費 dword；
Currency 本體 8 byte 與 slot4 不符，排除 Currency 型別。

實作：`_vb32_slot_classify` 新增 {LOAD_DESC_CURRENCY_B}→Long
（僅合併推定層）；該 mnemonic 非 LOCAL 形、
`_vb28_param_access` 未納入，故合併推定區塊另加專用掃描
（operand 經 heap 模板 word 對映參數 frame offset、該 frame
無其他 LOCAL 存取、slot4／plain 描述子、operand 未被 >1 支
程序以 LOCAL 形共用）。不升級證實，ByVal 亦不宣稱（合併
推定只填型別）。量化：combined 31→33，either5 31→33，
含推定 99.79%→**99.83%**（4,221/4,228）。

### 1.2 GroceryManager202 7 支 UDT 維持未解（新盤點，無新證據不灌分）

逐支盤點（`probe_targets_v41.py/log`、`gt_access_v41.py`）：
未證實槽皆 slot4、存取僅 LOAD_LOCAL_LONG（Proc32 arg1 另
LOAD_FIELD_DWORD、Proc46 arg1 另 STORE_FIELD_SINGLE，皆
欄位存取形，與記錄指標一致），本體轉傳至 Declare
VmxGet／VmxPut 等 Any 位置（CALL_DESC＋CALL_PROC_C）或
一般程序；型別名不在 exe 字串內（strings 盤點只有
Store／Item 等 UI 字串，無 Type 名）。GT：{LOAD_LOCAL_LONG}
存取形證實分布 String ByVal 69／Integer ByRef 76／Integer
ByVal 46／Variant ByRef 3／Single ByVal 2，判別力不足；
轉傳至 Any 位置的證實參數型別亦多樣，不能反推 UDT。
維持未解，不以 Any 冒充完整推定。推定層剩未完整即此
7 支（量化確認）。

證實層完整簽名維持 4,188/4,228；敘述／desync 不變
（77,228／77,104／0，before/after 同）。

## 2. Declare／Alias

型別證實天花板維持（692/1,494＝46.32%、含 transfer
100%，before/after 逐欄相同，見量化）。

**Alias 存在證實層（新增）**：池名非合法 VB 識別字
（首字非字母或含非法字元）時，VB 原始碼 Declare 名不可能
等於池名，原始碼必有 Alias 子句且 VB 端名 ≠ 池名——此為
證實層結論（僅證 Alias 存在，VB 端名格式未存仍未解）。
declare99 普查（`alias_census_v41.py/log/json`，99 支
errors 0、池 1,494）：**10/1,494**（_lclose×3，
_hread／_hwrite／_lcreat／_llseek／_lopen／_lread／
_lwrite 各 1；樣本 Towers／FontMonster／MultiLabel／
TiffMaker12）；保留字池名 0。alias_inferred 43 筆分布
GetPrivateProfileString→GetAllProf 33、Escape→PrtOrient 7、
_lclose→lclose 3，與 Alias 存在證實重疊僅 _lclose 3 筆，
其餘 7 筆 VB 端名未解（不捏造）。新增欄位
`alias_required_proven`＋totals
`declare_alias_required_proven`，alias_evidence 文字同步。

## 3. IDE 可開證據（匯出 strict／TabIndex／FontSize）

### 3.1 匯出覆蓋擴大 355→370 支

新增 v40 盲測 VB1–3 共 15 支同口徑匯出
（`export_validate_v41.py`、`exports_v41_new15/`，errors []）：
strict **171,558/171,559**（178 種，唯一失敗 LASERLBL
TabIndex 重複，§3.3 證實原版值）、roundtrip
19,026/19,027（94 種，失敗同 TabIndex 1）、IDE 風險 2
（tabindex_dup 1、proc_control_same_name 1）。
合併 370 支 strict **2,929,439/2,929,469**（失敗 30：
TabIndex 26 全證實原版值＋其他 4）、roundtrip
370,739/370,766（355 支為 v40 分批合併數、本輪未重跑，
分批明標）。**IDE 實開未測**不宣稱可開。

### 3.2 FontSize 非合理值守衛（IDE 載入格式層級）

新增 15 支中 WINGEN 多個 VBX Input 控制項 FontSize 匯出
0／1.7392682958090928e+19（font blob 誤讀，strict
font_size_numeric 失敗 12）。比照既有 invalid-size 處置：
FontSize ≤0 或 >1000 改註解保留原值
（`' [invalid-fontsize] ...`，WINGEN 共 11 行），VB6
BeginProperty Font 的 Size 行同守衛；合理值 (0,1000]
不受影響。守衛前新增 15 支 strict 171,616/171,629
（font_size_numeric 失敗 12＋TabIndex 1），守衛後
171,558/171,559（失敗僅 TabIndex 1）；分母減少 70 為
註解行不再計入逐行檢查，明標非灌分。原值保留可查，
不捏造替代字型大小；IDE 載入容忍度未測。

### 3.3 LASERLBL TabIndex 重複原版值證明

LASERLBL（VB1）Form1 TabIndex=23 重複（Label4／Label3）：
匯出 FRM TabIndex 多重集與二進位解析多重集（std propmap
slot18）逐值完全一致（`tabindex_laserlbl_v41.py/log/json`，
Form1 24 值含 23×2、PrSetup 29 值全唯一亦一致），重複值
證實為原版值、非匯出生成。原版值保留不重編號；IDE 載入
容忍度未測。strict 失敗中 TabIndex 類累計全數證實原版值
（v40 的 25＋本輪 1）。

## 4. WinLite token 文法再攻（全 exact=0，維持僅偵測）

`winlite_probe_v41.py/log/json`，判準消耗全部輸入
（容許尾 ≤16B）且輸出恰等 declared（seg2
14,837→24,128、seg3 6,104→52,668）：

- **deflate／zlib／gzip**：串流偏移 0..16 × wbits
  -15／15／31，exact **0**。
- **bit-LZSS 網格**：flag MSB/LSB × pos bits 11–14 ×
  len bits 3–6 × threshold 1–3 × ring init 0/0x20 ×
  欄位序 × flag 極性 × ring 起始，共 1,536 組×2 segment，
  exact **0**（與 v37 Okumura 1,836 組網格部分重疊，
  屬再確認非全新家族，明標）。自寫編碼器 literal
  roundtrip MSB/LSB 皆正確，否證強度受限明標。
- **byte-token LZ 網格**：flag byte 8 組（MSB/LSB、極性）
  × match 2-byte nibble 兩序／3-byte 形 × len bias，
  96 組×2，exact **0**。
- DIET／Reduce／lh1 仍無驗證樣本未測（v40 結論維持）。
  loader/Armor 僅靜態盤點，不模擬解密、不執行。
  `winlite_layout` blocker 已同步本輪否證，維持僅偵測。

## 5. 測試／回歸

- `test_ide_v41.py`：**11 PASS／0 FAIL**（currency 分類、frmAbout 合併推定、Spades/Grocery 證實不變、WINGEN FontSize 守衛、WinLite 僅偵測）。
- 量化回歸：sig34 statements/restored/desync
  77,228/77,104/0 before/after 相同；證實層 4,188 不變；
  declare99 型別欄位逐欄相同（新增 alias_required 計數
  除外）；逐樣本 totals 差僅推定層計數與新增欄位。
- patch 套用驗證：`verify/` 套回 backup_v40 與工作副本逐位元一致（decoder 7 hunks、gui 空 diff）。
GUI 副本未改：GUI 不顯示程序簽名推定／Alias 欄位
（grep 無 sig_full／alias_inferred 顯示路徑），推定來源
文字已在解碼器 signature.source／alias_evidence 揭露，
`patch_gui.diff` 為空檔。Windows 真機 GUI 未測；
IDE 實開未測。

## 6. 未解／推定／跳過

- 完整簽名證實未完整 40 支維持；推定層剩 7 支
  （Grocery UDT，型別名不在 exe）。
- currency 存取形 Long 為推定（GT 證實 4/4，樣本小明標），
  ByVal 未宣稱。
- Declare 證實天花板 46.32%；Alias 存在證實 10 筆中
  VB 端名未解 7 筆；Alias 名格式未存維持。
- TabIndex 重複／FontSize 註解化 IDE 容忍度未解。
- WinLite 文法未解僅偵測；DIET／Reduce／lh1 未測。
- **IDE 實開未測**；Windows 真機 GUI 未測。

## 7. 檔案

`vb1_decoder.py`／`vb1_gui.py`（工作副本）、
`patch_decoder.diff`、`patch_gui.diff`（空）、
`quant_sig_v41.py`、`quant_before/after.json/log`、
`quant_v41_summary.json`、`gt_access_v41.py/log/json`、
`probe_targets_v41.py/log`、`alias_census_v41.py/log/json`、
`export_validate_v41.py`、`export_validate_v41_new15.json/log`、
`exports_v41_new15/`、`tabindex_laserlbl_v41.py/log/json`、
`winlite_probe_v41.py/log/json`、`test_ide_v41.py/log`、
`make_summary_v41.py`、`verify/`。
