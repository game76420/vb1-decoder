# VB 解碼器 v28 D 路：Tier B 長尾＋表單九維度

## 結論先行

- Tier B 長尾定案 19 類（下表），全 248 支還原 **411,061 → 411,602（93.63% → 93.76%，+541）**；全 227 支（排除 v27 blind 21）**390,524 → 391,051（93.72% → 93.84%，+527）**。逐支檢查：248 支無一支還原下降、分母不變、desync 全 0、errors 0；67 支有增益。
- 表單九維度（92 支同鏡像）：新鏡像等權 **82.74% → 85.78%**（pooled 82.11% → 85.36%）；保守口徑（排除本輪新子帶）**82.74%**，與修前新鏡像逐數重現；再排除 v27 子帶的 v26 保守口徑 **71.84%** 亦重現。**兩口徑並列，不擇高。**
- 重疊對 2,057 → 2,057；文字溢出 276/5,527 = 4.99% → 同。分母全不變（forms 760、instances 14,080、visual 11,412、menus 2,532、pictures 1,327）。
- 只在 `work_v28/d_tail_form/` 工作；主程式未改（SHA 見下，與修前相同）、未打包、未發布。樣本／runtime／VBX 只靜態分析，絕未執行。截圖為 Xvfb，非 Windows 真機。

## 基線與產出

| 檔案 | 修前 SHA-256 | 修後（pkg_after）SHA-256 |
|---|---|---|
| vb1_decoder.py | `62d37d1f…b3263` | `fee08fc9…c875` |
| vb1_gui.py | `537a6879…c681` | `9d6a6cad…4b0` |

- `patch_decoder.diff`（393 行）、`patch_gui.diff`（161 行）、`apply_patch_v28d.py`（套用到 pkg_before 副本 byte-identical 重現 pkg_after，已驗證）。
- 修前量化 `quant_before.json` 與 v27 整合 `quant_v27.json` 逐支比對 0 差異（同 SHA），確認基線可重現。

## Tier B 長尾定案（handler 靜態反組譯＋全 248 支語境雙證據）

| 定案 | token | 修前 reason 數 | 證據摘要 |
|---|---|---:|---|
| FILECOPY_STMT | VB2 50D7／VB3 53D7（id87） | 76 | stub id byte 0x56，鄰 Dir id86／FileDateTime id88；語境恆雙字串引數（CtDiskCopy farref 對 31 例、BioBase `FileCopy global,"BACKUP.SDB"` 與反向）；Name As 為 id106 另有定案，排除 v27 猜測 |
| OBJECT_TEMP_RELEASE | VB3 7A0A/11/18/1F/26/2D/34/3B/42/49/50（kind ax=0B..17） | 79 | 共尾 7A53：堆疊 far 物件 vtable+0x10 Release、清槽；語境恆在方法呼叫／LoadPicture 後 LOAD_DESC_FARREF 尾，編譯器暫存清理、無源碼敘述，step 消費 farref |
| RESET_STMT | VB2 35C3／VB3 3749（id128） | 69 | 無引數；語境恆在 Close／Close #n 後或程序首（FontMonster 等） |
| PRINT_FILE_MODE | VB2 54AC／VB3 6193（id130） | 65 | 恆在 Print # 設定序（檔案號／TYPE_DESC_86／FILE_PRINT_SETUP）之前，continuation 無堆疊效果，identity |
| PRINT_SPC | VB3 6138（al=61） | 63 | 同 VB2 5451 定案，al62=Tab 前一碼 |
| PRINT_ITEM_INT_B | VB2 534B／VB3 6032（al=6C） | 54 | Print frame 內整數項目（IconRmbr 40,45,50,55 序、TwoHandedSpades 陣列元素）；分隔符形未定案，渲染不加分隔符並明標 |
| SEEK_STMT | VB2 35C9／VB3 374F（id129） | 43 | 檔案號＋Long 位置（MeasurePleasure `Seek #1,5633`、FontMonster `Seek #global,var`） |
| IF_FALSE_LONG_B | VB2 3359/335C/335F／VB3 34E5 | 40 | handler pop ax/dx、or、jne 跳過標籤字，假則 si=標籤；Long 假分支非二元運算 |
| PRINT_DISPATCH→COERCE_VARIANT_SINGLE／PRINT_ITEM_VARIANT_D | VB3 1039、VB2 104B／VB2 532B | 32 | 1039/104B pop tag 跳 cs:10ae 表，語境 Variant 後接 Single 比較／PUSH_TYPE_8004；532B 語境 Print Variant 項目。另修 step 寬度：SINGLE 含 INT 子字串原誤判寬 1 |
| FILE_INPUT_VAR_D／E／B | VB2 351E、VB3 36A4（id134）；VB3 3708（id103）；VB2 3518（id124） | 30+7+16 | FILE_INPUT_SETUP..END 間 farref／陣列元素目標，同 id102/123/124/127 家族 |
| PRINT_ITEM_VARIANT_C | VB2 53A8／VB3 608F（al=71） | 23 | Print # Variant 項目（WindowsMailManager 21 例） |
| MID_ASSIGN_STMT（VB2 入口） | VB2 69F0 | 23 | pop ax 入 Mid$ 本體（69E7 xor ax 同尾，VB3 773A 對應）；堆疊 [start,length,source,target] |
| MID_ASSIGN_STMT（VB3 xor 入口） | VB3 7731 | 18 | xor ax 同尾 773B；語境四項堆疊吻合 Mid$ 指派 |
| INPUT_STRING_FN | VB2 3493（id92） | 16 | `Input$(LOF(3),#3)`、`Input$(local,#11)` 堆疊 [count,filenum] |
| DIR_FN_B | VB3 53C6（id85） | 14 | 無引數回字串存入／UCase$，同 VB2 50C6 Dir$ 變體 |
| PRINT_ITEM_CURRENCY | VB3 603F（al=87） | 6 | Print # Currency 陣列元素項目（InvestorsToolkit） |
| PRINT_ITEM_LONG_B | VB3 6039（al=6D） | 5 | RGB Long 結果後 Print 項目；分隔符形未定案明標 |
| GFX 巢狀 frame 保存／還原 | step 修正 | NO_OBJ 31→13 | MultiLabel `Line (obj.TextWidth(..), obj.TextHeight(..))` 內層 frame 覆寫外層致 `?.Line` 根因；外層已有座標或 Print frame 時堆疊，TextWidth/Line/PSet/Circle closer 後還原 |

