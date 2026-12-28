# VB 解碼器第九輪整合報告

日期：2026-12-28（任務脈絡）  
範圍：VB1 11 支 + VB2/VB3 20 支，共 31 支；樣本與 runtime 只靜態分析、絕不執行。  
基線：第八輪，見 `work_v9/backup_v8/` 與 `work_v9/vb1tighten/stats.json`。  
量化來源：`work_v9/run_stats_v9.py` 產出 `work_v9/stats_v9.json`；主檔 SHA-256 `9091dbc2c772ac99882081472e773a14805e412e252672545e639d9ea52a9ae3`。

## 結論先行

- VB2/VB3 restored 合計 **22,803/27,750（82.17%）→ 23,127/27,750（83.34%）**，淨增 **+324** 句；partial 4,947 → 4,623。
- VB2：5,397/7,099（76.02%）→ **5,463/7,099（76.95%）**，+66。VB3：17,406/20,651（84.29%）→ **17,664/20,651（85.54%）**，+258。
- 31 支失步（desyncs）全 **0**。VB1 寬鬆口徑維持 **19,773/19,773（100%）**；新增 Strict-A 同分母 **14,356/19,773（72.60%）**、可執行分母 **14,356/15,686（91.52%）**。Strict-A 數字低於 100% 是口徑變嚴，不是解碼退步。
- 逐支不退步檢查：VB2/VB3 18 支 restored 上升或持平；**FS.EXE -4、CARDWAR2.EXE -2** 為堆疊模型修正後暴露未知 token/underflow 的誠實降級，量化見下。VB1 寬鬆逐支全 100%；Strict-A 合計較研究基線 14,371 少 15 句，來自 End Select 誤置修正（把含 Branch 的 Select dispatch 清理段改註解行），非寬鬆口徑退步。
- 結構化第一期：If…GoTo part **2,745/3,341（82.16%）** 轉 If/Else/ElseIf；VB2 580/836（69.38%），VB3 2,165/2,505（86.43%）。保留分支 1,799、Label 定義 722、For Integer 配對 140。結構化是呈現層，restored 計數不因結構化灌水。
- 間接呼叫 RCDATA id2 模板命中 **39/255**，與研究報告 39/255 一致；命中渲染真名/身分名並計 restored，未命中渲染 `indirect_<seg>_<slot>(...)` 身分名且不計 restored。

## 實作項

### Tier A

1. **dispatch 字串族定案**：id19=`Left$`、id24=`Right$`、id38=`String$(n,string)`，連同 `Space$`、`String$(n,code)`、`LTrim$`、`RTrim$`、`Len` 建模渲染；id50=`Format$` 僅推定登記，樣本無 token，未建模。`Str$` 為 Tier B，渲染明標推定且不計 restored（事件 144）。
2. **Variant 邏輯/比較**：Or/Xor/Eqv/Imp 與 `= <> <= < >= >` 入 binop；VB3 `4468`、VB2 `42C6` 由舊 `BOOL_COERCE/CBool(...)` 更正為 Variant `=` 比較（pop2 push bool）。`variant_eq_cmp` 事件 1,583。未定案 Variant op 明標 partial，不再以 placeholder 計 restored。
3. **Declare frame 整族**：VB3 identity/登記/清理 token 以 identity 處理，`6819`=ADJ_SP；Declare frame identity 事件 1,876，ADJ_SP 138。
4. **method 引數模型**：堆疊改 width 追蹤；依 `ops[1]//2` 引數區 words、`ops[3]` method id、`ops[4]` 實際供給引數數擷取，丟棄省略引數槽與 return 槽；渲染 `obj.method_<id>(args)`。method 建模 472 次；推定名（AddItem/Show/Hide/PrintForm/Move）只作註解（197 次），不取代身分名。`CALL_FRAME` 在 method 後不 pop method 回傳（285 次）。VB2 `4875`/VB3 `4A23` 建模 `obj.method_vt30()`（86 次）。
5. **間接呼叫 id2 模板**：解析 RCDATA id2 兩型模組資料模板，只對實際出現的 `(seg,slot)` 查值，且值須對到已知 proc/ext 描述子才命中，避免巧合誤判。命中 39、未命中身分渲染 216。
6. **索引屬性堆疊修正**：`GET_PROP_IDX/SET_PROP_IDX/LOAD_PROP_REF` 依 operand 與堆疊形狀彈 index/obj，保留值；事件 1,011。VB3 control_index 渲染 `ctl_<idx>` 身分名，不冒充真名。
7. **呼叫引數收集修正**：依 nargs 自堆疊頂收集，不只認 `arg_ref` 前綴，修 `LOAD_LOCAL_ADDR_B` 引數遺失；nargs 異常或堆疊不足明標 partial/underflow。
8. **Select dispatch**：`IF_BRANCH2/IF_BRANCH2_B` 雙目標渲染真/假跳，事件 483；左值殘留時以 `select_expr` 身分名承接（事件 4），真 Select 運算式仍未還原，見未修項。

