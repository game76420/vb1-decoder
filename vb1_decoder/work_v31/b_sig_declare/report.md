# 第三十一輪 B 路（完整簽名 / Declare）報告

原則：樣本 / runtime / VBX 只靜態分析，絕不執行、不打包、不上傳；
證據分級不灌分，推定明標並與證實分開計。根目錄解碼器未動，
只改子目錄副本 `vb1_decoder.py`。

## 量化（同口徑：sig34 = 主31+盲21 VB2/VB3；declare99 = plan147 VB2/VB3）

量化檔：`quant_before.json`（相對 `work_v31/backup_v30_decoder.py`）、
`quant_after.json`（本路副本），腳本 `quant_v31.py`。

### 完整簽名（分母 4,228 支）

| 項目 | 修前 | 修後 |
|---|---|---|
| 完整簽名證實 | 3,845（90.94%） | **3,846（90.96%）** |
| 未完整 | 383 | 382 |
| 推定層（去重，v27 本地運算元 26 / v29 呼叫端標記 29 / v30 事件形狀 31） | 任一層 71 | 任一層 71（不變） |
| 證實 + 任一推定層 | 3,916（92.62%） | 3,917（92.65%） |
| statements / restored / desync | 76,975 / 76,302 / 0 | 76,975 / 76,302 / 0（不變） |

- 證實 +1：GroceryManager202 `seg14_Proc11`（tile 完整、LONG 槽
  後繼上下文新規則定型，見下）。sig34 外的 declare99 樣本亦有
  證實增加（BioBase +3、TurboThought +1、WindowsMailManager +2、
  WavSorter +2、Cloner +4），不計入上表分母。
- 逐樣本比對無回歸；推定層計數下降處（Cloner、WindowsMailManager）
  皆因該支升級為證實，非遺失。

### Declare（分母 1,494 支）

| 項目 | 修前 | 修後 |
|---|---|---|
| 型別證實（typed_complete） | 650（43.51%） | 650（43.51%，不變） |
| 嚴格證實 | 398 | 398 |
| 轉移推定（A142/B77/C85/D498/E22→E28） | 824 | **830** |
| 證實或轉移推定 | 1,474（98.66%） | **1,480（99.06%）** |
| 兩者皆無（剩餘第三方 DLL） | 20 | **14** |
| nargs 推定 | 90 | 92 |
| Alias 推定 | 44 | 44（格式未存結論不變，不渲染 Alias 子句） |
| 引數名推定 | 373 | 379 |
| 呼叫點寬度解（unique/multi/none） | 3,480/26/1 | 3,480/26/1（不變） |

型別證實率未動：本輪新增皆為 E 層公開原型轉移推定，不冒充證實。

## 本輪修改

### 1. 簽名：LONG 槽後繼上下文擴充（證實層）

`_VB28_STRING_CTX` 增單一字串引數函數 / 字串引數框標記
（UCASE_FN、LCASE_FN、LTRIM_FN、ASC_FN、TEXT_WIDTH_FN、
TEXT_HEIGHT_FN、SHELL_FN、LOAD_PICTURE_FN、
LOAD_LOCAL_VARIANT_ADDR），與既有 LEN_FN/RTRIM_FN 同語意類：
`LOAD_LOCAL_LONG` 緊跟其後，棧頂即其引數，型別轉換會先插
轉換 mnemonic 不會直達。新增 `_VB31_LONG_CTX`
（TAG_LONG、STR_LONG_FN、ABS_LONG、SGN_LONG_B、
PRINT_ITEM_LONG_B）為 TAG_STRING 定 String 之對偶，
`_vb28_classify_param` 與 `_vb30_shape_classify` 共用。

普查驗證（`census_tpl.py` / `census_tpl.json`，6 樣本
綁定事件 + tile 證實參數 446 列）：`LOAD_LOCAL_LONG` 單獨
存取形 29 列全為 String ByVal，後繼 UCASE_FN 10、
LOAD_LOCAL_VARIANT_ADDR 3、既有 ctx 15、CALL_PROC 1
（歧義不採）。Long 上下文在普查中無 ground truth 列，
依語意對偶採入並明標於程式註解。

### 2. Declare：E 層公開原型轉移 +6 條（推定層）

