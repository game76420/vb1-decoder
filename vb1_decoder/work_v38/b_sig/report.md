# 第三十八輪 B 路（簽名／Declare）報告

基線：主程式 v37 整合版（`backup_v37_decoder.py`，SHA-256 `e9c7d2b1db6375a5e76c14890d1152ebfd18ef11ce7f55625afb93138429a706`）。
所有修改只在 `work_v38/b_sig/vb1_decoder.py`，未動主程式；交付 `patch_decoder.diff`（5 hunks）。
樣本／runtime 只靜態分析，未執行。

注意：v37 B 路 `quant_after.json` 的解碼器 SHA（`c2dd4f18…`）與整合後主程式（`e9c7d2b1…`）不同，
整合版敘述還原已是 77,098（v37 量化時 76,764）、Declare positions_typed 1,861／unique 3,695／multi 27
（v37 量化時 1,864／3,696／26，差異全在 QDialer，非本輪 patch 造成；已以備份版同口徑重跑量化證實）。
下表前後對照皆以整合版備份為基線同分母重跑（`quant_before.json` vs `quant_after.json`）。

## 量化（同分母：sig34 = main31＋v22blind21 VB2/VB3；declare99 = plan147 VB2/VB3）

| 指標 | 基線 v37 整合版 | 本輪 patch | 差 |
|---|---|---|---|
| 完整簽名證實 | 4,164 / 4,228 = 98.49% | **4,188 / 4,228 = 99.05%** | **+24 支** |
| 未完整 | 64 | **40** | −24（新退步 0） |
| 證實＋任一推定層 either4 | 4,171 / 4,228 = 98.65% | 4,188 / 4,228 = 99.05% | +17（推定層新增 0，原推定支全轉證實） |
| 敘述／還原／desync | 77,228／77,098／0 | 77,228／77,098／0 | 不變 |
| Declare 型別證實 | 692 / 1,494 = 46.32% | 692 / 1,494 = 46.32% | 不變（天花板，見下） |
| Declare 含 transfer 推定 | 1,494 / 1,494 = 100% | 1,494 / 1,494 = 100% | 不變 |
| Declare 已分類位置 | 1,861 / 3,737 | 1,861 / 3,737 | 不變 |
| Declare 呼叫點 solver unique/multi/none | 3,695／27／4 | 3,695／27／4 | 不變 |
| test_decoder | 253 PASS／1 FAIL | 253 PASS／1 FAIL | 同一 FAIL（第十三輪 E bare 字面值守衛，整合版既有，非本輪引入；v37 報告的 254 PASS 為整合前數字） |

新完整 24 支：Measures11 16（seg5_Proc2/3/10/11/14/16/18/19/22/25/27/28/30/36/41/43，468/468 全完整）、
Spades27 5（seg5_Proc16、seg7_Proc9、seg8_Proc2、seg13_Proc0、frmTabDlg_Proc0）、
GradeBook302 2（seg4_Proc11、seg5_Proc19，598/598 全完整）、3DXWD.EXE 1（Message_Proc4，141/141 全完整）。

型別更正（支數不增、誠實揭露）：Measures11 seg5_Proc35 arg1、seg5_Proc42 arg1 由舊標 Integer ByRef
更正為 String ByVal。舊證實是循環誤證——唯一 marker 來源是 seg5_Proc36/43 以 `LOAD_DESC_C`
轉傳自身未證實 arg1，而 v32 marker 表把 `LOAD_DESC_C` 一律作 Integer ByRef；本體把該參數以
`LOAD_DESC_C+RUNTIME_CALL_FRAME` 直達 Declare 字串位置，與同程序 arg2 String 完全同形，
真 Integer 轉字串會插 `COERCE_VARIANT_STRING_C+STRING_OP`（對照 seg5_Proc17 arg2 Integer）。

## 實質修正（5 項，皆證實層）

1. **DESC 上下文：`LOAD_DESC_C + RUNTIME_CALL_FRAME` ⇒ String ByVal**
   （`_vb36_desc_classify`）。描述子直達 Declare 字串引數框 fixup；非 String 參數傳 ByVal String
   會先轉換物化 temp，不直達此形；ByRef String 存取形為 `LOAD_DESC_FARREF_C`，故定 ByVal。
   sig34 GT：已證實槽 String ByVal 9/9（另 2 槽即上述循環誤證）。解 Measures11 10 支＋Spades27 seg8_Proc2，
   並更正 Proc35/42 型別。分類在 scan 階段先於 caller strict upgrade 執行，strict 只處理未 proven 槽，不覆蓋。
2. **DESC 上下文：`LOAD_DESC_C + LOAD_DESC_C + (FILECOPY_STMT|STR_EQ|STR_NE|STR_CONCAT)` 首運算元 ⇒ String ByVal**。
   `_vb36_desc_classify` 改吃 triples `(mn,next,next2)`，兩處收集端（scan `_desc_acc36`、後處理 `_byop36`）同步。
   GT String 1/1；解 GradeBook302 seg4_Proc11（FileCopy 首引數）。