誠實揭露（轉換而非消失）：上述 GUESS reason 合計消除約 660，但還原只 +541；其餘敘述仍因其他 reason 部分還原。且 `bare_residual_unconsumed` 179 → 223（+44）、`expr_operand_lost` +2、`digit_method_receiver_lost` +1、`underflow:mid_assign` +2——消費暫存／項目後暴露的殘留如實計入，未掩蓋。PRINT_ITEM_INT_B／LONG_B 分隔符形（逗號／分號）未定案，渲染不加分隔符。

## 修前／修後量化

| 集合 | 修前 | 修後 | 變化 |
|---|---|---|---|
| 全 248 | 411,061/439,011 = 93.63% | 411,602/439,011 = 93.76% | +541 |
| 全 227（排 v27 blind） | 390,524/416,701 = 93.72% | 391,051/416,701 = 93.84% | +527 |
| 主 31 | 42,275/46,461 = 90.99% | 42,293 = 91.03% | +18 |
| v27 blind 21 | 20,537/22,310 = 92.05% | 20,551 = 92.12% | +14 |
| v26 blind 21 | 21,406/22,690 = 94.34% | 21,412 = 94.37% | +6 |
| VB1 82 支 | 85,726/106,642 | 同 | 0 |
| VB2 81 支 | 146,732/149,209 | 146,989 | +257 |
| VB3 85 支 | 178,603/183,160 | 178,887 | +284 |

逐支無退步：248 支 restored 無下降、statements 分母全同、desync 全 0、parse errors 同修前（18，歷史口徑）。增益前五：WindowsMailManager +81、CtDiskCopy +33、FontMonster +27、WinCover32 +25、GradeBook +23。

註：歷史聚合名 `all206`／`all185` 實際含 v27 blind（見 v27 報告），本輪沿用不改定義以保可比性。

## 表單九維度（92 支，兩口徑並列）

新子帶四個，皆為既有繪製行為與證據計數不一致的漏計修正，非新繪製：

1. `not_drawn_z_irrelevant`（+1,389）：clean 預覽不繪者（本體／祖先 Visible=False 證實、表單外停放且幾何證實）z 對繪製無效應；clean 集原已排除其為重疊對象，本體原漏計推定。Visible 推定者、表單外幾何推定者不計。
2. `font_no_glyphs_empty_caption_proven`（+1,035）：caption 類控制項 caption 空且證實、無解析字型者預覽無字形，字型無效應（同 z no_overlap／picture mode_irrelevant 先例）。有字 caption 缺存字型維持推定；TextBox 等執行期輸入類排除。新增共用 `_fp_font_evidence`（decoder/GUI 同步，AST 共用段 71、差異 7 全既有）。
3. `menu_separator_state_proven`（+84）：level≥1 分隔線旗標／caption `-` 已存且狀態證實，GUI 下拉繪分隔線。
4. `menu_hidden_bar_state_proven`（+13）：level0 Visible=False stored 證實，GUI 選單列不繪；下拉隱藏項 v27 已計、選單列原漏計。另 decoder 第二組裝舊 inline menu 證據（僅選單列）改共用 `_fp_menu_evidence` 與 GUI 同步。

