# VB 解碼器第九輪子任務 B：結構化還原原型 + 語意抽查重跑

日期：2026-12-28。研究+原型，**未改 `vb1_decoder.py` 主檔**；樣本與 runtime
只靜態分析、絕不執行。先讀第八輪 README 與 `work_v8/structure/report.md`
（seed 20261228、分層隨機、verdicts.json）後，以第八輪現版輸出
（VB2 restored 75.9%、VB3 84.5%，已知 16 支口徑）為基底。

產出（本目錄）：`structure_proto.py`（結構化原型）、`structure_stats.json`、
`structured_examples.txt`、`audit_v9.py`+`common_v9.py`（抽樣）、
`manual_samples_v9.json/.txt`、`pools_v9.json`、`verdicts_v9.json`、
`summarize_verdicts_v9.py`、`verdict_stats_v9.json`、本報告。

## 結論先行

1. **結構化原型可乾淨轉換 2,666 個 If…GoTo part**：全體 If part 3,824 的
   69.7%、restored 敘述內 If part 3,228 的 82.6%。VB3 幾乎全可結構化
   （2,116/2,171 restored part，97.5%），VB2 僅 550/1,057（52.0%），
   卡在 Select dispatch 殘留 part、敘述中段目標與 partial 條件。
2. **保留標籤仍多**：分支 part 共 5,722，保留 GoTo/If…GoTo 2,380
   （41.6%），需 Label 定義 1,257 個。最大保留原因不是區間交叉
   （external entry 46、crossing 20），而是證據缺失：複合行 GoTo 後的
   dispatch 測試 part 655、partial If 541、目標落在敘述中段 481。
3. **純文字後處理不夠**：分支目標能在 pseudo 文字層對齊敘述邊界者僅
   3,550/5,722（62.0%）；用 token 層 BOS/被丟棄敘述對照可解析
   4,987/5,722（87.2%）。整合必須做在 `_vb23_pseudo_proc` 內部
   （kept 敘述與 `stmt_index_by_off` 所在層），不能只掃輸出文字。
4. **Select Case 證據仍不足**：VB3 Select 標頭 140 僅 1 個能以同左值
   Case 測試鏈轉換（2 個 Case），139 保留；VB2 CASE_BRANCH 195 個
   94 個可結構化為 If（非 Select 還原）。ElseIf 鏈同左值比較的
   Select 候選僅 4 鏈/34 link，與 ElseIf 不可區分，不轉換。
5. **Do/While 在本語料幾乎不存在**：Do While 0、Do…Loop Until 0、
   Do…Loop 2；迴圈主要是 For。For Integer 已配對 140/152，
   For/Next 註解外殼配對 0/196（目標多落在敘述中段、變數/界限未渲染）。
   巢狀 If 則大量存在：深度 ≥1 的結構 1,231 個、≥2 共 458 個。
6. **語意抽查重跑（新 seed 20261229）**：VB2/VB3 restored 70 句
   身分名可接受 55、錯誤 15，分層加權可接受 **85.6%**（第七輪基線
   41.2%）；VB1 36 句正確 25、身分名可接受 5、錯誤 6，加權
   **75.6%**（基線 67.9%）。VB2/VB3 跳升主因是第八輪修掉 SET_PROP
   屬性丟棄與 variant_op（assign 層權重最大）；VB1 本輪輸出未變，
   上升屬新樣本/判定差異，不可宣稱 VB1 改善（見 §4.3 敏感度）。

## 1. 結構化原型設計

`structure_proto.py` 唯讀 import `vb1_decoder.analyze()`，20 支 VB2/VB3
（已知 16 + 盲測 GOLF/CARDWAR2/CLOCKSOL/TTT，同第八輪）。
分母單位是**渲染 part**：複合敘述 `A : B` 以頂層冒號切分
（避開字串字面/括號），故 If part 3,824 略多於含 If…GoTo 的敘述
3,809；README 第八輪「If…GoTo 結構未還原 2,766 敘述」為另一口徑，
不與本原型 part 數直接等同。

步驟：

1. 重建 `_vb23_pseudo_proc` 的 BOS 切分與 meaningful 過濾，得 kept
   敘述；分支目標以 `stmt_index_by_off`（BOS..首 token）解析，
   目標落在被丟棄敘述（cleanup/mark）解析為其後第一個 kept 敘述，
   落在 kept 敘述中段標 `mid_stmt` 不結構化，落在程序尾標 `end`。
2. Hammock 區間檢查：If 假跳目標 j、Else 型態（j-1 為 GoTo k>j）、
   ElseIf 鏈（同 join k 連結）；檢查外部跳入本體、then↔else 交叉、
   跳回 If 頭。條件為 partial、目標未解析/中段、複合行 GoTo 後的
   part（真不可達）一律保留。
