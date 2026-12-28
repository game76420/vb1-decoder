# VB 解碼器第八輪研究 C：結構還原 + VB1 稽核

日期：2026-12-28。只研究、不改解碼器本體；樣本與 runtime 只靜態分析，絕不執行。
方法：唯讀 import `vb1_decoder.analyze()`（VB2/VB3 20 支 = 已知 16 + 第七輪盲測 4
（GOLF/CARDWAR2/CLOCKSOL/TTT）；VB1 11 支），量化 pseudo 輸出行與 token 分支目標對照。
腳本 `audit.py`（seed 20261228）、判定 `verdicts.json` + `summarize_verdicts.py`，
明細 `stats.json`（含每支 SHA-256、逐句判定）、抽樣池 `manual_samples.json`。

## 結論先行

1. **VB2/VB3 偽 Basic 本質是「If/GoTo 平坦化」而非結構還原**：27,750 敘述中
   GoTo 出現 4,931 行（17.8%）、`If ... = False Then GoTo` 3,259 行；標籤定義 0 行、
   `Case` 0 行、`End Select` 0 行、`For/Next` 真行 0、`Do/While/Loop/Wend` 0、
   `On Error` 0。Else/End If 標記（255/186）是唯一區塊標記，但 If 本身仍是 GoTo，
   且 Else 與 End If 不成對（VB2 159/90）。
2. **restored 口徑灌水（VB2/VB3）**：restored 20,484 句中含 `variant_op` placeholder
   221 句、`.method_N(...)` 189 句、For/Select 註解 351+122 句、註解行 560 句、
   frame 假象（frame_words/frame_space/arg_ref）138 句、`?` 54 句、複合冒號行 609 句。
   這些在 `_vb23_pseudo_proc`（vb1_decoder.py:5307）不加 partial reason，故計 restored。
3. **VB1 restored 100%（19,773/19,773、partial 0）不可信為語意正確率**：其中註解行
   2,968 句（15.0%）、明標推測 1,080 句、`?` 129 句、`...` 24 句、field_/Method_/
   RuntimeFn_/Left$? 等 placeholder 1,151 句、Return/Exit 1,206 句全計 restored。
   人工抽查加權可接受率僅 67.9%（見 §4）。
4. **人工抽查（分層隨機，VB2/VB3 restored 70 句、VB1 36 句）**：VB2/VB3 嚴格正確
   0/70（身分名設計使然）、身分名可接受 30/70、錯誤 40/70；分層加權可接受 41.2%。
   VB1 正確 17/36、身分名可接受 10/36、錯誤 9/36；加權可接受 67.9%。
   最大真錯誤類：VB3 SET_PROP operand 被丟棄、BOOL_COERCE 條件錯誤、呼叫引數丟棄、
   Select 測試左值呈 0、裸運算式丟棄堆疊下層。
5. **VB1 結構相對完整但有系統性缺口**：Select/Case/For/Do/While/On Error 皆有真行，
   但區塊 If 無 `End If`（0 行）、For 246 vs Next 202（token 皆 252，50 句 Next 被
   前置渲染吞掉）、End Select 127 > Select 112、GoTo 477 句僅 17 句有對應 Label_ 定義。

## 1. VB2/VB3 結構量化（20 支）

### 1.1 逐支

