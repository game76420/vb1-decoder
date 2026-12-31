# 第三十六輪 B 路報告：完整簽名未完整 154 支

工作目錄 `~/workspace/rodents_revenge_html/tools/vb1_decoder/`，產出在 `work_v36/b_sig/`。
樣本/runtime/VBX 只靜態分析，絕不執行；未打包、未上傳；主 `vb1_decoder.py`、GUI、README 未動，整合由主線負責。

## 結論（同口徑量化 sig34 + declare99，quant_b.py）

| 指標 | 修前（v35 整合版） | 修後（本路副本） |
|---|---|---|
| 完整簽名證實 | 4,074 / 4,228 = 96.36% | **4,115 / 4,228 = 97.33%（+41）** |
| 未完整 | 154 | **113**（新增未完整 0，逐樣本退步 0） |
| nparam 未證實 | 30 | 30（不變，皆表單事件處理器未綁定，見未解） |
| 證實＋任一推定層 | 4,140 = 97.92% | 4,157 = 98.32%（推定層 66→42，多數升證實；推定仍分開計） |
| 還原敘述 / desync / 錯誤 | 76,764 / 0 / 無 | 76,764 / 0 / 無（不變） |
| Declare 型別證實（typed） | 692 / 1,494 = 46.32% | 692 / 1,494 = 46.32%（不變，天花板維持） |
| Declare strict / 零參數 | 417 / 77 | 417 / 77 |
| Declare 含 transfer 推定 | 1,493 = 99.93% | 1,493 = 99.93%（剩 MultiLabel ParseString 1 支，推定衝突揭露維持） |
| Declare 已分類位置 | 1,864 / 3,737 | 1,864 / 3,737 |
| 呼叫點 solver unique/multi/none | 3,696 / 26 / 4 | 3,696 / 26 / 4 |

未完整 113 支分布：Spades27 23、Measures11 20、FootBall10 16、GroceryManager202 16、CardsMore25 14、GradeBook302 9、ViaPrint 4、WinBond31a 4、PrintSwitch13 2、其餘 5 支各 1。kind+nparam 證實僅型別未證實 83 支（tile 74 + 無 tile 9），nparam 未證實 30 支；42 支有推定層完整、71 支連推定都不完整。

## 154 支分類（普查 census_v36.json，v35 本體）

- tile/scan 已證實參數數、型別未證實 115 支，未證實槽 157：未存取 123、LOAD_LOCAL_LONG 單獨 29、LONG+STORE_LOCAL_WORD_C 3、LOAD_LOCAL_FAR_DWORD 2，全槽寬 4。
- 無 frame_offsets 39 支：nparam 未證實 30（frame 4/8/16/20，呼叫 nargs 全空）、nparam 證實 9。
- 99 支無直呼叫 nargs；呼叫端標記可分段者未證實槽僅 24 且多為歧義標記。

## 本輪實質修正（通用證據來源，非樣本專用）

### 1. 間接呼叫納入呼叫端證據
v35 以前 call_nargs/呼叫端標記僅收直呼叫 token；間接呼叫（CALL_PROC_C 等）目標已由 `indirect_map` 解析（模板初值對到描述子 + w7 nargs 驗證，見 `_vb23_id2_indirect_map`），本輪一併納入 nargs 與標記收集。嚴格升級條件不變（plain 描述子 + 槽寬/存取一致 + 標記唯一）。

### 2. 參數描述子 DESC 存取上下文分類（新證據來源）
參數描述子 operand 亦以 DESC mnemonic 存取（LOAD_DESC_C 等），v35 以前未納入（未存取槽主因之一：Measures11 等模組參數只以 DESC 形存取）。分類規則 GT 驗證（sig34 full 程序、描述子 operand 以模板 frame word 唯一對應參數 frame，`analyze_desc2.py`）：**85 槽分類全對、0 誤判**（Integer ByRef 37、String 23、Single 18、Variant ByRef 7）。
- `STORE_DESC_STRING(_B/_C)` → String（字串描述子 store dispatch，handler 證據）。
- `LOAD_DESC_C` 後繼字串上下文（LEN/LTRIM/UCASE/STR_CONCAT/STR_EQ/TEXT_WIDTH/PRINT_ITEM_STRING_SEMI/PUSH_TYPE_8008 等）→ String。
- `LOAD_DESC_C` 後繼 CALL_PROC(_C)/LOAD_LOCAL_FAR/PUSH_IMM16/LOAD_LOCAL_ADDR_C/PUSH_LOCAL_ADDR → Integer ByRef。
- `LOAD_DESC_SINGLE` → Single；`STORE_VARIANT_DESC` → Variant ByRef。
套用三處：掃描 pos 精確 operand、tile/v34 fallback 以 frame 唯一 operand 對應的通用後處理。衝突（多型別）不採。