3. 迴圈：頭 If 假跳出口 + 尾 GoTo 回頭 → `Do While`；尾 If 假跳
   回頭 → `Do…Loop Until`；無條件回跳 + 出口分支 → `Do…Loop`
   （多個 continue 回跳取最遠者為尾）。
4. For/Next 以巢狀計數配對；For 註解/Next 註解僅在 Next 回跳目標
   對齊 For 頭時配外殼（變數未還原明標）；Select 僅在標頭後緊接
   同左值 `If ((expr = v)) = False Then GoTo @next_case` 鏈且本體尾
   GoTo 同一 join 時轉 `Case v`。
5. 保留分支渲染 `GoTo Label_xxxx ' 保留標籤：<原因>`，目標處輸出
   `Label_xxxx:` 定義；目標為敘述中段/未解析/已被結構消費時保留
   `@hex` 並明標原因，不偽造標籤位置。
6. 「無渲染入口」節點 4,630 個（多為 Select/For dispatch 邊缺失的
   Case 本體）不單獨阻擋結構化——其入口邊不在渲染輸出中，區間檢查
   只能驗證已渲染邊；此風險計數揭露：結構化於無入口區域的 If
   245 個、本體含 partial 敘述的結構 1,068 個，整合時須保留
   partial/@offset 標記（原型範例輸出省略標記，僅示結構）。

驗證：樹遍歷每 node 恰出現一次或被結構消費（重複 0、遺漏 0，
28,238 node 渲染 + 676 GoTo 被消費）。

## 2. 結構化量化（20 支）

| 指標 | VB2 | VB3 | 合計 |
|---|---:|---:|---:|
| If…GoTo part（全體/restored 敘述內） | 1,319 / 1,057 | 2,505 / 2,171 | 3,824 / 3,228 |
| 結構化 If 合計 | 550 | 2,116 | **2,666** |
| 結構化率（全體 / restored） | 41.7% / 52.0% | 84.5% / 97.5% | 69.7% / 82.6% |
| If-Then / If-Else / ElseIf link / 空 Then | 310/159/55/26 | 1,720/345/40/9 | 2,030/504/95/35 |
| 保留 If | 769 | 389 | 1,158 |
| 無條件 GoTo part（消費/保留） | 936（261/675） | 962（415/547） | 1,898（676/1,222） |
| 分支保留率（If+GoTo） | 64.0% | 27.0% | 41.6% |
| Label 定義需求 | 795 | 462 | 1,257 |
| 目標文字層可解析 / token 層可解析 | 60.1% / 78.2% | 63.3% / 93.0% | 62.0% / 87.2% |
| Select 標頭 → 結構化 | 0 → 0 | 140 → 1（2 Case） | 140 → 1 |
| CASE_BRANCH → 結構化為 If | 195 → 94 | — | 195 → 94 |
| For 行/Next 行 → 配對 | 0/0 → 0 | 152/144 → 140 | 152/144 → 140 |
| For 註解/Next 註解 → 外殼配對 | 49/276 → 0 | 147/0 → 0 | 196/276 → 0 |
| Do While / Do…Loop Until / Do…Loop | 0/0/2 | 0/0/0 | 0/0/2 |
| 現版 Else marker → 原型 Else 佐證 | 159 → 52/159 Else | 96 → 30/345 Else | 255 → 82/504 Else |

巢狀深度（結構構件）：深度 0 共 1,480、1 共 773、2 共 345、
3 共 33、≥4 共 80。Else 本體為空、Then 僅 GoTo join 者 95 個
（多為 Hangem 式同左值比較鏈，渲染成空 ElseIf 本體雖控制流等價，
整合時應改呈 `GoTo Label` 本體或反轉條件，避免誤讀）。

保留原因（If+GoTo 合計 2,380）：

| 原因 | VB2 | VB3 | 說明 |
|---|---:|---:|---|
| unreachable_part | 480 | 175 | 複合行 `GoTo @end : If ((0 = v))…` dispatch 測試殘留 |
| partial_if | 208 | 333 | 條件敘述 partial，條件/目標不可信 |
| target_mid_stmt | 427 | 54 | 目標落在敘述中段（Else/Case 本體首 token 型態） |
| branch_semantics_unverified | 77 | 211 | BRANCH_CLEANUP/CLEAR_ERR/DESC43 語意未定案 |
| user_goto_or_exit_unknown | 122 | 123 | 使用者 GoTo / Exit 不可區分，不推定 |
| partial_goto | 100 | 2 | GoTo 所在敘述 partial |
| external_entry_into_body | 18 | 28 | 外部跳入本體，hammock 不成立 |
| crossing_then_to_else | 10 | 10 | then/else 交叉跳轉 |
| target_outside_region / unresolved | 1/1 | 0/0 | 目標跨區間 / 未解析 |