3. **轉傳擴充：`LOAD_DESC_C` 參數描述子直傳**。轉傳 segmentation 原只認 `LOAD_LOCAL_LONG`；
   現 `LOAD_DESC_C` 且 operand template frame ∈ caller 參數 frames 時作 fwd arg，非參數描述子維持 marker。
   GT：兩端證實 183/183 型別/ByRef 相等（全 Integer ByRef）；String 轉傳例 Measures11 seg5_Proc22/25→24。
   解 Spades27 seg5_Proc16、Measures11 seg5_Proc11/19/22/25/36/43（鏈式迭代）。
   不採「caller-param `LOAD_DESC_C` marker 全改歧義」：模擬顯示 Spades27 seg5_Proc31/33/34/35 arg5、
   seg5_Proc34 arg7 會失去唯一證據誠實降級，淨損失。
4. **caller marker：`LOAD_DESC_REF` ⇒ String ByVal**（`_VB32_CALLER_MARKERS`）。
   全域/模組 String 變數描述子直傳；sig34 分段 GT String ByVal 20/20，未證實站點 42 處集中
   GradeBook302 seg5_Proc19（37 處）與 3DXWD Message_Proc4 arg2；加入後既有分段位置型別集合零變化。
   解 GradeBook302 seg5_Proc19、3DXWD Message_Proc4。
5. **caller marker：`ARG_FRAME_STORE_B` 前置擴充**（`_vb32_caller_markers`）。
   前置 `LOAD_DESC_DWORD`/`QBCOLOR_FN`/`COERCE_VARIANT_LONG`/`PUSH_LONG_CONST` ⇒ Long ByVal
   （Long 值直存引數框槽；Currency ByVal 槽寬 8 不符 slot4；sig34 未證實站點全在 Spades27 三個 Long 槽、無反例）；
   前置 `COERCE_VARIANT_INT` ⇒ Integer ByRef（GT 14/14）。
   解 Spades27 seg7_Proc9 arg6、seg13_Proc0 arg2、frmTabDlg_Proc0 arg3
   （三槽本體 `LOAD_DESC_CURRENCY_B` 8B 描述子存取原判 Long/Currency 歧義，呼叫端值形定案 Long）。

## 剩餘未完整 40 支

- **nparam 未證實 30 支**（CardsMore25 11、FootBall10 16、GroceryManager202 frmGroceryManager_Proc18 1、
  HANGEM.EXE 1、AMAZONS.EXE 1）：孤兒／已刪除控制項事件處理器，exe 內無綁定證據。
  descriptor census：w6=0x801（FootBall10）、w7 frame 僅 4/8/16/20、w7 低 byte 恆 0x34；
  事件 GT frame/4=nparam 全數成立（450/197/93/52/19），但空本體無存取、型別無證據
  （frame16 有 Mouse／DragDrop+Index 等多形），升級 nparam 不增完整證實，**不以形狀升級證實**，維持未解。
- **型別未證實 10 支**：
  - GroceryManager202 7 支（seg4_Proc2/13/22/32/40/45/46）：未證實槽以 `LOAD_LOCAL_LONG` 轉傳至
    VmxGet/VmxOpen 等 Declare 位置；本樣本 Declare arg_types 全 Any 推定、transfer 來源 C（VB1 donor），
    只能作推定層（Declare 轉傳推定）不能證實。本輪未實作推定層（either4 已無新增空間需求且須先 GT 驗證），列未解候選。
  - Spades27 seg5_Proc19 arg2：placeholder、無存取；caller `LOAD_LOCAL_ADDR_C` operand 為本地 Integer 變數，
    GT 本地 Integer 變數傳入 callee 為 Integer 191／Variant 12，歧義不升級。
  - Spades27 frmAbout_Proc6/7 arg1：caller operand 僅 `STORE_LOCAL_DWORD_DESC`（本地 Long 變數）以
    `LOAD_LOCAL_ADDR_C` 傳入；Long ByVal/ByRef 無判別證據，不升級。

## Declare／Alias（天花板維持，無新證據不升級）

- 型別證實 692/1,494 = 46.32% 為天花板：未 typed 者型別不在 exe 內（無呼叫點或 Any/UDT 位置）。
  9 樣本 declares dump 佐證：125 支中 typed 75、untyped 50 且 **50/50 全為無呼叫點**。
  solver multi 27／none 4 為呼叫點對齊多解/無解，不影響 typed 支數（typed 由位置分類決定），本輪未改 tracker。
- Alias：`alias_stored=False` 結論維持（池記錄 `[len][name][link][00]` 無第二名欄、ext 無 Alias 指標欄）；
  `alias_inferred_vb_name` 43/1,494 為 VB1 donor 推定，不渲染 Alias 子句。本輪無新格式證據，不擴充。

## 交付檔案（work_v38/b_sig/）

- `patch_decoder.diff`（SHA-256 `40f5dc86c3914326adfdbf591d0b05d3ddaaa760f19ff0b2fb81d556e16e6d56`）：
  相對 v37 整合版主程式的 unified diff（a/b 標籤）；已驗證套用到備份副本後與工作副本逐位元一致。
- `vb1_decoder.py`（工作副本，SHA-256 `98571e05066941f63e66a329ab379313b84734b038d7cdc86c7672f22f570fa0`）
- `quant_before.json`／`quant_after.json`（同分母量化）、`quant_b.py`
- 研究腳本與 census：`census_sig34.json`（sig34 全程序 dump）、`analyze_*.py/.log`、`remaining64.json`、
  `edit_patch.py`／`edit_patch2.py`（patch 產生腳本）、`quick_check.py`、`check_qdialer.py`
- `debug_decoder.py` 為分析專用 instrumented 版，**不可進 patch**。

未測：Windows 真機 GUI；整合 lane 套 patch 後須重跑全語料量化確認與其他 lane 無衝突。
