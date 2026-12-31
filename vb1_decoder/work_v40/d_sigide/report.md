# VB 解碼器第四十輪 D 路報告（簽名／Declare／IDE／WinLite）

基底：v39 整合版（`work_v40/backup_v39_decoder.py`，SHA-256
`bdb7b3ec197499155c5d366eeacdd1e33181f65066f0ef43224a6e1bb30da9cc`；
gui `e2485da11ebd0e459513d41ef4cd6a404f4ef2cd98f8b2b8582e89b8e65f8e7d`）。
修改只在 `work_v40/d_sigide/vb1_decoder.py` 副本，未動主程式；
`vb1_gui.py` 副本未改（GUI 不顯示程序簽名推定欄位，
`patch_gui.diff` 為空，見 §5）。樣本／runtime 只靜態分析，
未執行；競品只學公開宣稱。**IDE 實開未測**（本機無 VB3/VB6
IDE），格式對齊不宣稱 IDE 可開。未打包、未發布、未改版號。

## 量化總表（同分母）

| 指標 | v39 基線 | 本輪 | 差 |
|---|---|---|---|
| 完整簽名證實（sig34） | 4,188/4,228＝99.05% | **4,188/4,228＝99.05%** | 0（證實層無新證據，不灌分） |
| 完整簽名含推定 either5 | 4,199/4,228＝99.31%（either4） | **4,219/4,228＝99.79%** | **+20**（孤兒形狀 +19、placeholder +1；模板 4 支與形狀重疊不重計） |
| 未完整（證實口徑） | 40 | 40 | 推定層剩 **9**（Grocery 7、Spades 2） |
| Declare 型別證實（declare99） | 692/1,494＝46.32% | 692/1,494＝46.32% | 不變（天花板維持） |
| Declare 含 transfer 推定 | 1,494/1,494＝100% | 1,494/1,494＝100% | 不變 |
| 匯出 strict | 2,289,023/2,289,045（298 支，失敗 22 TabIndex） | 新增 57 支 468,858/468,865；合併 355 支 **2,757,881/2,757,910**（失敗 29） | 覆蓋 298→355；TabIndex 失敗 25 全證實原版值 |
| TabIndex 重複原版值證明 | 18/22 檔（多重集一致 15/22） | **22/22 檔（多重集一致 22/22）** | VBX propmap 併用補齊 |
| WinLite | 僅偵測 | 僅偵測（Reduce 工具不支援、LZHUF 家族否證） | §4 |

## 1. 完整簽名未完整 40 支再攻

逐類普查（`gt_census_v40.py/log/json`、`gt_access_v40.py/log/json`，
sig34 census debug dump 靜態重算）：

### 1.1 孤兒事件形狀推定擴充（推定層，新增 19 支）

v39 僅 frame4（+11）。本輪新 GT：

- **frame8**：綁定事件形狀 (Integer,Integer) **94/94**
  （KeyDown 58／KeyUp 12／Click 9／QueryUnload 8／KeyPress
  陣列 7；無 LinkExecute (String,Integer) 實例）；表單段孤兒形
  tile 證實一般程序無呼叫 frame8 (Integer,Integer) 2/2。
  FootBall10 MainWindow_Proc38/46 本體模板與同樣本綁定
  Form_QueryUnload（frame8 同形）mnemonic 序列相同，互為佐證。
- **frame16 w4=0 無參數存取**：綁定事件 mouse 形
  (Integer,Integer,Single,Single) **139**／DragDrop 陣列形
  (Integer,Object,Single,Single) **1**（ICICLE CardDeck_DragDrop，
  假陽性風險明標 1/140）。w4=8 則 DragDrop/DragOver 佔多數
  （mouse 10／DragDrop 20／DragOver 4），不採。套用
  FootBall10 空本體 14 支＋CardsMore25 Bizcard_Proc61/138。
- **frame20 w4=0 存取僅 arg1**：綁定 mouse 陣列形
  (Integer,Integer,Integer,Single,Single) 存取僅 arg1（Index）
  **4/4**、無存取 30/30 同形；DragOver 陣列形皆存取 arg1
  以外參數（4 支）。套用 CardsMore25 Editorform_Proc0
  （arg1 LOAD_LOCAL_FAR 整數比較 0/1，Index 形）。

條件與 GT 口徑一致：表單段、Sub、無事件綁定、無呼叫點、
frame=4×nparam；frame16 另要求 w4=0 且參數全無存取，
frame20 要求 w4=0 且存取 ⊆ {arg1}。僅推定層
（`types_event_shape_inferred`），nparam／型別不升級證實。