| 版 | 樣本 | restored/敘述 | GoTo | If…GoTo | Else | End If | Select註解 | For註解 | variant_op(restored) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| VB2 | Hangem | 968/1176 (82.3%) | 504 | 107 | 0 | 0 | 0 | 2 | 6 |
| VB2 | Ball Climber | 104/210 (49.5%) | 44 | 38 | 1 | 1 | 0 | 16 | 7 |
| VB2 | Four Seasons | 766/1188 (64.5%) | 236 | 100 | 73 | 34 | 0 | 74 | 37 |
| VB2 | Double Match | 498/910 (54.7%) | 195 | 105 | 21 | 13 | 0 | 68 | 2 |
| VB2 | Neural Ned | 1326/1640 (80.9%) | 224 | 124 | 35 | 21 | 0 | 74 | 39 |
| VB2 | Zanti! | 412/570 (72.3%) | 154 | 106 | 5 | 3 | 0 | 21 | 0 |
| VB2 | King's Corners | 722/985 (73.3%) | 208 | 156 | 17 | 13 | 0 | 20 | 6 |
| VB2 | Icicle Solitaire | 121/270 (44.8%) | 49 | 28 | 2 | 2 | 0 | 26 | 5 |
| VB3 | Cyberspace Crossword | 7170/9125 (78.6%) | 1205 | 871 | 51 | 51 | 0 | 0 | 37 |
| VB3 | Bogle | 441/1025 (43.0%) | 142 | 111 | 1 | 1 | 65 | 70 | 12 |
| VB3 | Noisy Video Poker | 563/1043 (54.0%) | 155 | 90 | 4 | 4 | 20 | 18 | 23 |
| VB3 | Game of the Amazons | 375/681 (55.1%) | 79 | 37 | 6 | 6 | 54 | 50 | 8 |
| VB3 | Accordion Solitaire | 78/257 (30.4%) | 39 | 23 | 5 | 5 | 0 | 0 | 0 |
| VB3 | SWATM | 1085/1443 (75.2%) | 172 | 139 | 21 | 21 | 0 | 0 | 32 |
| VB3 | WinTriv | 182/228 (79.8%) | 28 | 17 | 0 | 0 | 0 | 0 | 0 |
| VB3 | BCRYP | 4905/5249 (93.4%) | 1262 | 1032 | 0 | 0 | 0 | 7 | 0 |
| VB2 | GOLF (blind) | 118/150 (78.7%) | 27 | 10 | 5 | 3 | 0 | 8 | 1 |
| VB3 | CARDWAR2 (blind) | 192/519 (37.0%) | 59 | 38 | 8 | 8 | 1 | 2 | 5 |
| VB3 | CLOCKSOL (blind) | 161/490 (32.9%) | 40 | 37 | 0 | 0 | 0 | 0 | 1 |
| VB3 | TTT (blind) | 297/591 (50.3%) | 109 | 90 | 0 | 0 | 0 | 0 | 0 |
| **VB2 合計** | | **5035/7099 (70.9%)** | **1641** | **774** | **159** | **90** | **0** | **309** | **103** |
| **VB3 合計** | | **15449/20651 (74.8%)** | **3290** | **2485** | **96** | **96** | **140** | **147** | **118** |

### 1.2 合計呈現現況（分母敘述 27,750、restored 20,484、partial 7,266）

| 結構 | 全體 | restored 內 | 呈現方式 |
|---|---:|---:|---|
| GoTo（含 If 內） | 4931 | 3643 | `GoTo @hex`，無標籤定義行（Label_ 0） |
| 獨立 GoTo | 1632 | 1272 | BRANCH 家族一律 GoTo，含 BRANCH_CLEAR_ERR/BRANCH_DESC43/BRANCH_CLEANUP |
| If…=False Then GoTo | 3259 | 2367 | 所有 If 皆此形，無區塊 If/Then 本體 |
| Else 標記 | 255 | —（標記行） | 假跳目標+前敘述 Branch 判定插入 |
| End If 標記 | 186 | — | Else 本體結束推定；與 Else 不成對 |
| Select Case | 140（全為註解） | 122 | VB3 `' Select Case` 無運算式；VB2 無 Select 行 |
| Case / End Select | 0 / 0 | 0 / 0 | VB2 CASE_BRANCH 呈 If…GoTo；Case 值/本體不呈 |
| For/Next | 456（全為註解） | 351 | `' FOR @target` / `' FOR_NEXT_* @target`，無變數/初值/上界/步進 |
| Do/While/Loop/Wend | 0 | 0 | 無此類渲染；迴圈靠 GoTo 回跳 |
| Exit | 5 | 1 | 幾乎不存在（疑字串字面）；Exit Sub/For/Do 不呈 |
| On Error / Resume / GoSub | 0 / 0 / 0 | 0 | BRANCH_CLEAR_ERR（VB3 token 112 次）誤呈 GoTo |
| variant_op placeholder | 579 | 221 | 運算子未定案明標，但計 restored |
| .method_N(...) | 262 | 189 | 引數遺失，計 restored（幾乎全 VB2） |
| 身分名（var_seg/global/local/ctl…） | 20991 | 17312（84.5%） | 設計如此，非原名 |
| prop_id | 1357 | 1084 | prop_nn 身分名 |
| frame 假象 | 224 | 138 | frame_words/frame_space/arg_ref 入敘述 |
| 註解行 / 裸字面 / ? | 2686 / 828 / 518 | 560 / 10 / 54 | 皆可計 restored |
| 複合冒號行（A : B） | — | 609 | 多敘述併一行，含 GoTo 後不可達子句 |