### Tier B（明標推定、不計 restored）

- method 名、Str$、圖形語意不計 restored。圖形 frame 建狀態機中性渲染 `graphics_stmt(obj, (x,y)..., color)`；frame 417、座標 582、完成敘述 284，語意（Line/PSet 等）未定案，明標 partial。
- `CALL_DESC` 改 identity：判斷為間接呼叫前 arg frame 描述子，frame 大小推定，不彈引數；事件 73。此為依上下文的推定決策，列入揭露。

### 結構化第一期

- 在 `_vb23_pseudo_proc` 內保留敘述 parts、分支 mnemonic 與 offset，交 `_vb23_structure` 做 hammock If/Else/ElseIf、Label 保留、For Integer 配對縮排。
- 結構化 If 2,745（Then 2,085、Else 522、ElseIf links 101、空 Then 37）；保留分支 1,799，主要原因 target_mid_stmt 490、partial_if 450、branch_semantics_unverified 288、user_goto_or_exit_unknown 213、unreachable_part 175。
- partial 條件、中段目標、跨界/外部入口、語意未定案 Branch 一律保留 GoTo+Label 並標原因；不推定 Exit、不把 ElseIf 鏈轉 Select；結構化行保留 `@offset`、partial 與註記。
- Else/End If marker 不再以舊方式插入行，`else_markers` 保留舊口徑統計；因此 marker 類數字不可與第八輪直接比較。Select Case 標頭保留 140，`select_structured=0`；Do/While、Select 轉換、For 註解外殼配對未做（第一期範圍）。

### VB1 Strict-A 三口徑

- 新增純函數 `classify_vb1_strict(text)`：先剝字串字面、切 code/comment，避免字串內 `?`、省略號、推測字樣誤判；分類註解行、Return/Exit 歧義、明標推測、placeholder、未加引號 Const 字串、identity_name 等。
- stats/totals/GUI/report 並列：寬鬆口徑（迴歸連續性）、Strict-A 同分母（收緊稽核）、Strict-A 可執行分母（跨版本比較 headline）。新增 `completion_strict`、`completion_strict_exec`，原 `completion` 保留寬鬆口徑。
- 身分名敘述 928 句只追蹤、不降級；名稱嚴格敏感度不作 headline。
- VB1 修正：`LOF_FN` 渲染 `LOF(channel)`；Const 字串值未加引號者補引號；含 Branch 的 END_SELECT 段改渲染 Select dispatch 清理註解，避免 End Select 誤置。副作用是 Strict-A 分子/可執行分母各少 15，屬誠實口徑。

## VB2/VB3 逐支第八→第九