描述子序字母序佐證：sig34 已知名稱相鄰對字母序
2,694/2,721（違反皆數字後綴自然序，如 Option1/Option10），
孤兒位置夾名範圍與事件處理器身分一致（Cards Proc61 介於
Importlist_MouseMove 與 Line_button_MouseDown 之間、Proc138
介於 Snapbutton4_MouseMove 與 Textbox_Click 之間）。

### 1.2 本體模板同一性推定（推定層，通用規則）

未綁定程序 mnemonic 序列＋引數框寬與同樣本 ≥2 支綁定事件
處理器相同且形狀唯一時，型別以該形狀推定
（`types_template_inferred`，totals 新增
`sig_full_template_inferred`，並併入合併推定填值）。
GT leave-one-out 模擬（sig34 已知形狀程序，忽略自身綁定）：
≥1 支同模板 **522 對／0 錯**、≥2 支 **444 對／0 錯**。
空本體（insns<6）不採（FootBall frame16 空本體模板群含
多種 frame／事件，正確地不觸發）；已證實槽衝突不採。
sig34 套用 2 支（Cards Proc61/138，模板群綁定 22 支全
MouseMove frame16 同形），與 §1.1 重疊、either 不重計；
價值在盲測／未來語料的通用推定。

### 1.3 Spades27 placeholder 槽推定（推定層，+1）

seg5_Proc19 arg2 placeholder 描述子（單 0 word、槽 4、無存取）。
GT：placeholder 槽證實型別 Integer **10/10**；
variant_placeholder（0,0）另為 Variant 1 例，文法區分明標；
caller 本地 Integer 變數位址形（v39 普查 Integer ByRef
187／Variant ByRef 12）為輔。合併推定填 Integer，
seg5_Proc19 合併推定完整（6 參數全 Integer 推定），
證實層不變。

### 1.4 維持未解（無新證據不灌分）

- **GroceryManager202 7 支** UDT ByRef：型別名不在 exe 內，
  Declare donor 位置 Any 推定，維持未解（不以 Any 冒充）。
- **Spades27 frmAbout_Proc6/7**：LOAD_DESC_CURRENCY_B＋
  LONG_DIV/MOD，caller 僅位址形；Long ByVal/ByRef 判別 GT
  同形證實例仍 0，維持未解。
- 證實層完整簽名維持 4,188/4,228；推定層剩未完整
  Grocery 7＋Spades 2＝9 支（量化確認）。敘述／desync
不變（77,228／77,104／0，before/after 同）。declare99 池外
樣本亦受益（Infothek 事件形狀 +7、HebrewCalendar 合併
推定 +13 等，見 quant_before/after 逐樣本 totals 差）。

## 2. Declare／Alias

本輪 patch 未動 Declare 路徑；declare99 同分母量化
before/after 逐欄相同（typed 692、strict 417、transfer
802、alias_inferred 43；證實 46.32% 天花板、含 transfer
100%、Alias 未存格式證據維持）。

## 3. IDE 可開證據（匯出 strict／TabIndex）

### 3.1 TabIndex 重複原版值證明擴充

v39 法只用標準類別 propmap，VBX 控制項 TabIndex 槽不在
表內致 4/22 檔未證實。本輪併用 `_EXP_VBX_PROP_NAMES`
（MODEL 屬性序）取 VBX 槽（`tabindex_proof_v40.py/log/json`）：匯出 FRM TabIndex
多重集與二進位解析多重集 **22/22 檔完全一致**（v39
15/22），重複值本身在二進位中精確重現 **22/22**（v39
18/22；BONDS Graph 0×2、ARCHIVER LaunchPad 8×2、
WMDREDIT List 11×2、WMORTPRO DesktopF 35×5 皆補齊）。
strict 失敗 22 項全數證實為原版值、非匯出生成/改值。
原版值保留不重編號；IDE 載入容忍度未測。

### 3.2 匯出覆蓋擴大 298→355 支

新增 v37/v38/v39 盲測 VB1–3 共 57 支同口徑匯出
（`export_validate_v40.py`、`exports_v40_new57/`，
errors []）：strict **468,858/468,865**（180 種，失敗 7：
frm_tabindex_unique 3 檔 GLVIDEO Form1/2/3、boolean
Cancel=1、保留名 Next、enum DragMode=FRX 參照、mak tail
各 1）、roundtrip 55,584/55,588、IDE 風險 25
（tabindex_dup 15／passwordchar_unquoted 6／
contextual_name 3／reserved_name 1）。GLVIDEO 3 檔
TabIndex 多重集與二進位解析完全一致（`tabindex_glvideo_v40.py/log`，
dup 96×3、71×16、74×17、20×9 等皆原版值）。
合併 355 支 strict **2,757,881/2,757,910**（失敗 29：
TabIndex 25 全證實原版值＋其他 4）、roundtrip
351,713/351,739。v39 的 298 支本輪未重跑（本輪解碼器
僅簽名推定層＋blocker 文字變更、匯出路徑未動，合併
總數分批明標）。
**IDE 實開未測**不宣稱可開；WinBattleship VB1 表單配對、
PasswordChar 未加引號等風險盤點維持 v39。

