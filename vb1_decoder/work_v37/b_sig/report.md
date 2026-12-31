# VB 解碼器第三十七輪 B 路報告（完整簽名／Declare）

日期：2026-12-31。工作副本 `work_v37/b_sig/vb1_decoder.py`，
未改根目錄（根目錄與 `work_v37/backup_v36_decoder.py` SHA-256
同為 `c22411e6…44f`，本路結束時複查一致）。
樣本／runtime 只靜態分析，未執行、未打包、未上傳。
證實與推定分開計；全部通用規則，無樣本專用模板
（Declare 轉移規格修正一項除外，屬既有 donor 規格表更正）。

## 結論（quant 前後同分母，`quant_b.py`）

簽名口徑：main31＋v22blind21 中 VB2/VB3 共 34 支；
Declare 口徑：plan147 中 VB2/VB3 共 99 支。

| 指標 | v36（quant_before） | v37 B 路（quant_after） |
|---|---|---|
| 完整簽名證實 | 4,115 / 4,228 = 97.33% | **4,164 / 4,228 = 98.49%**（+49 支） |
| 未完整 | 113 | **64**（新退步 0 支） |
| 證實＋任一推定層（either4） | 4,157 / 4,228 = 98.32% | 4,171 / 4,228 = 98.65% |
| 敘述／還原／desync | 77,228／76,764／0 | 77,228／76,764／0（不變） |
| Declare 型別證實 | 692 / 1,494 = 46.32% | 692 / 1,494 = 46.32%（天花板不變） |
| Declare 含 transfer 推定 | 1,493 / 1,494 = 99.93% | **1,494 / 1,494 = 100%**（remaining 0） |
| Declare 已分類位置 | 1,864 / 3,737 | 1,864 / 3,737（不變） |
| 呼叫點 solver unique/multi/none | 3,696／26／4 | 3,696／26／4（不變） |

test_decoder：**254 PASS／0 FAIL，ALL PASS，EXIT:0**
（`test_after.log`，與 v36 相同）。

## 未完整 113 支分類（分析）

未證實參數槽共 192。主要群組：nparam 未證實 84 槽／30 支；
tile 程序 `LOAD_DESC_C -> RUNTIME_CALL_FRAME` 17 槽
（Measures11 Declare wrapper 轉傳）；陣列參數只以
`LOAD_ARRAY_ELEM_ADDR_B` 存取 15 槽；無 tile 無存取 11 槽；
tile `LOAD_LOCAL_LONG -> CALL_PROC` 11 槽；tile 無存取 11 槽；
`LOAD_DESC_CURRENCY_B` 5 槽（Spades27）；其餘 DESC／陣列長尾。

nparam 未證實 30 支多為未綁定表單事件處理器
（FootBall10 空 Mouse 形 16 支、CardsMore25 11 支等）。
查證（`analyze_forms.log`／`analyze_tail.log`）：多數程序的
`desc_off+1` 不在 RCDATA 控制項事件尾段中，屬孤兒／已刪除
控制項的處理器，exe 內無綁定證據；不以 frame 形狀升級證實，
事件形狀推定維持分開計。本輪此群 0 支升級，仍為主要未解。

## 本輪實質修正（證據與 GT）

1. **陣列參數描述子 tag 型別碼**：參數陣列描述子模板
   `[frame, dims, 0xC5xx]`，tag 低 byte 為型別碼
   （1=Integer、2=Long、3=Single、7=String）。
   v35 只收 C501–C504，String 陣列 C507 被當 plain 描述子，
   是 Measures11／GradeBook302／GroceryManager202 未完整主因。
   證據：typed 陣列存取與 tag 全一致
   （`LOAD_ARRAY_ELEM_ADDR_B` tag 分布 {1:138, 3:23, 7:7, 2:2}；
   `STORE_ARRAY_STRING` 7/7 為 tag7；Long typed 5/5 為 tag2；
   Single 形為 tag3），加上 v36 呼叫端 tag GT
   （tag1 Integer 12/12、tag3 Single 8/8）。
   實作：`_VB35_ARRAY_TAGS` 加 C507；scan 套用時 tag 型別碼
   加入 typed 集合唯一才分類；另加後處理涵蓋 tile-only／
   掃描未分類／無 tile 全陣列參數（描述子 operand 唯一對應
   frame、dims 1–8、唯一 (dims,tag)、typed 存取一致或無）。
   Variant 元素存取為泛用轉換，不作元素型別證據
   （GradeBook302 seg7_Proc0/1/21 因此解出）。
   C505/C506/C508 無 GT 不收：曾收形狀造成
   GroceryManager202 seg4_Proc21 掃描退步，已收斂並重跑
   確認新退步 0 支。

2. **DESC 上下文擴充（語意規則）**：
   `LOAD_DESC_C -> STORE_DESC_STRING_B/C` 與
   `LOAD_DESC_C -> FILECOPY_STMT` 歸 String
   （描述子直存字串描述子／FileCopy 末引數，雙字串引數）。
   負結果（有反例，未採）：`LOAD_DESC_C -> CALL_PROC_C`
   GT Integer 23/23、`-> CALL_PROC` 17/17、`-> LOAD_DESC_C`
   11/11、`-> LOAD_LOCAL_INT` 2/2，但 GradeBook302
   seg4_Proc11（FileCopy 雙 String）與 seg8_Proc7（String
   參數）為反例，不加入。`LOAD_DESC_C -> RUNTIME_CALL_FRAME`
   17 槽、`-> LOAD_DESC_FARREF_C` 4 槽無 GT，未採。