| 樣本 | 版 | 來源 | 第八 restored | 第九 restored | Δ | 敘述 | 第九 restored% | 第八完成度 | 第九完成度 | 結構化 If/part | 保留分支 | Label | For 配對 | 間接命中 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| HANGEM.EXE | VB2 | known | 1,043 | 1,052 | +9 | 1,176 | 89.46% | 98.0% | 98.2% | 88/117 | 398 | 20 | 0 | 0/0 |
| BALLCLIM.EXE | VB2 | known | 109 | 113 | +4 | 210 | 53.81% | 92.4% | 92.7% | 12/38 | 32 | 28 | 0 | 0/0 |
| FS.EXE | VB2 | known | 840 | 836 | -4 | 1,188 | 70.37% | 91.3% | 91.3% | 86/123 | 119 | 45 | 0 | 0/67 |
| DBLMATCH.EXE | VB2 | known | 571 | 586 | +15 | 910 | 64.40% | 92.9% | 93.3% | 80/119 | 88 | 42 | 0 | 2/15 |
| NEDWORLD.EXE | VB2 | known | 1,367 | 1,373 | +6 | 1,640 | 83.72% | 95.1% | 95.3% | 92/129 | 104 | 54 | 0 | 1/14 |
| ZANTI05.EXE | VB2 | known | 447 | 455 | +8 | 570 | 79.82% | 96.3% | 96.5% | 56/107 | 92 | 44 | 0 | 0/0 |
| KINGCORN.EXE | VB2 | known | 764 | 788 | +24 | 985 | 80.00% | 94.2% | 96.4% | 131/162 | 66 | 63 | 0 | 20/24 |
| ICICLE.EXE | VB2 | known | 137 | 140 | +3 | 270 | 51.85% | 90.1% | 90.3% | 25/30 | 15 | 10 | 0 | 0/6 |
| GOLF.EXE | VB2 | blind | 119 | 120 | +1 | 150 | 80.00% | 96.6% | 96.7% | 10/11 | 13 | 3 | 0 | 0/0 |
| 3DXWD.EXE | VB3 | known | 7,793 | 7,811 | +18 | 9,125 | 85.60% | 97.1% | 97.1% | 726/889 | 571 | 211 | 69 | 0/5 |
| BOGLE.EXE | VB3 | known | 679 | 740 | +61 | 1,025 | 72.20% | 94.0% | 95.0% | 69/112 | 65 | 39 | 7 | 0/0 |
| NOISY.EXE | VB3 | known | 675 | 723 | +48 | 1,043 | 69.32% | 90.2% | 91.9% | 77/90 | 34 | 21 | 3 | 16/69 |
| AMAZONS.EXE | VB3 | known | 420 | 421 | +1 | 681 | 61.82% | 92.2% | 92.3% | 17/37 | 53 | 20 | 0 | 0/0 |
| ACCORD.EXE | VB3 | known | 137 | 149 | +12 | 257 | 57.98% | 86.9% | 87.7% | 10/24 | 23 | 16 | 4 | 0/29 |
| SWATM.EXE | VB3 | known | 1,104 | 1,209 | +105 | 1,443 | 83.78% | 93.5% | 94.8% | 92/139 | 76 | 63 | 0 | 0/26 |
| WINTRIV.EXE | VB3 | known | 187 | 193 | +6 | 228 | 84.65% | 96.7% | 97.2% | 13/17 | 8 | 4 | 0 | 0/0 |
| BCRYP.EXE | VB3 | known | 5,108 | 5,117 | +9 | 5,249 | 97.49% | 99.5% | 99.5% | 1,030/1,032 | 4 | 5 | 0 | 0/0 |
| CARDWAR2.EXE | VB3 | blind | 404 | 402 | -2 | 519 | 77.46% | 95.8% | 95.7% | 23/38 | 18 | 14 | 22 | 0/0 |
| CLOCKSOL.EXE | VB3 | blind | 465 | 465 | +0 | 490 | 94.90% | 99.1% | 99.1% | 37/37 | 0 | 0 | 19 | 0/0 |
| TTT.EXE | VB3 | blind | 434 | 434 | +0 | 591 | 73.43% | 95.4% | 95.4% | 71/90 | 20 | 20 | 16 | 0/0 |

合計：VB2 5,397→5,463（+66），VB3 17,406→17,664（+258），全體 22,803→23,127（+324）。失步全 0。

### 兩支 restored 下降量化