逐支明細在 `structure_stats.json` `per_sample`；範例（ElseIf 鏈、
For 配對、Select 保留）在 `structured_examples.txt`。注意範例中
Hangem ElseIf 鏈與 Crossword For 本體的 Case 段落：前者空本體、
後者 Case 本體呈「無渲染入口」，都是 dispatch 證據缺失的呈現，
不是原版語意。

### 2.1 Select / For / Do-While 證據狀態

- **Select（VB3）**：標頭後 Case 測試 token 多為未知/家族
  （如 Bogle `3631 [1]`），渲染成裸字面/partial，`SELECT_CASE`
  operand 第二值（目標）未渲染，Case 值與本體邊界無證據。
  先定案 Case 測試 handler 才能結構化；在此之前標頭保留明標，
  不可把後續敘述假裝 Case 本體。
- **Select（VB2）**：CASE_BRANCH 測試渲染為 If…GoTo，94/195 可
  結構化為 If/ElseIf；同左值 ElseIf 鏈 4 鏈/34 link 可能是原版
  Select，也可能是 ElseIf，證據不可區分，維持 ElseIf 呈現並
  可加註「Select 候選（推定）」，不轉 Case。
- **For**：VB3 For Integer 140/152 配對（Next 144，變數不一致 3、
  未配對 For 12）；VB2/VB3 Variant For 註解 196 + Next 註解 276
  外殼配對 0——Next 回跳目標多落在敘述中段（FOR_NEXT_STORE/
  INT 叢集在迴圈頭），且變數/初值/上界/步進未渲染。須先在
  token 層建模 FOR/FOR_NEXT 叢集與 operand，否則外殼也會誤配。
- **Do/While**：原型規則已實作但語料命中近零；VB2/VB3 迴圈
  編譯型態以 For 為主，While/Do 的 handler token 在 20 支中
  無對應 mnemonic。整合時保留規則但不宣稱 Do/While 還原率。

## 3. 整合規格（供當輪整合，非本研究實作）

**位置**：`vb1_decoder.py` `_vb23_pseudo_proc`（:5351）內部，
在 kept 敘述切分與 `stmt_index_by_off` 建立後（:5395 前後）、
逐敘述 `step()` 渲染後、lines 組裝前（:5650 前後）。新增
`_vb23_structure(kept, rendered_parts_list, partial_flags, branch_mns)`
回傳結構化 lines + stats；不要做輸出文字後處理（目標解析率
62.0% vs 87.2%，見結論 3），也不要改 BOS 切分/restored 分母。

**必要前置改動**：`step()` 目前把 rendered_parts 以 ` : ` 併成
一行（:5671-5678）；整合須保留 parts 清單與每 part 對應的分支
token mnemonic（IF_FALSE/CASE_BRANCH/BRANCH_TYPED/BRANCH_*），
供結構化判定與保留原因分類。Else/End If marker 啟發式
（:5403-5423）可由原型 Else 判定取代或並存對照：原型找到
504 個 Else，現 marker 僅 255 且佐證 82 個——marker 漏檢主因是
If 目標落在被丟棄敘述；整合後 marker 統計口徑會變，須在
README 明寫不可與第八輪直接比。

**規則**（同原型 §1）：hammock 檢查通過才結構化；partial 條件、
中段目標、dispatch 殘留 part、語意未定案 Branch 一律保留
GoTo+Label 並標原因；不推定 Exit Sub/For/Do、不把 ElseIf 鏈
轉 Select、不把 For 註解假裝完整 For。空 Then（僅 GoTo join）
呈 GoTo 本體。結構化行保留原敘述 `@offset` 與 partial 標記
（掛在 If/Else/End If 行或本體首行，口徑先定案再實作）。

**統計**：新增 `structured_if/retained_branch/label_defs/
select_structured/for_paired` 等 stats key 並進 report/GUI；
restored/partial 計數不變（結構化是呈現層，不改變語意還原率，
不可用結構化率灌 restored）。