皆過既有守衛（nargs / frame 寬 / 本樣本部分型別不衝突），
引數名一併推定入表：

- `qpro200|deletet|3` = A4,I2,I2（Array, Elsize, Numels）
- `qpro200|parsestring|3` = l4,S4,S4（CurPos, Work, delimit）；
  nargs 由表推定。**差異明標**：公開形回傳 String，本樣本
  回傳為 Variant（推定），僅引數型別套用、回傳不改。
  來源：公開 VB 宣告清單（QuickPak for Windows qpro200.dll）
  https://community.spiceworks.com/t/sax-basic/883213
- `pvcsvmw|pvcscreatearchive|6` = S4,S4,S4,S4,S4,L4；nargs 由表推定
- `pvcsvmw|pvcsgetuserinfo|5` = S4,I2,S4,I2,i2
- `pvcsvmw|pvcsputrevision|12` = I2,S4×8,S4,I2,L4
  來源：官方 PVCS DTK 原型
  https://help.serena.com/doc_center/pvcs/ver8_1_1/dtk.pdf
  ARCHIVEHANDLE 依既有 B 層 donor 慣例作 Integer、
  PVCS_FLAGS 作 Long、char* 作 ByVal String
  （extAttribute 緩衝亦同，為慣例推定非本樣本證實）。
- `getwlst|getwindowlist|3` = I2,i2,I2（hWndArray, nArrayMax, nMode）：
  公開原型 (hWndArray As Integer, ByVal nArrayMax%, ByVal nMode%)
  寬 [4,2,2] 與本樣本呼叫端寬 [2,4,2] 衝突，判為作者宣告
  變體（首引數 ByVal、次引數 ByRef），依公開語意型別皆
  Integer + 本樣本寬度守衛作 E 層變體形推定。
  來源：http://annex.retroarchive.org/cdrom/chst-win-01/SOURCE/GETWLST/GETWLST.TXT

## 查證未採（負結果）

- **heap 模板參數描述子周邊型別碼**：普查 446 列 ground truth，
  operand 周邊 ±16 bytes 各 word/byte 對 (型別, ByRef) 純度最高
  80%（-14w，151 鍵，過擬合偏移量），無可用的直接型別編碼；
  不實作。
- **空處理器事件形狀推定**（放寬 v30 disc≥1）：以 tile 證實
  user proc 模擬誤判，n=4 形狀 18 假 / 2 真、n=1 66 假 / 141 真，
  誤判率過高，不放寬。未完整 382 支中空處理器仍為主體，
  需表單事件綁定（他路）或新證據來源。
- **描述子 word 事件編碼**：w4/w5/w20/w25 對事件名 / 綁定狀態
  皆不純（複核 v30 結論）。
- **donor 擴池**：v29/v30 盲測量化檔中查無剩餘 Declare 名稱命中。
- 其餘剩餘 14 支公開原型搜尋無足夠證據，不以名稱猜測：
  PrinterDialog（PrintEnv.DLL）、PrinterPort（vbprint.dll，
  公開函數清單版本未含此函數）、EnumWins / SortT / SortT2 /
  Find（QPRO200，僅匯出名可確認；SortT2 本樣本寬度雖齊，
  以自身證據入表屬循環計分，不採）、Jlongtoqwk / JQWKToLong
  （jqwk.dll）、Test / TestString（CHESS.DLL）、
  MhPeekByte / MhPokeByte（mhelp.vbx）、Stab_NED / Train_NED
  （NEDCALC.DLL，僅 DLL/匯出存在可確認）。

## 產出與驗證

- `patch_decoder.diff`（相對 `work_v31/backup_v30_decoder.py`，
  SHA-256 ab9aae33…f608e3）；已驗證套用到 backup 副本與本路
  `vb1_decoder.py`（SHA-256 64b7f52f…bd44）逐位元組一致。
- `quant_before.json` / `quant_after.json` + log 同口徑量化如上。
- `census_tpl.py` / `census_tpl.json` / `census_tpl.log` 普查證據。
- 測試：`test_decoder_v31.py`（根目錄 test_decoder.py 改指向
  本路副本）254 PASS / 0 FAIL（`test_decoder.log`）。
- 未做 Windows / IDE 真機驗證，不宣稱。