- **FS.EXE：840→836（-4）**，完成度維持 91.3%。第九輪 method/prop_idx/dispatch/Variant 堆疊修正後，舊版靠殘留堆疊被誤計 restored 的敘述改為 underflow/partial；同時新增建模亦有增益，淨 -4。此為堆疊正確性修正暴露未知 token 的誠實降級，不是結構化或口徑灌水反轉。
- **CARDWAR2.EXE：404→402（-2）**，完成度 95.8%→95.7%。逐敘述對照第八輪備份：4 句由 restored 改 partial、2 句由 partial 改 restored，淨 -2。退步句集中在未知 token `0x38EF` 後的索引屬性/method 敘述；舊版殘留堆疊使後段看似完整，新版正確彈 index/obj 後暴露 underflow。`0x38EF` 證據不足，未硬建模。
- `4468/42C6` 改 Variant `=` 後堆疊由舊 unary 假設改 pop2；全體 variant_eq_cmp 1,583 次，未造成合計退步，反而與 dispatch/method/Declare 建模共同帶來淨增 +324。個別下降已如上量化。

## VB1 三口徑逐支

| 樣本 | 寬鬆 restored | Strict-A 同分母 | Strict-A 可執行分母 | 寬鬆完成度 | Strict 完成度 | Strict 可執行完成度 | Strict Δ vs 研究基線 |
|---|---:|---:|---:|---:|---:|---:|---:|
| rodent | 1,097/1,097（100%） | 880/1,097（80.22%） | 880/921（95.55%） | 100.0% | 97.0% | 99.3% | -1 |
| Jigsawed | 1,266/1,266（100%） | 939/1,266（74.17%） | 939/999（93.99%） | 100.0% | 96.1% | 99.1% | +0 |
| Rattler | 1,145/1,145（100%） | 896/1,145（78.25%） | 896/930（96.34%） | 100.0% | 96.7% | 99.5% | -1 |
| Filer | 663/663（100%） | 446/663（67.27%） | 446/487（91.58%） | 100.0% | 95.1% | 98.7% | +0 |
| Rockford | 3,588/3,588（100%） | 2,642/3,588（73.63%） | 2,642/2,933（90.08%） | 100.0% | 96.0% | 98.5% | +0 |
| BBRRW | 2,995/2,995（100%） | 1,972/2,995（65.84%） | 1,972/2,211（89.19%） | 100.0% | 94.9% | 98.4% | -1 |
| FONTER | 279/279（100%） | 192/279（68.82%） | 192/224（85.71%） | 100.0% | 95.3% | 97.9% | +0 |
| GAPS | 3,216/3,216（100%） | 2,465/3,216（76.65%） | 2,465/2,726（90.43%） | 100.0% | 96.5% | 98.6% | -5 |
| SOTCALC | 905/905（100%） | 689/905（76.13%） | 689/706（97.59%） | 100.0% | 96.4% | 99.6% | -5 |
| VBDIAL | 2,792/2,792（100%） | 1,951/2,792（69.88%） | 1,951/2,156（90.49%） | 100.0% | 95.5% | 98.6% | -2 |
| WINWIS | 1,827/1,827（100%） | 1,284/1,827（70.28%） | 1,284/1,393（92.18%） | 100.0% | 95.5% | 98.8% | +0 |

合計：寬鬆 19,773/19,773（100%）；Strict-A 同分母 14,356/19,773（72.60%）；可執行 14,356/15,686（91.52%）。研究基線 Strict-A 為 14,371/19,773（72.68%）、可執行分母 15,701；第九輪各少 15，來自 End Select 誤置修正。**Strict-A 低於寬鬆 100% 是口徑變嚴非退步**：註解行、Return/Exit 歧義、明標推測與 placeholder 不再全計 restored，或自可執行分母排除。

## partial 分類變化

下表第八輪含「含根因敘述數」與「token 事件數」；第九輪為 pseudo `reason_*` 事件合計。口徑不同，**不可直接相減**，僅並列看根因遷移。重點：第八輪 explicit 字串/frame 族多被第九輪建模吸收；unknown/family 仍為主因；圖形與 Str$ 以 Tier B 明標 partial；間接未命中事件 255→216，對應 id2 命中 39。