token 層對照：VB2 控制 token IF_FALSE/IF_FALSE_B 611、IF_BRANCH2(_B) 483、
CASE_BRANCH(_B) 195、BRANCH/B/C 804、BRANCH_CLEANUP 132、FOR 家族 325；
VB3 IF_FALSE_BRANCH 1,313、BRANCH_TYPED 1,192、BRANCH 473、BRANCH2 174、
BRANCH_DESC43 203、BRANCH_CLEAR_ERR 112、FOR 147、SELECT_CASE 140。
渲染端只分 If假跳/GoTo/For註解/Select註解四類，其餘語意（Case、Exit、On Error、
ElseIf、Do/While）全被壓平。

### 1.3 巢狀 If / Select / For 抽查（對照 token 分支目標）

抽樣方法：全量自動對照 + 隨機抽 12 處明細（seed 20261228，明細在 stats.json
`nested_checks.*_sample12`）。分支目標為 BOS offset，敘述 offset 為首 token（BOS+2），
對照容許 +2。

- **Else/End If**：Else 255 處全有後續 End If 標記行，但 End If 只有 186 行
  （多 Else 共用，ElseIf/Select 鏈被呈多個 Else）。If 假跳目標恰為 Else 下一敘述者
  147/255（57.6%）；Else 前 Branch 目標恰為 End If 後敘述者 225/255（88.2%）。
  其餘為 ElseIf/Case 鏈：如 Four Seasons 連續 `GoTo @end : If (x="Tableau2")=False
  Then GoTo @prev` + Else 標記，讀者無法分辨 ElseIf 與 Else。
- **巢狀 If**：外層 If 目標內含內層 If 者 912 處；外層目標落在敘述邊界 702/912
  （77.1%），內層目標落在敘述邊界僅 279/912（30.6%）——多數落在 Else/End If
  標記行或複合行中段，靠 offset 註解才找得到，無標籤可跳。
- **Select**：token 335 次。VB3 SELECT_CASE 140 次 operand 呈現在渲染行者 0/140
  （`' Select Case` 丟棄 [slot, target]）；VB2 CASE_BRANCH(_B) 195 次目標皆呈
  If…GoTo（195/195），但 Case 值、Case 本體邊界、End Select 全缺。
  抽查例：Amazons SELECT_CASE [65452, 598] → `' Select Case`；
  Hangem CASE_BRANCH_B [1360] → `If ((global_0092 = 10)) = False Then GoTo @0x550 : ...`。
- **For**：token 472 次，渲染目標 = operand[1]（真目標）者：VB3 FOR 147/147、
  FOR_VARIANT 49/49、FOR_NEXT_INT 58/58、FOR_NEXT_INT_B 78/80、
  **FOR_NEXT_STORE 0/138**——渲染用 `ops[-1]`（vb1_decoder.py:5549），該 token
  operand 為 [slot, target, 0x4775]，64 處呈 `' FOR_NEXT_STORE @0x4775`（常數假目標），
  其餘併入複合行。變數 slot、初值、上界、步進在所有 For 註解中皆不呈
  （抽查 Bogle FOR [65446, 2546] 前有 PUSH 1 / PUSH 26，呈 `' FOR @0x9f2` 全丟）。

## 2. VB1 11 支同口徑稽核