| 維度 | 分母 | 修前證實 | 修後新鏡像證實 | 保守口徑（排 v28 子帶） |
|---|---:|---:|---:|---:|
| 座標 | 11,412 | 11,353（99.48%） | 同 | 同 |
| 大小 | 11,412 | 11,353（99.48%） | 同 | 同 |
| caption | 7,497 | 7,496（99.99%） | 同 | 同 |
| 顏色 | 12,172 | 10,619（87.24%） | 同 | 同 |
| 字型 | 9,116 | 2,225（24.41%） | 3,260（35.76%） | 2,225 |
| 邊框 | 10,572 | 10,330（97.71%） | 同 | 同 |
| z-order | 11,412 | 6,705（58.75%） | 8,094（70.93%） | 6,705 |
| picture | 1,327 | 1,085（81.76%） | 同 | 同 |
| menu | 2,532 | 2,427（95.85%） | 2,524（99.68%） | 2,427 |
| **等權合成** | — | **82.74%** | **85.78%** | **82.74%** |
| **pooled 合成** | 77,452 | 63,593（82.11%） | 66,114（85.36%） | 63,593（82.11%） |

v26 保守口徑（再排 v27 子帶 menu_dropdown／ancestor_descendant_z）：等權 71.84%、pooled 59,491（76.81%），重現 v27 報告數字，鏡像驗證通過。

刻意不灌分：form icon fit 213、DragIcon 12、SSRibbon crop 16、CommandButton BackColor 缺存 1,382、MhCardDeck border 148、捲軸顏色 54 維持推定；「不繪」邏輯未擴張到顏色／邊框／picture，避免鏡像膨脹，留待鏡像設計裁決。

## 驗證

- 合成測試 `synthetic_v28.py`：25 PASS／0 FAIL（menu 分隔／隱藏、z 不繪含推定排除、font 空 caption 含 TextBox 排除、Tier B 定案表）。
- 回歸：test_decoder 254 PASS、test_gui（Xvfb）86 PASS／0 FAIL、test_samples 215 PASS，皆以 pkg_after 模組預載跑主目錄測試檔（未改測試檔）。
- AST 共用段：common 71、diff 7（全既有：_FP_COLOR_*／_FP_EV_MAP／_FP_FONT_PROP／_fp_parse_* 三支）；_fp_menu_evidence／_fp_zorder_evidence／_fp_font_evidence 同步。
- apply 重現：pkg_before 副本套 `apply_patch_v28d.py` 與 pkg_after byte-identical。
- 截圖（Xvfb，非真機，逐張分開）：`screenshots/bbrrw_curreply_menu_after.png`（File 下拉分隔線可見）、`screenshots/fontmonster_printfrm_after.png`（隱藏選單列不繪、空 caption 面板無字形）。已親自檢視。

## 未解（誠實列出，不宣稱完成）

- LODS_OP 237：0x0CBD Select Case 分派（VB2 46／VB3 28）、0x4A3A 物件測試／屬性（43）、0x4D7D/0x4CC1 控制項參照（32）、VB2 0x488C（23）、0x1D08 NEXT_LONG 變體（16）、0x0DDC frame 配置（20）、0x0E66（10）等，堆疊模型複雜未定案。
- VARIANT_COERCE 0x7535（66）、TABLE_DISPATCH 0x4BC0（38）、VARIANT_OP 43E8/43F9（56）、LOAD_ARRAY_STRING 73EF（29）：identity 假說未達 handler 本體證據門檻，不改名灌分。
- DISPATCH_75（25，Val 後數值函數）、DISPATCH_74（23）、DISPATCH_33（7，Err 後）、FPU_CMP 3BE8（14）、DESC_OP 3021（17）、GRAPHICS_FRAME 5C42（10）、AL76 等未定案。
- GRAPHICS_FRAME_NO_OBJ 剩 13；expr_operand_lost 1,162、call_indirect_unresolved 825、underflow:call_arg 736 為最大宗，非本輪 Tier B 範圍。
- 表單：字型缺存預設（有字 caption 5,855 推定）、CommandButton 繪製語意、menu chrome 度量、form icon fit、Windows 真機驗證未做。