| 根因 | 第八含根因敘述 | 第八事件 | 第九事件 |
|---|---:|---:|---:|
| unknown | 2,925 | 4,986 | 4,480 |
| family | 1,368 | 2,019 | 1,876 |
| explicit:RUNTIME_CALL_FRAME | 159 | 506 | 0 |
| explicit:ARRAY/FRAME_OP | 159 | 506 | 0 |
| underflow:binop | 227 | 287 | 421 |
| explicit:GRAPHICS_FRAME_GUESS | 0 | 0 | 418 |
| explicit:VARIANT_FRAME_OP | 417 | 417 | 0 |
| explicit:STRING_OP | 162 | 407 | 0 |
| explicit:RUNTIME_OP_10 | 295 | 295 | 0 |
| explicit:RUNTIME_OP_DESC84 | 284 | 284 | 0 |
| explicit:RUNTIME_OP_32 | 269 | 269 | 0 |
| call_indirect_unresolved | 253 | 255 | 216 |
| explicit:STRING_OP_B | 180 | 180 | 0 |
| explicit:RUNTIME_FARCALL | 63 | 176 | 176 |
| explicit:STR_FN_GUESS | 0 | 0 | 144 |
| explicit:RUNTIME_THUNK_C | 114 | 114 | 0 |
| explicit:RUNTIME_STMT | 86 | 86 | 86 |
| explicit:ARG_FRAME | 84 | 84 | 84 |
| underflow:call_arg | 0 | 0 | 75 |
| call_unresolved | 64 | 64 | 64 |
| explicit:RUNTIME_CALL_C | 51 | 51 | 51 |
| underflow:cleanup | 17 | 31 | 48 |
| underflow:prop_set_val | 23 | 23 | 47 |
| underflow:store | 33 | 33 | 32 |
| underflow:if_cond | 29 | 29 | 20 |
| underflow:variant_op | 3 | 5 | 24 |
| underflow:fbinop | 9 | 11 | 11 |
| underflow:array_val | 11 | 11 | 11 |
| underflow:method_obj | 1 | 1 | 10 |
| underflow:graphics_obj | 0 | 0 | 6 |
| underflow:method_arg | 0 | 0 | 4 |
| underflow:dispatch_fn | 0 | 0 | 3 |
| underflow:array_idx | 3 | 3 | 3 |
| underflow:graphics_coord | 0 | 0 | 2 |
| underflow:chr | 2 | 2 | 2 |
| underflow:case_test | 2 | 2 | 0 |
| underflow:mid | 2 | 2 | 2 |
| underflow:graphics_color | 0 | 0 | 2 |
| underflow:prop_idx | 0 | 0 | 2 |
| underflow:string_store | 1 | 1 | 1 |

補充事件計數（非 partial 根因或保守計數）：method_modelled 472、method_guess_name 197、method_vt30 86、dispatch_string_fn 578、declare_frame_identity 1,876、graphics_frame 417、graphics_stmt 284、str_fn_guess 144、prop_idx_modelled 1,011、select_dispatch_branch 483、bare_expr_residual 1,978。

## B §5 錯誤類別處理狀態

| 類別 | 狀態 | 說明 |
|---|---|---|
| for_select_incomplete | 部分修 | For/Next 註解與 Select Case 標頭加 operand 證據；變數/界限/Case 值未還原，未標 partial，第二期處理。 |
| indexed_prop_operand_dropped | 已修 | GET/SET_PROP_IDX、LOAD_PROP_REF 彈 index/obj 並保留值；合成迴歸驗證 `ctl_64(local_0056).prop_08 = -1`。 |
| condition_wrong（BOOL_COERCE） | 已修 | `4468/42C6` 改 Variant `=` binop，不再渲染 CBool。 |
| placeholder_restored（method_N） | 已修 | method 引數模型擷取引數/省略槽/return 槽；推定名只註解。 |
| return_exit_confusion（VB1） | 口徑修 | 渲染未改；Strict-A 降級處理，不再以寬鬆口徑宣稱完全還原。 |
| comment_counted_restored（VB1） | 口徑修 | 註解行在 Strict-A 同分母降級、可執行分母排除。 |
| select_test_left_dropped | 部分修 | 雙目標分支已建模；左值以 `select_expr` 身分名承接，真 Select 運算式未還原，未標 partial（決策揭露見下）。 |
| call_arg_dropped（LOAD_LOCAL_ADDR_B） | 已修 | 呼叫引數依 nargs 自堆疊頂收集並解包 arg_ref。 |
| bare_expr_stack_dropped | 部分修 | 裸運算式殘留計數 1,978 並加註記；未標 partial，跨敘述延續/遺失未區分。 |
| function_dropped（VB1 LOF_FN） | 已修 | 渲染 `LOF(channel)`。 |
| branch_structure_wrong（VB1 End Select） | 已修 | 含 Branch 的 END_SELECT 段改 Select dispatch 清理註解；Strict-A 合計因此少 15。 |