## 4. WinLite token 文法再攻（全否證，維持僅偵測）

`winlite_probe_v40.py/log`，判準消耗全部輸入（容許尾 ≤16B）
且輸出恰等 declared（seg2 14,837→24,128、seg3 6,104→52,668）：

- **PKZIP Reduce（method 2–5）**：串流包入 zip 以 unzip
  6.00 實解，rc=81（unsupported method）無輸出，工具不支援，
  無法實證；Shrink/Implode 包裝實解 invalid data 再確認。
  Reduce 自寫解碼器無驗證樣本，未做（不以未驗證實作宣稱否證）。
- **LZHUF/lh1 家族 adaptive Huffman LZSS 網格**
  （window 11–13／F 18,60／threshold 2,3／MSB,LSB／
  offset 0–1）：exact **0/48×2 segment**。
  自寫編碼器 roundtrip 驗證實作內部一致（literal 往返
  MSB/LSB 皆正確），非原版 lh1 樣本驗證，否證強度受限明標；
  lh1 原版 p_code 位置表未重現。
- **adaptive Huffman-only**：exact **0/10×2**（輸入耗盡
  未達 declared）。
- seg3 triplet 統計：對齊 triplet 以 07 06 01 旋轉形為主
  （141/2,034）、distinct 1,786/2,034，mod3 三欄分布
  相近，週期在序列層而非欄位層。
- DIET 無規格／樣本未測明標。loader/Armor 僅靜態盤點，
  不模擬解密、不執行。`winlite_layout` blocker 已同步本輪
  否證（patch 內），維持僅偵測。

## 5. 測試／回歸

- `test_ide_v40.py`：**20 PASS／0 FAIL**（孤兒形狀
  frame8/16/20、模板同一性、空本體模板不採、placeholder、
  frmAbout 維持未解、WinLite 僅偵測、totals 計數）。
- 量化回歸：sig34 statements/restored/desync
  77,228/77,104/0 before/after 相同；證實層 4,188 不變；
  declare99 逐欄相同；逐樣本 totals 差僅推定層計數與
  新增 template 欄位。
- patch 套用驗證：`verify/` 套回 backup_v39 與工作副本
  逐位元一致（decoder 7 hunks、gui 空 diff）。
- `test_decoder_v40.py`（主目錄 test_decoder.py 複本，
  BASE 路徑已調整）本輪**未執行**：執行環境對該次工具
  結果發出 execution-risk 安全通知，依通知不執行其內容；
  回歸證據以上述量化同分母對照＋test_ide 為準，整合時
  建議補跑。
GUI 副本未改：GUI 不顯示程序簽名推定欄位（grep 無
sig_full/inferred 顯示路徑），推定來源文字已在解碼器
signature.source 揭露，`patch_gui.diff` 為空檔。
Windows 真機 GUI 未測；IDE 實開未測。

## 6. 未解／推定／跳過

- 完整簽名證實未完整 40 支維持；推定層剩 9 支
  （Grocery UDT 7、Spades frmAbout 2）。
- frame16 孤兒推定假陽性風險 1/140（DragDrop 陣列形）明標。
- Declare 證實天花板 46.32%、Alias 未存格式證據維持。
- TabIndex 重複／PasswordChar IDE 容忍度未解。
- WinLite 文法未解僅偵測；Reduce 工具不支援、DIET 未測。
- **IDE 實開未測**；Windows 真機 GUI 未測。

## 7. 檔案

`vb1_decoder.py`／`vb1_gui.py`（工作副本）、
`patch_decoder.diff`、`patch_gui.diff`（空）、
`quant_sig_v40.py`、`quant_before/after.json/log`、
`quant_v40_summary.json`、`gt_census_v40.py/log/json`、
`gt_access_v40.py/log/json`、`analyze_targets_v40.py`、
`analyze_cf_after.log`、`analyze_sp_after.log`、
`tabindex_proof_v40.py/log/json`、`export_validate_v40.py`、
`export_validate_v40_new57.json/log`、`exports_v40_new57/`、
`winlite_probe_v40.py/log`、`test_ide_v40.py/log`、`test_decoder_v40.py`（未執行，
見 §5）、`tabindex_glvideo_v40.py/log/json`、`verify/`。