| 樣本 | restored/敘述 | If | ElseIf | Else | Select | Case | EndSel | For | Next | Do/While | Loop/Wend | GoTo | Label | OnErr | 註解行 | ? |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| rodent | 1097/1097 | 128 | 17 | 9 | 10 | 40 | 11 | 27 | 24 | 1 | 1 | 41 | 14 | 2 | 125 | 2 |
| Jigsawed | 1266/1266 | 123 | 9 | 27 | 8 | 37 | 8 | 26 | 26 | 1 | 1 | 28 | 0 | 4 | 194 | 2 |
| Rattler | 1145/1145 | 120 | 21 | 19 | 8 | 34 | 9 | 16 | 7 | 2 | 2 | 25 | 7 | 2 | 146 | 1 |
| Filer | 663/663 | 49 | 1 | 3 | 0 | 0 | 0 | 21 | 5 | 2 | 2 | 6 | 1 | 9 | 107 | 5 |
| Rockford | 3588/3588 | 392 | 14 | 10 | 1 | 8 | 1 | 63 | 49 | 6 | 6 | 26 | 11 | 24 | 458 | 40 |
| BBRRW | 2995/2995 | 295 | 0 | 111 | 5 | 80 | 6 | 1 | 1 | 21 | 41 | 111 | 4 | 16 | 573 | 7 |
| FONTER | 279/279 | 49 | 2 | 4 | 0 | 0 | 0 | 7 | 7 | 1 | 1 | 5 | 1 | 2 | 40 | 1 |
| GAPS | 3216/3216 | 218 | 40 | 41 | 38 | 131 | 43 | 63 | 61 | 8 | 9 | 44 | 0 | 5 | 386 | 22 |
| SOTCALC | 905/905 | 129 | 2 | 12 | 10 | 87 | 15 | 5 | 5 | 0 | 0 | 28 | 2 | 1 | 143 | 5 |
| VBDIAL | 2792/2792 | 263 | 11 | 47 | 29 | 142 | 31 | 10 | 10 | 30 | 19 | 68 | 27 | 30 | 454 | 35 |
| WINWIS | 1827/1827 | 176 | 6 | 41 | 3 | 14 | 3 | 7 | 7 | 11 | 11 | 95 | 22 | 4 | 342 | 9 |

合計敘述 19,773、restored 19,773、**partial 0**。
結構呈現：If 1942、ElseIf 123、Else 324、
**End If 0**（區塊 If 靠縮排、無結束行）；Select 112（= CASE_DUP token
112）、Case 573（CASE_BRANCH token 580，少 7）、
End Select 127（END_SELECT token 117，多 10，fallback
重複呈）；For 246 / Next 202（FOR_INIT/NEXT token 皆
252/252，Next 少 50、For 少 6，被賦值/呼叫提前回傳吞掉）；
Do 75 + While 8 / Loop 85 + Wend
8（DO_MARK 41 + DO_WHILE 34 +
WHILE 8）；Exit 1605（Return/Exit 1206、
Exit Sub/Function 299、Exit For/Do/While 98、
裸 Exit 376）；On Error 99（Resume Next
59 / GoTo 0 19 / GoTo @label
21，= ON_ERROR_SET token 99）；
Resume 14、GoSub 64；GoTo 477 句僅
17 句有同 proc Label_ 定義，460 句無
（Label 只為 0x18F0/0x196B 目標產生，89 處）；variant_op 0（VB1 無此 placeholder）。

### 2.1 partial=0 的根因（pseudo_basic_proc_v5 路徑）

`analyze` 用 `pseudo_basic_proc = pseudo_basic_proc_v5`（:3916，定義 :3464），
單敘述 `render_statement_v5`（:3136）+ `simulate_stack_v5`（:2952）。partial 只在
render 回傳 False 時計，而 False 路徑極少：Dim 型別碼無宣告、UDT/陣列賦值堆疊不足、
via-slot 呼叫堆疊空、純運算式含未知 token 或堆疊空（`' 未還原:`）。11 支樣本
未知 token 0、堆疊大致不空，故全不觸發。反之大量路徑硬回 True 且不檢查殘留：

- Dim/Const/End Select/GoSub/Case/GoTo/Next/On Error/DoEvents/標記類：命中即 True，
  同敘述其他 token 語意可被丟棄（如 End Select 併掉前置 Branch）。