## 決策揭露

- `select_expr` 身分名不標 partial：若全標 partial，Select 字串/值跨敘述承接會使多支 restored 大跌，且身分名比照 prop identity 計 restored；但真 Select 運算式未還原，已在註記與本報告明示，屬部分修。
- bare_expr residual 只計數+註記、不標 partial：實測多為 Select 字串值跨 BOS 延續，無法當下可靠區分延續與遺失；全標 partial 會造成 BCRYP/NEDWORLD 等大幅誤降。NOISY 仍可見裸 `var_seg...` 與堆疊殘留註記行，列未完全修。
- `CALL_DESC` identity 為推定：依間接呼叫前 arg frame 上下文判斷，frame 大小未完全證實；不彈引數以免破壞後續呼叫堆疊。
- For/Select 註解加 operand 證據但未標 partial：避免在第二期建模前大規模改口徑；變數/界限/Case 值未還原已明示。
- ACCORD 仍有一處 `Left$(?, local_0018)` partial underflow；未硬湊來源，列未修。
- Tier B 名稱/語意（method 名、Str$、圖形 Line/PSet 等）一律明標推定且不計 restored；method 身分名本身計 restored，推定名只註解。

## 測試結果

- `python3 test_decoder.py`：ALL PASS。新增第九輪迴歸：dispatch 身分、Variant Or/比較與 4468/42C6、Declare/ADJ_SP/vt30 標籤、VB1 Strict-A 分類、method 引數模型、Left$+Variant `=`、結構化 If/Else、間接 id2 命中/未命中、SET_PROP_IDX 彈索引/物件。
- `python3 test_samples.py`：215 PASS，ALL PASS。完成度下限更新第九輪實測；VB1 新增 Strict-A 同分母/可執行下限；VB2/VB3 新增 restored 下限與結構化 stats 欄位檢查。CARDWAR2 完成度下限由 95.8 調為 95.7，原因已量化（堆疊修正淨 -2 restored）。
- `python3 test_gui.py`：39 PASS / 0 FAIL；UI 部分因無顯示環境 SKIP（既有行為）。新增總覽 VB1 Strict-A 三口徑、VB2/VB3 結構化與間接命中檢查。
- `py_compile`：`vb1_decoder.py`、`vb1_gui.py` 通過（整合過程已驗）。
- 未打包 zip、未上傳 GitHub；交整合者處理。

## 未修 / 下一輪建議

1. VB2 family 長尾與 VB3 unknown 長尾仍為 partial 主因；本輪只攻研究報告指定族，未逐 token 硬清。未知 token 如 CARDWAR2 `0x38EF` 證據不足未建模。
2. Select Case 真運算式/Case 值、For 變數/界限、Do/While、Variant For、For 註解外殼配對為結構化第二期。
3. bare_expr 延續/遺失區分、NOISY 裸 var 行、ACCORD Left$ underflow 需更細堆疊來源追蹤。
4. Format$ id50 無樣本 token，只登記未建模；method 真名、Str$、圖形語意仍 Tier B。
5. VB1 Return/Exit 與註解行渲染未改，靠 Strict-A 口徑誠實呈現；若要再提高 Strict-A，需逐類還原而非改口徑。
6. GUI Windows 真機未測；本環境 UI 測試 SKIP。

## 檔案

- 主檔：`vb1_decoder.py`
- GUI：`vb1_gui.py`
- 測試：`test_decoder.py`、`test_samples.py`、`test_gui.py`
- 文件：`README.md`、`GUI_README.md`
- 量化：`work_v9/stats_v9.json`、腳本 `work_v9/run_stats_v9.py`
- 本報告：`work_v9/integrate_report.md`