**風險**：(1) 無渲染入口區域（Case 本體）外部入口邊缺失，
245 個結構化 If 在此區域，dispatch 定案後須重驗區間；
(2) 本體含 partial 敘述 1,068 個結構，partial 修復後目標可能
改變、區間須重算；(3) 條件含呼叫副作用時空 Then/反轉條件
不可消除求值；(4) Label 名與使用者標籤/真名衝突，須用
`Label_<offset>` 並查衝突；(5) 複合 part 切分依賴渲染文字
冒號，字串字面已避開但整合版應直接用 parts 清單免切分；
(6) 大型程序（BCRYP/Crossword）區間檢查複雜度，原型全量
20 支約 1 分鐘（多為 analyze 本身），整合須測單支上限。

**分期建議**：第一期 If/Else/ElseIf + Label 保留 + For Integer
配對縮排（證據足，VB3 restored If 97.5% 可結構化）；第二期
待 Case 測試/FOR_NEXT 叢集 handler 定案後再做 Select 與
Variant For；Do/While 規則保留但不列完成度。

## 4. 語意抽查重跑

### 4.1 方法（同第八輪，新 seed）

母體、分類函數、配額、判準同第八輪 structure 報告 §3：
VB2/VB3 restored 分層（assign/if_goto/goto/call/bare_expr/
variant_op/method_placeholder/for_select_comment），VB1 全
restored 分層（assign/if/structure/exit_error_goto/dim_const/
call_or_expr/comment_only）。差異三處，明寫：

1. **新 seed 20261229**（第八輪 20261228），抽新樣本避免重判
   同句；層內以 (sample, proc, off) 排序後簡單隨機，同第八輪。
2. variant_op 層母體已歸零（VB2/VB3 皆 0，第八輪定案運算子表），
   VB3 method_placeholder 母體仍 0；未填配額依預先規則補入
   assign 層（VB2 +3、VB3 +3），維持 VB2 36 + VB3 34 = 70、
   VB1 36。加權以實際抽樣層母體計算。
3. 判讀對照 token 序列/operand 與前後敘述（堆疊延續），
   `manual_samples_v9.json` 含 tokens 與 prev/next 文字；
   判定格式 `verdicts_v9.json` 為 `[verdict, error_code, reason]`。

分類漂移揭露：分類函數不變，但渲染已變——Select Case 標頭
（無 `=`）落入 bare_expr 層、For 行落入 assign 層、For 註解
仍在 for_select_comment 層。未抽殘差層 comment_only：
VB2 11 句、VB3 325 句（第八輪 14/73，VB3 殘差變大，多為
frame cleanup 註解計 restored），加權分母 VB2 5,386/5,397、
VB3 17,081/17,406、VB1 19,773/19,773。

### 4.2 結果 vs 第七輪基線

| 母體 | n | 正確 | 身分名可接受 | 錯誤 | 可接受（未加權） | 可接受（分層加權） | 基線加權 |
|---|---:|---:|---:|---:|---:|---:|---:|
| VB2 restored | 36 | 0 | 28 | 8 | 77.8% | **78.5%** | 62.4% |
| VB3 restored | 34 | 0 | 27 | 7 | 79.4% | **87.9%** | 34.3% |
| VB2/VB3 合計 | 70 | 0 | 55 | 15 | 78.6% | **85.6%** | **41.2%** |
| VB1（全 restored） | 36 | 25 | 5 | 6 | 83.3% | **75.6%** | **67.9%** |

逐層（錯誤/抽樣）：VB2 assign 2/13、if_goto 0/7、goto 1/4、
call 1/4、bare_expr 0/4、method_placeholder 2/2、
for_select_comment 2/2；VB3 assign 0/13、if_goto 2/7、goto 0/4、
call 0/4、bare_expr 3/4、for_select_comment 2/2；
VB1 assign 1/12、if 0/6、structure 1/5、exit_error_goto 2/4、
dim_const 0/3、call_or_expr 0/4、comment_only 2/2。
明細在 `verdict_stats_v9.json` `error_detail`。

跳升拆解：VB3 assign 層母體 11,535（佔加權分母 67.5%），
第八輪抽查 assign 錯誤 7/10（SET_PROP 屬性丟棄為主），本輪
0/13——SET_PROP operand 修復直接反映。variant_op 層消失
（母體 221 句 restored placeholder 歸零）亦移除全錯誤層。
VB2 assign 仍有索引屬性錯誤 2/13（見 §5），故 VB2 加權
78.5% 低於 VB3。

### 4.3 敏感度與限制（不可過度宣稱）

- 單人判定、無原始碼對照、身分名 slot 對應不在範圍，同第八輪。
- n 小且加權由 assign 層主導：VB3 assign 13 句全可接受即貢獻
  加權 67.5 個百分點，信賴區間寬；85.6% 是點估計，不是
  「語意正確率 85.6%」的精確宣稱。VB2/VB3 嚴格正確仍 0/70
  （身分名設計使然）。