- `simulate_stack_v5` 未知/未建模 token「不彈不推」靜默忽略：運算元/函式被丟棄
  仍 True（抽查 VB1-015 POINT_FN 丟棄、VB1-006 Variant 轉換丟棄）。
- placeholder 名稱不降級：field_*、Method_N、RuntimeFn_N、Left$?/Right$?、
  prop_*、slot_*、Dim As Static/Currency（51 句，含 UDT 誤呈）、
  Open For modeN（45 句）皆 True。
- 註解行 2968 句（ENDPROC/End If 標記/PROCINIT 等）、明標推測
  1080 句、`?` 129 句、`...` 24 句、
  行首冒號 287 句、Return/Exit 1206 句皆計 restored。
- 結構覆寫（Select/Case/Loop/Do/While/Exit）在 proc 層直接 `restored=True`，
  不驗證配對（For/Next、Select/End Select 數量不平仍全 restored）。

結論：VB1「偽 Basic 還原 100%」只證明「每敘述都有渲染行」，不證明語意正確；
與 VB2/VB3 partial 口徑（家族/未知/underflow 即 partial）不一致，跨版本完成度不可比。

## 3. 人工抽查設計（可執行方案）

- **母體**：restored 敘述（VB2 5,035、VB3 15,449、VB1 19,773）。
- **分層**：版本 × 敘述類別（VB2/VB3：assign/if_goto/goto/call/bare_expr/variant_op/
  method_placeholder/for_select_comment；VB1：assign/if/structure/exit_error_goto/
  dim_const/call_or_expr/comment_only），類別由行首型態判定（audit.py category23/1）。
- **配額**：VB2/VB3 各類別固定配額（assign 10、if_goto 7、goto/call/bare 4、
  variant_op 3、method/for_select 2；VB3 method 母體 0 故 34 句），VB1 配額
  （assign 12、if 6、structure 5、exit_error_goto 4、dim_const 3、call_or_expr 4、
  comment_only 2）。層內以 (sample, proc, off) 排序後 seed 20261228 簡單隨機抽樣。
  稀有但高風險類別（variant_op/method/for_select/comment_only）刻意超額抽樣，
  故同時報未加權與**分層加權**（層母體 × 層內比例）兩種率。
- **判準**（對照該敘述 token 序列與 operand，含前敘述堆疊延續）：
  *正確* = 操作/運算元/分支完整且用真名/字面；*身分名可接受* = 操作完整，
  僅名稱為穩定身分名（var_seg/global/local/prop_nn/field_）或明標推測名；
  *錯誤* = 運算元/運算子/引數/屬性遺失、placeholder（variant_op/method(...)/modeN）、
  裸運算式丟棄堆疊、分支/結構誤呈、型別錯誤、註解行計 restored。
- **限制**：單人判定、無原始碼對照；身分名正確性（slot 對應）不在本抽查範圍；
  VB2/VB3 未抽 comment_only/other 殘差層（VB2 14 句、VB3 73 句），加權分母
  20,397/20,484。重跑 audit.py + summarize_verdicts.py 可重現抽樣與統計
  （判定需人工填 verdicts.json）。

## 4. 人工抽查結果

| 母體 | n | 正確 | 身分名可接受 | 錯誤 | 可接受率（未加權） | 可接受率（分層加權） |
|---|---:|---:|---:|---:|---:|---:|
| VB2 restored | 36 | 0 | 17 | 19 | 47.2% | 62.4%（分母 5,021） |
| VB3 restored | 34 | 0 | 13 | 21 | 38.2% | 34.3%（分母 15,376） |
| VB2/VB3 合計 | 70 | 0 | 30 | 40 | 42.9% | 41.2%（分母 20,397） |
| VB1（全 restored） | 36 | 17 | 10 | 9 | 75.0% | 67.9%（分母 19,773） |