### 3. 呼叫端標記放寬 + tile-only 嚴格升級
- 歧義標記 (None,None) 不再否決已分類標記一致者：GT 26/26（Integer ByRef 24、Variant ByRef 2，`analyze3.py`）；已分類標記須唯一且至少一處，衝突仍不採。
- tile-only（掃描未命中）程序槽寬由 frame offset 差定、tag plain（Variant/陣列存取形已分類證實，未分類槽為 LONG/FAR_DWORD 類 plain 描述子），納入嚴格升級（v35 僅掃描命中者）。

### 4. 陣列元素位址標記（描述子 tag 型別碼）
`LOAD_ARRAY_ELEM_ADDR_B` operand[1] 陣列描述子 tag 低 byte 為元素型別碼（1 Integer/2 Long/3 Single/7 String；typed 元素存取對照 tag1/3/7 全一致，`analyze4.py` GT：tag1 → Integer ByRef 12/12、tag3 → Single 8/8）。`LOAD_ARRAY_ELEM_ADDR` 恆 String 元素（tag7 全例，套用時仍驗 tag=7）。同敘述位址引數數=nargs、全呼叫站型別一致、plain 描述子、槽寬 4、存取形一致才升級；ByRef 僅 Integer 定 True，其餘 None（不冒充）。

### 5. `LOAD_LOCAL_LONG + STORE_LOCAL_WORD_C` 歸入 Integer ByRef
far 指標載入 + word 解參照存入，與既有 FAR+STORE/STRING_DEREF+STORE 同形（事件 GT STORE 類全 Integer ByRef）。

升級 41 支分布（quant 逐支比對）：GradeBook302 25→9（+16）、Measures11 30→20（+10）、GroceryManager202 22→16（+6）、Spades27 28→23（+5）、CardsMore25 16→14（+2）、NEDWORLD/ACCORD 各升 1 支清零。declare99 語料 sig_full_proven 亦多支上升、無退步（間接呼叫證據通用性佐證）。

## Declare（結論不變）
typed 46.32% 天花板、含 transfer 推定 99.93%（剩 ParseString 1 支衝突揭露）、solver none 4 支寬度語意未證實，皆維持 v35 結論；本輪證據來源未觸及 Declare 型別證實，不灌分。Alias 格式未存維持。

## 交付檔案
- `patch_decoder.diff`（315 行，a/vb1_decoder.py → b/vb1_decoder.py，對 v35 主檔；已驗證套用到備份副本與工作副本逐位元一致）
- `vb1_decoder.py` 工作副本 SHA-256 `a85064853ce008851647f3dbfe3d095ae9671b11f07b21fa39146d4f7a030595`
- `backup_v35_decoder.py` 備份 SHA-256 `278348c7ca4e77df9e0e39c1dd45ad4e5716231d873e8757704004bb96cef320`（與主檔相同，主檔未動）
- `patch_decoder.diff` SHA-256 `3f908b2b4e70a4b741acbaf0571ca7e246ca9d4bd4378671a830c9c7a18d3a8e`
- `quant_before.json/.log`（v35）、`quant_after.json/.log`、`census_v36.json/.log`、`analyze_*.py/.log`、`classify_v36.log`、`edit_patch.py`

## 測試
`test_decoder.py`（路徑調整副本，對工作副本解碼器）：**254 PASS / 0 FAIL，ALL PASS，EXIT:0**（`test_after.log`）。

## 未解
- 未完整 113 支：nparam 未證實 30 支全為表單事件處理器未綁定（FootBall10 空 Mouse 形 4 參數 14 支、CardsMore25 Bizcard 等；事件綁定屬表單解析，形狀推定仍分開計，不升級證實）。
- 型別未證實 83 支：未存取參數（無呼叫/無 DESC 存取）、LOAD_LOCAL_LONG 轉傳歧義、LOAD_DESC_C 後繼 RUNTIME_CALL_FRAME（Measures11 轉傳 runtime 框，型別證據不在本 exe 內）、LOAD_DESC_CURRENCY_B（Long/Currency 歧義，GT 僅 1 例不採）。
- Declare 天花板/Alias/solver 4 支如上。
- Windows 真機 GUI 未測（本路未改 GUI）。