- bare_expr 判定差異：本輪 5 句裸運算式判身分名可接受，理由是
  token 證據顯示其為跨 BOS 表達式延續且下句消費（VB2-029~032、
  VB3-031）；第八輪 bare 樣本多為堆疊下層丟棄判錯誤。若本輪
  bare 全判錯誤，VB2/VB3 加權降至約 82.7%。
- VB1 Exit 判定差異：VB1-025/027 Exit Sub/Function 依
  LOOP_EXIT_BRANCH 跳至 Return 且後有程式碼判正確（未明標
  推定列瑕疵）；若依第八輪嚴格口徑判錯誤，VB1 加權降至
  約 70.2%。VB1 輸出第八輪未改，75.6% vs 67.9% 不可解讀為改善。
- 殘差層 comment_only（VB3 325 句）未抽，若全為註解計
  restored 的錯誤，加權分母擴至 restored 全體後 VB3 約降
  1.6 個百分點。

## 5. 錯誤類別清單（供當輪修，依證據強度排序）

| 代碼 | 抽查命中 | 代表例 | 根因/修法方向 |
|---|---:|---|---|
| for_select_incomplete | 6 | VB2-035/036、VB3-029/032/033/034 | FOR/FOR_VARIANT 變數/初值/上界在 token 中被丟棄（渲染只剩註解，`vb1_decoder.py:5620`）；SELECT_CASE 目標 operand 丟棄、Case 測試 token 未定案（:5627）。先渲染 operand 證據，Case handler 定案前標 partial |
| indexed_prop_operand_dropped | 2 | VB2-005/009 | `SET_PROP_IDX/GET_PROP_IDX` 處理不彈索引/值（:5507），真值 -1 與索引遺失、值誤呈物件本身。修堆疊效果：彈 index+object，值保留 |
| condition_wrong | 2 | VB3-016/018 | BOOL_COERCE 只包堆疊頂（:5444），GET_PROP 屬性值在下層遺失，條件呈 `CBool(-1)`/`CBool(farref)`。須建模屬性載入+coerce 的運算元順序 |
| placeholder_restored | 2 | VB2-033/034 | `method_N(...)`/`frame_space.method_N(...)` 引數遺失仍計 restored（:5644）。口徑收緊：method placeholder 一律 partial |
| return_exit_confusion | 2 | VB1-024/026 | RETURN+END_PROC 呈 Return/Exit（:1898/:3406），非 GoSub Return。程序尾 Return 應呈 End Sub/Function 或明標 |
| comment_counted_restored | 2 | VB1-035/036 | PROCENTRY/End If 標記註解行計 restored（VB1 註解行 2,968 句）。口徑收緊或分母排除 |
| select_test_left_dropped | 1 | VB2-021 | CMP_VARIANT_TEST 左值呈 0、IF_BRANCH2 真目標丟棄（:5598），複合行 If 不可達。Select dispatch 建模前標 partial |
| call_arg_dropped | 1 | VB2-027 | CALL_PROC_B nargs=1，LOAD_LOCAL_ADDR_B 引數未入 arg_ref 機制（:5570 只收 arg_ref 前綴）。擴充引數載入型態 |
| bare_expr_stack_dropped | 1 | VB3-030 | 三次 STR_CONCAT 結果在堆疊下層丟棄，只呈最後陣列元素。裸運算式須查堆疊殘留，殘留即 partial |
| function_dropped | 1 | VB1-012 | LOF_FN 被丟棄，`FileLen = LOF(Filenum)` 誤呈 `FileLen = Filenum`。VB1 simulate 未建模函式靜默忽略，須查殘留 token |
| branch_structure_wrong | 1 | VB1-019 | End Select 出現在 Case 之前，BRANCH 跳出目標丟棄。VB1 Select 配對稽核（End Select 127 > Select 112） |

未在抽查命中但原型量化顯示的結構缺口：dispatch 殘留 part 655、
敘述中段目標 481、BRANCH_CLEANUP/CLEAR_ERR/DESC43 語意未定案
288——這些是 VB2 結構化率（52.0%）遠低於 VB3（97.5%）的主因，
優先序高於 ElseIf/巢狀美化。

## 6. 重現方式

```bash
cd work_v9/structure
python3 audit_v9.py                 # 抽樣（seed 20261229）→ manual_samples_v9.*
python3 summarize_verdicts_v9.py    # verdicts_v9.json → verdict_stats_v9.json
python3 structure_proto.py          # 結構化原型 → structure_stats.json + 範例
```

三支腳本皆唯讀 import 本體 `analyze()`，不執行樣本、不改主檔。