逐層（錯誤/抽樣）：VB2 assign 2/10、if_goto 2/7、goto 2/4、call 2/4、bare 4/4、
variant_op 3/3、method 2/2、for_select 2/2；VB3 assign 7/10、if_goto 4/7、goto 1/4、
call 0/4、bare 4/4、variant_op 3/3、for_select 2/2；VB1 assign 0/12、if 1/6、
structure 0/5、exit_error_goto 3/4、dim_const 2/3、call_or_expr 1/4、comment_only 2/2。
明細逐句在 stats.json `manual_verdict_detail`。

### 4.1 發現的真錯誤（代表例）

VB2/VB3：
- **SET_PROP operand 丟棄**（VB3-001/002/003/005/006/007/008、VB2-001/010）：
  `_VB23_PROP_SET` 渲染 `target = val`（:5464-5467）不呈 prop operand，
  屬性賦值呈一般賦值。VB3 assign 層錯誤主因。
- **BOOL_COERCE 條件錯誤**（VB3-011/012/013/016）：identity 處理只包堆疊頂
  （:5400），`LOAD_DESC; GET_PROP; PUSH_1; BOOL_COERCE; BRANCH_TYPED` 呈
  `If (CBool(1)) = False Then GoTo ...`，屬性值遺失。
- **Select 測試左值呈 0**（VB2-018/019）：`GoTo @end : If ((0 = 263)) = False Then
  GoTo @next`，CMP_VARIANT_TEST 左值與 IF_BRANCH2 真目標皆丟棄，If 不可達。
- **呼叫引數丟棄**（VB2-022/025）：nargs=1 呈 `Call Proc()`，引數 token 被忽略
  （arg_ref 機制未涵蓋 LOAD_LOCAL_LONG/ADDR 引數）。
- **裸運算式丟棄堆疊下層**（VB2-026/029、VB3-026/027/028）：如 FSUBR 呈裸識別字、
  PUSH 1200 賦值呈裸變數；BOS 切分與持久堆疊 resync 的殘留。
- **BRANCH_CLEAR_ERR 誤呈 GoTo**（VB3-021，token 112 次）；CASE_BRANCH 呈 If
  （VB2-017）；複合冒號行結構誤呈（VB2-015，restored 609 句）。
- **placeholder 計 restored**：variant_op（VB2-030~032、VB3-030~032）、
  method_(...)（VB2-033/034，含 frame_space 物件）、For/Select 註解
  （VB2-035/036、VB3-033/034，初值/上界在 token 中卻丟棄）。

VB1：
- **POINT_FN 丟棄致條件錯誤**（VB1-015）：Point(x,y)=CLR_WHITE 呈算術式
  `= ((Priority(i) < puzzleSize^2) And CLR_WHITE)`。
- **DIM_UDT 誤呈 Static/Currency**（VB1-029/030，51 句同型）。
- **Return/Exit 混淆**（VB1-024~026，1,206 句）：RETURN+END_PROC 非 GoSub Return。
- **Open For mode32**（VB1-033，45 句）、**註解行計 restored**（VB1-035/036，
  2,968 句）、Exit For 由 Branch 推定未明標（VB1-027）。

## 5. 建議（供第八輪整合，非本研究實作）

1. restored 口徑收緊：variant_op/method(...)/For/Select 註解/註解行/frame 假象/
   `?`/`...`/placeholder 名一律 partial（VB1/VB2/VB3 同口徑），完成度會下降但可比。
2. VB2/VB3 結構化優先序：Case 值與本體邊界（CASE_BRANCH/SELECT_CASE operand）、
   For 變數/初值/上界/步進 + Next 配對、ElseIf 鏈、Exit/On Error 分類
   （BRANCH_CLEAR_ERR/BRANCH_CLEANUP/BRANCH_DESC43）、標籤定義行。
3. 先修真錯誤再擴結構：SET_PROP prop operand、BOOL_COERCE 運算元、呼叫引數
   （nargs 與 arg_ref 涵蓋）、CMP_VARIANT_TEST 左值、FOR_NEXT_STORE 目標 operand[1]。
4. VB1：補 End If、Next/For 配對稽核、End Select 去重、GoTo 標籤全產生、
   Return/Exit 分開、DIM_UDT 型別、Open mode 解碼；partial 判定改查殘留 token。