3. **placeholder 標記嚴格升級**：plain 描述子 frame word 為 0
   的 `placeholder` tag 原被嚴格標記升級排除；放寬允許
   `None` 與 `placeholder`（仍排除 variant/array placeholder）。
   標記規則 GT 沿用 v35（Integer 681/681、String 495/495、
   Object 202/202、Single 42/42）。

4. **無 tile 呼叫端標記嚴格升級**：nparam 證實、call_nargs
   相符、引數框 = 4×nparam、槽寬 4、標記型別唯一
   （歧義標記不否決）、存取形一致或無存取，只允許
   Integer ByRef／String ByVal／Single ByVal／Object／
   Long ByVal／Variant ByRef。解 CardsMore25 Bizcard_Proc1/2/116、
   ViaPrint seg5_Proc3/12、PrintInform_Proc5/6 等。
   誠實揭露：sig34 全程序中「full 且無 tile」者 0 支，
   此放寬無直接 GT，靠標記規則本身的 v35 GT 支撐。

5. **參數轉傳證實（雙向、迭代）**：呼叫敘述引數分段中，
   呼叫端標記＋`LOAD_LOCAL_LONG` 直傳呼叫端參數描述子，
   總數 = nargs = 被呼叫端 nparam 證實；編譯器型別不符會插
   轉換／temp，無轉換直傳表示兩端型別／ByRef 相等。
   GT（`analyze_gt.log`）：呼叫端證實型別 = 被呼叫端證實
   型別 36/36 處（Integer ByRef 31、String ByVal 5）；
   事件參數轉傳 24 處一致（Integer 18、Single 6）。
   守衛：槽寬 4、tag plain/placeholder、非陣列、存取形一致、
   全部轉傳站候選唯一、被呼叫端標記不衝突、標記與已證實
   型別衝突時該站分段不可靠跳過；迭代至不變（最多 6 輪）。
   GroceryManager202 seg4_Proc4 的 Variant 標記衝突被守衛
   正確擋下，未誤升。

6. **Declare ParseString 衝突查證**（`analyze_parsestring.log`）：
   MultiLabel `QPRO200.DLL ParseString` 舊 transfer spec
   `l4,S4,S4`（ByVal String×2）與呼叫點證據衝突：
   呼叫點以 `LOAD_DESC_REF` 傳字串描述子參照、無字串 fixup，
   公開原型 `ParseString$(CurPos&, Work$, delimit$)` 的
   `Work$`／`delimit$` 無 ByVal 應為 ByRef String。
   spec 更正為 `l4,s4,s4`。此為 transfer **推定**修正，
   非證實升級：Declare typed 維持 692/1,494 = 46.32%，
   含 transfer 推定 1,493 → 1,494/1,494 = 100%。

## 剩餘未完整 64 支

- nparam 未證實 30 支（FootBall10 16、CardsMore25 11、
  GroceryManager202 1、HANGEM.EXE 1、AMAZONS.EXE 1）：
  孤兒事件處理器，exe 內無綁定證據。
- kind＋nparam 證實、僅型別未證實 34 支，未證實槽 125：
  Measures11 16（DESC runtime/FARREF_C wrapper 轉傳，
  型別證據不在本 exe 內或屬 Declare 推定鏈）、
  GroceryManager202 7、Spades27 8（含 `LOAD_DESC_CURRENCY_B`
  Long/Currency 歧義）、GradeBook302 2、3DXWD.EXE 1。
- 無存取／無呼叫參數無證據來源，維持未解。

## 未解／邊界

- Declare typed 46.32% 為天花板（型別不在 exe 內）；
  Alias 格式未存，維持 v36 結論。
- 本路未改 GUI；Windows 真機 GUI 未測。
- 效能：轉傳區塊已加 maps／param_access／模板 words 快取；
  quant_after 全程約 405 秒（與其他 lane 共用 CPU，
  非單獨計時）。

## 交付檔案

- `vb1_decoder.py` 工作副本，SHA-256
  `c2dd4f1897b1e0e1f79ab752628864783bcdfc3817570c41d57a61ec70c58b38`
- `patch_decoder.diff`（相對 `work_v37/backup_v36_decoder.py`，
  528 行，SHA-256
  `b0d4d77b8f52a454fc8fba89dcb834f2a0114dda71fb5ee67b59844a0a8a83b4`；
  已驗證套用到備份副本後與工作副本逐位元一致）
- `quant_before.json/.log`、`quant_after.json/.log`
- `test_decoder.py`（複製自 work_v36/b_sig）、`test_after.log`
- 分析腳本與 log：`analyze_forms`、`analyze_tail`、
  `analyze_gt`、`analyze_parsestring`、`analyze_slots`、
  `analyze_regress`、`edit_patch.py`、`edit_patch2.py`、
  `edit_patch3.py`、`quant_b.py`、`census_v37.py`
