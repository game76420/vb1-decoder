# VB 解碼器第九輪子任務C：VB1 restored 口徑收緊 + 第八輪現況 partial 重盤

日期：2026-12-28。只研究、不改 `vb1_decoder.py` 主檔；樣本/runtime 只靜態分析，絕不執行。
腳本 `analyze_tighten.py`（本報告與 `stats.json` 皆由其產生，可重跑）；解碼器 SHA-256 `ff66ffa242677b93b9d61e087bf9e26125111e1fe8dc4504cf45838b36e9f6fd` 跑前跑後相同。

## 結論先行

1. **VB1 寬鬆口徑 19,773/19,773（100.0%，partial 0）收緊後（同分母 Strict-A）為 14,371/19,773（72.7%）**：註解行 2,866、Return/Exit 歧義 1,206、明標推測 1,080、其餘 placeholder 249（瀑布增量，互斥）。完成度（偽 Basic 權重 0.15、其餘元件 11 支全滿）由 100.0% 降至敘述加權 95.90%（逐支平均 95.94%）。
2. **與 VB2/VB3 可比的分母是可執行敘述分母**：VB2/VB3 的 meaningful 過濾已把 epilogue/標記敘述排除在分母外，VB1 卻計入註解標記+Return/Exit 共 4,072 句（20.6%）。排除後 Strict-A 為 14,371/15,701（91.5%），完成度 98.73%（加權）。同分母 73% 級數字主要反映分母灌水、不是語意品質低於 VB3（84.5%）；跨版本比較須用可執行分母，迴歸連續性用同分母，兩者並列（§2.4）。
3. **身分名（field_/prop_/slot_）不應比照 placeholder 降級**：含身分名敘述 928 句（field_ 692、slot_ 152、prop_ 81），與 VB2/VB3 的 prop_nn/desc 身分名同屬「操作證實、真名不在 exe」的既定設計，Tier A 計 restored；若連身分名也降級（名稱嚴格敏感度）僅 13,516/19,773（68.4%），不建議作 headline。真正 Tier B 的是明標推測與 Name$?（Left$?/Right$?）等身分推定，已在 Strict-A 降級。
4. **VB2/VB3 第八輪現況 partial 重盤（20 支）**：敘述 27,750、restored 22,803（82.2%）、partial 4,947；第七輪基線 partial 7,266，減少 2,319 句。VB2 5,397/7,099（76.0%，partial 1,702）、VB3 17,406/20,651（84.3%，partial 3,245）。剩餘前列根因見 §3.2：VB2 仍以 family 為主、VB3 以 unknown 為主，explicit 長尾與 underflow 次之。
5. **VB2/VB3 restored 內仍有註解/placeholder 類寬鬆計入**（與 VB1 同原則的嚴格敏感度）：899 句（method_N(...)、For/Next 註解、frame cleanup 註解、variant_op、frame 佔位、無運算式註解的聯集），降級後 21,904/27,750（78.9%；VB2 69.8%、VB3 82.1%）。variant_op placeholder 與 Select 註解在第八輪已基本消除（rendered 層見 §3.4）。

## 1. 方法與驗證

- VB1 11 支（`test_samples.py` 清單，runtime vbrun100.dll）：`analyze()` 偽 Basic 行以尾端 `' @hex` 對齊敘述，逐支 assert 對齊數 = `pseudo_statements` 且 寬鬆 restored = 敘述數（partial 0）。分類前剝除字串字面再切 code/comment：第八輪 structure 稽核的 `?` 129 句、`...` 24 句多為字串內容（如 MsgBox 問句、"&Open..."），剝字串後真 placeholder ? 為 93 句、... 為 1 句；另發現 Const 字串值未加引號 48 句（如 `Const szNewGameC = Ok to start new game?`），單列一類。
- VB2/VB3 20 支（16 已知 + 盲測 GOLF/CARDWAR2/CLOCKSOL/TTT）：同第八輪研究A注入法取得逐敘述 `reasons` delta，逐程序 assert 注入版 lines/stats 與原函式全等，逐支 assert 敘述/restored 與 `analyze()` totals 及第八輪 `work_v8/stats_v8.json` 一致（20/20）。基線對照 = 第七輪 `work_v8/partial/stats.json`（第八輪整合前盤點）。
- 口徑：`含根因敘述` = delta 含該根因；`唯一根因敘述` = delta 根因種類恰一種（修好至多直接轉 restored 的上界）；`token/事件次數` = delta 計數總和（underflow 為 pop 失敗次數）。所有百分比附分母。

## 2. VB1 restored 口徑收緊

### 2.1 嚴格口徑定義（與 VB2/VB3 Tier A 原則一致）

VB2/VB3 Tier A 原則：restored = 敘述內 token 全有 handler 證實角色、無堆疊下溢/未對應呼叫；家族/未知/runtime 身分未定案（Tier B 堆疊證實、身分推定）明標 partial、不計 restored。身分名（prop_nn、desc/var_seg/global/local）屬穩定身分對應、操作證實，計 restored；If…GoTo/GoTo @addr 結構未還原亦計 restored（另以保守渲染指標追蹤）。VB1 Strict-A 比照：

| 類別 | Strict-A 處置 | 理由 |
|---|---|---|
| 註解行（End If/Else 標記、PROCENTRY、ENDPROC、PROCINIT、Declare 記錄、陣列描述子引用） | 非 restored；可執行分母另排除 | 無可執行敘述渲染；VB2/VB3 對應標記不入分母（meaningful 過濾/Else 標記行） |
| 明標推測（方法碼/Print/Print#/檔案/Open/Input#/On Error/Resume/Randomize/End/Refresh/Err 清理） | partial | Tier B 身分推定，VB2/VB3 不計 restored |
| placeholder ? / Name$? / ... / 型別未定 / modeN / Method_N / RuntimeFn_N / 歧義渲染 / Const 未加引號 / 裸字面 | partial | 運算元/型別/模式/身分缺漏或呈現錯誤 |
| Return/Exit 歧義、裸 Exit fallback | 非 restored；Return/Exit 另排除可執行分母 | epilogue 歧義；VB2/VB3 END_PROC 類不入分母 |
| 身分名 field_/prop_/slot_/var@- | **計 restored**（另列敏感度） | 操作證實、真名不在 exe，同 VB2/VB3 prop_nn 設計 |
| GoTo @addr、行首冒號、Exit 種類推定（未明標） | **計 restored**（僅盤點） | 同 VB2/VB3 GoTo/If…GoTo 計 restored；Exit 推定未明標屬揭露缺口，見 §2.5 |

### 2.2 寬鬆計入類別盤點（11 支，敘述 19,773，類別可重疊、不可直接相加）

| 類別 | 敘述 | 佔敘述 | 說明 |
|---|---:|---:|---|
| `comment_only` | 2,866 | 14.5% | 註解行（無可執行敘述渲染：End If/Else 標記、PROCENTRY、Declare 記錄、ENDPROC、陣列描述子引用、PROCINIT） |
| `explicit_guess` | 1,080 | 5.5% | 明標推測（渲染註解含「推測」：方法碼/Print/Print#/檔案/Open/Input#/On Error/Resume/Randomize/End/Refresh/Err 清理等，Tier B 身分推定） |
| `placeholder_qmark` | 93 | 0.5% | placeholder ?（剝字串後 code 含獨立 ?、Name$?、?.field_、= ? 等堆疊下溢/未定名） |
| `placeholder_ellipsis` | 1 | 0.0% | placeholder ...（剝字串後 code 含 ...） |
| `placeholder_type_unknown` | 128 | 0.7% | 型別未定（As Static/Currency、UDT（型別名未定）、UDT碼N、型別碼N、Dim 宣告缺 As 型別） |
| `placeholder_mode` | 45 | 0.2% | Open For modeN（模式未解碼；全數同時明標推測） |
| `placeholder_method` | 375 | 1.9% | Method_N 方法碼未定名（全數同時明標「方法碼推測」） |
| `placeholder_runtime_fn` | 0 | 0.0% | RuntimeFn_N 未定名 runtime 函式 |
| `placeholder_ambiguous` | 176 | 0.9% | 歧義渲染（Show/SetFocus、Close/Input# 段、flagN、座標未全還原） |
| `unquoted_const_string` | 48 | 0.2% | Const 字串值未加引號渲染（值本身在，呈現錯誤） |
| `bare_literal` | 9 | 0.1% | 裸字面敘述（僅字面、操作遺失） |
| `return_exit_ambiguity` | 1,206 | 6.1% | Return/Exit 歧義（程序尾 epilogue，Return 與 Exit Sub/Function 未分） |
| `bare_exit_fallback` | 1 | 0.0% | 裸 Exit fallback（Exit ' 跳至 @…，種類未判定） |
| `identity_name` | 928 | 4.7% | 身分名（prop_/field_/slot_/var@- 等穩定身分、真名未還原；Tier A 計 restored，僅敏感度） |
| `goto_at` | 477 | 2.4% | GoTo @addr（無 Label_ 定義對應者另計；VB2/VB3 同形計 restored，僅盤點） |
| `colon_prefix` | 287 | 1.4% | 行首冒號「: 」呈現殘留（語意完整，僅盤點） |
| `exit_inferred_unmarked` | 397 | 2.0% | Exit Sub/Function/For/Do/While（種類依跳躍目標推定、未明標；僅盤點/敏感度） |
| `partial_marker` | 0 | 0.0% | partial 標記（' partial @ / 未還原） |

註解子類：End If/Else 標記 1,307、PROCENTRY 1,207、Declare 145、ENDPROC 119、陣列描述子引用 61、PROCINIT 27。
明標推測子類（註解文字）：「方法碼推測」375、「Print（推測）」196、「方法 kind24（推測）」102、「推測」99、「Print#（推測）」94、「檔案敘述（推測）」74、「Open（推測）」45、「Input#（推測）」32、「1337 清理跳轉（推測）」22、「圖形更新（推測）」16、「4a76（推測）」8、「4a8f（推測）」6、「thunk id1a（推測）」4、「4a95 錯誤清理（推測）」4、「thunk id1b（推測）」2、「4a76 operand=-1（推測）」1。
身分名子類：field_ 692、slot_ 152、prop_ 81、proc_desc/desc_ 3（聯集 928 句）。GoTo @addr 共 477 處，其中有同程序 Label_ 定義 17、無 460（含 On Error GoTo；與 structure 報告 §2 的 477/17/460 一致）。partial 標記/未還原 0 句——VB1 渲染路徑幾乎不產生 partial（根因見 structure 報告 §2.1），故寬鬆計入全靠上述類別。

### 2.3 收緊瀑布與逐支結果

瀑布（互斥增量，合計敘述 19,773）：

| 步驟 | 增量降級 | 累計降級 | 剩餘 restored | restored 率 |
|---|---:|---:|---:|---:|
| 註解行 | 2,866 | 2,866 | 16,907 | 85.5% |
| 明標推測 | 1,080 | 3,946 | 15,827 | 80.0% |
| 其餘 placeholder/歧義/裸字面 | 249 | 4,195 | 15,578 | 78.8% |
| Return/Exit + 裸 Exit | 1,207 | 5,402 | 14,371 | 72.7% |

逐支（完成度 = 其他元件（11 支全滿、合計權重 0.85）+ 0.15×偽 Basic 率；寬鬆完成度全 100.0%）：

| 樣本 | 寬鬆 restored/敘述 | Strict-A restored/敘述（同分母） | Strict-A 完成度 | 可執行分母 restored/敘述 | 可執行完成度 | 名稱嚴格 restored/敘述 | 註解 | 推測 | placeholder* | Return/Exit | 身分名 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| rodent | 1,097/1,097 (100.0%) | 881/1,097 (80.3%) | 97.05% | 881/922 (95.5%) | 99.33% | 780/1,097 (71.1%) | 121 | 10 | 31 | 54 | 106 |
| Jigsawed | 1,266/1,266 (100.0%) | 939/1,266 (74.2%) | 96.13% | 939/999 (94.0%) | 99.10% | 804/1,266 (63.5%) | 188 | 39 | 21 | 79 | 146 |
| Rattler | 1,145/1,145 (100.0%) | 897/1,145 (78.3%) | 96.75% | 897/931 (96.3%) | 99.45% | 897/1,145 (78.3%) | 140 | 11 | 23 | 74 | 0 |
| Filer | 663/663 (100.0%) | 446/663 (67.3%) | 95.09% | 446/487 (91.6%) | 98.74% | 446/663 (67.3%) | 103 | 39 | 2 | 73 | 0 |
| Rockford | 3,588/3,588 (100.0%) | 2,642/3,588 (73.6%) | 96.04% | 2,642/2,933 (90.1%) | 98.51% | 2,632/3,588 (73.4%) | 450 | 273 | 18 | 205 | 11 |
| BBRRW | 2,995/2,995 (100.0%) | 1,973/2,995 (65.9%) | 94.88% | 1,973/2,212 (89.2%) | 98.38% | 1,960/2,995 (65.4%) | 547 | 234 | 5 | 236 | 13 |
| FONTER | 279/279 (100.0%) | 192/279 (68.8%) | 95.32% | 192/224 (85.7%) | 97.86% | 192/279 (68.8%) | 37 | 28 | 4 | 18 | 0 |
| GAPS | 3,216/3,216 (100.0%) | 2,470/3,216 (76.8%) | 96.52% | 2,470/2,731 (90.4%) | 98.57% | 1,941/3,216 (60.4%) | 375 | 207 | 54 | 110 | 559 |
| SOTCALC | 905/905 (100.0%) | 694/905 (76.7%) | 96.50% | 694/711 (97.6%) | 99.64% | 693/905 (76.6%) | 137 | 13 | 4 | 57 | 1 |
| VBDIAL | 2,792/2,792 (100.0%) | 1,953/2,792 (70.0%) | 95.49% | 1,953/2,158 (90.5%) | 98.57% | 1,919/2,792 (68.7%) | 436 | 158 | 46 | 198 | 43 |
| WINWIS | 1,827/1,827 (100.0%) | 1,284/1,827 (70.3%) | 95.54% | 1,284/1,393 (92.2%) | 98.83% | 1,252/1,827 (68.5%) | 332 | 68 | 41 | 102 | 49 |
| **合計** | **19,773/19,773 (100.0%)** | **14,371/19,773 (72.7%)** | **95.90%（加權）** | **14,371/15,701 (91.5%)** | **98.73%（加權）** | **13,516/19,773 (68.4%)** | 2,866 | 1,080 | 249 | 1,206 | 928 |

*placeholder 欄為瀑布第三步增量（已扣除與註解/推測重疊者，如 Method_N、modeN 全數同時明標推測，計入推測步）。完成度影響：同分母 Strict-A 使完成度下降 4.10pp（加權；逐支 94.88–97.05%），可執行分母下降 1.27pp（逐支 97.86–99.64%）。偽 Basic 權重僅 0.15，故 restored 率大降對完成度影響有限；完成度其餘元件（程序切分/token/型別/描述子/呼叫）11 支全滿未受本口徑影響。

### 2.4 雙口徑（實為三口徑）並列呈現建議

建議整合後每支樣本並列三個 restored 率 + 對應完成度，README/GUI/測試下限同步，勿只換 headline 造成不可比：

```
VB1 合計：寬鬆（舊） 19,773/19,773 (100.0%)；Strict-A 同分母 14,371/19,773 (72.7%)；Strict-A 可執行分母 14,371/15,701 (91.5%)
```

- **寬鬆（舊）**：迴歸連續性，`test_samples.py` 既有下限不動、不宣稱語意正確率。
- **Strict-A 同分母**：收緊幅度稽核（分母不變、分子降級），供逐輪追蹤註解/推測/placeholder 消除進度。
- **Strict-A 可執行分母**：跨版本比較 headline（與 VB2/VB3 meaningful 分母對齊）；VB2/VB3 亦應並列其嚴格敏感度（§3.4）再比較，勿拿 VB1 可執行嚴格比 VB2/VB3 寬鬆。
- 名稱嚴格（身分名降級）只作附註敏感度，不作 headline（理由 §2.1）。

### 2.5 未入 Strict-A 的揭露缺口（token 層/未明標推定）

- token 語意表描述含「推測」者：含此類 token 的敘述 2,843/19,773（14.4%）。但語意表描述多為早期輪次註記、後續可能已定案（如 Len/Dir$/EOF 類），且渲染端未明標者無法由文字判 Tier；本研究不以此降級，建議整合時逐 token複核語意表「推測」註記是否仍成立，仍成立者渲染加明標或降級。前列 mnemonic（token 事件數）：RUNTIME_FLAG 413、MARK_86 288、LOAD_CTL_STRING 198、LOAD_ARRAY_ELEM_VARIANT_DEREF 152、STORE_ARRAY_ELEM_VARIANT_DEREF 150、CMP_STRING_EQ_B 146、PRINT_ITEM_STR_SEMI 143、LEN_STR 135、STRING_FN_475E 132、GRAPHICS_LINE_END 131。
- 家族/未分類 token 敘述 0、未知 token 敘述 0（VB1 token 全已知、family/generic 0，與 totals 一致）；IDENTITY 靜默丟棄 token 敘述 6,313（型別轉換/標記不改值，同 VB2/VB3 coercion/type 保守類，僅追蹤不降級）。
- Exit 種類推定未明標 397 句、GoTo 無 Label 定義 460 處、行首冒號 287 句：皆計 restored 但應在渲染或報告揭露（Exit 加註推定、GoTo 補 Label_ 定義、冒號前綴清除），修好不增 restored、只提高真實還原度。
- 結構配對（End If 缺、For/Next 與 Select/End Select 數量不平）見 structure 報告 §2；Strict-A 不因配對問題降級個別敘述（無法歸因），整合時應另設結構配對指標。

## 3. 第八輪現況 VB2/VB3 partial 重盤（20 支）

### 3.1 逐支（第七輪基線 -> 第八輪現況）

| 樣本 | 版 | 來源 | restored/敘述（現況） | partial（現況） | restored（第七輪基線） | 增減 | 完成度（現況） |
|---|---|---|---:|---:|---:|---:|---:|
| HANGEM.EXE | VB2 | known | 1,043/1,176 (88.7%) | 133 | 968/1,176 | +75 | 98.0% |
| BALLCLIM.EXE | VB2 | known | 109/210 (51.9%) | 101 | 104/210 | +5 | 92.4% |
| FS.EXE | VB2 | known | 840/1,188 (70.7%) | 348 | 766/1,188 | +74 | 91.3% |
| DBLMATCH.EXE | VB2 | known | 571/910 (62.8%) | 339 | 498/910 | +73 | 92.9% |
| NEDWORLD.EXE | VB2 | known | 1,367/1,640 (83.3%) | 273 | 1,326/1,640 | +41 | 95.1% |
| ZANTI05.EXE | VB2 | known | 447/570 (78.4%) | 123 | 412/570 | +35 | 96.3% |
| KINGCORN.EXE | VB2 | known | 764/985 (77.6%) | 221 | 722/985 | +42 | 94.2% |
| ICICLE.EXE | VB2 | known | 137/270 (50.7%) | 133 | 121/270 | +16 | 90.1% |
| GOLF.EXE | VB2 | blind | 119/150 (79.3%) | 31 | 118/150 | +1 | 96.6% |
| 3DXWD.EXE | VB3 | known | 7,793/9,125 (85.4%) | 1,332 | 7,170/9,125 | +623 | 97.1% |
| BOGLE.EXE | VB3 | known | 679/1,025 (66.2%) | 346 | 441/1,025 | +238 | 94.0% |
| NOISY.EXE | VB3 | known | 675/1,043 (64.7%) | 368 | 563/1,043 | +112 | 90.2% |
| AMAZONS.EXE | VB3 | known | 420/681 (61.7%) | 261 | 375/681 | +45 | 92.2% |
| ACCORD.EXE | VB3 | known | 137/257 (53.3%) | 120 | 78/257 | +59 | 86.9% |
| SWATM.EXE | VB3 | known | 1,104/1,443 (76.5%) | 339 | 1,085/1,443 | +19 | 93.5% |
| WINTRIV.EXE | VB3 | known | 187/228 (82.0%) | 41 | 182/228 | +5 | 96.7% |
| BCRYP.EXE | VB3 | known | 5,108/5,249 (97.3%) | 141 | 4,905/5,249 | +203 | 99.5% |
| CARDWAR2.EXE | VB3 | blind | 404/519 (77.8%) | 115 | 192/519 | +212 | 95.8% |
| CLOCKSOL.EXE | VB3 | blind | 465/490 (94.9%) | 25 | 161/490 | +304 | 99.1% |
| TTT.EXE | VB3 | blind | 434/591 (73.4%) | 157 | 297/591 | +137 | 95.4% |
| **VB2 合計** | | | **5,397/7,099 (76.0%)** | **1,702** | 5,035/7,099 (70.9%) | +362 | |
| **VB3 合計** | | | **17,406/20,651 (84.3%)** | **3,245** | 15,449/20,651 (74.8%) | +1,957 | |
| **ALL 合計** | | | **22,803/27,750 (82.2%)** | **4,947** | 20,484/27,750 (73.8%) | +2,319 | |

partial 且無 reasons 0、restored 且有 reasons 0（定義使然，同基線）。已知 16 支小計：VB2 5,278/6,949、VB3 16,103/19,051，與 README 第八輪 5,278/6,949（75.9%）、16,103/19,051（84.5%）一致。

### 3.2 剩餘 partial 根因分類（與第七輪基線對照）

#### ALL（partial 4,947/敘述 27,750；基線 partial 7,266）

根因群組：

| 群組 | 含根因敘述（現況） | 佔 partial | 唯一根因敘述 | token/事件 | 基線含根因 | 增減 |
|---|---:|---:|---:|---:|---:|---:|
| `unknown` | 2,925 | 59.1% | 2,290 | 4,986 | 4,261 | -1,336 |
| `family` | 1,368 | 27.6% | 1,076 | 2,019 | 1,701 | -333 |
| `explicit（合計）` | 936 | 18.9% | 515 | 3,375 | 1,833 | -897 |
| `underflow（合計）` | 360 | 7.3% | 123 | 441 | 536 | -176 |
| `call_indirect_unresolved` | 253 | 5.1% | 71 | 255 | 253 | +0 |
| `call_unresolved` | 64 | 1.3% | 28 | 64 | 64 | +0 |

根因明細（現況前 20，依含根因敘述）：

| # | 根因 | 含根因敘述 | 佔 partial | 唯一根因 | token/事件 | 唯一全修增益(pp) | 基線含根因 | 增減 |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | `unknown` | 2,925 | 59.1% | 2,290 | 4,986 | +8.25 | 4,261 | -1,336 |
| 2 | `family` | 1,368 | 27.6% | 1,076 | 2,019 | +3.88 | 1,701 | -333 |
| 3 | `explicit:VARIANT_FRAME_OP` | 417 | 8.4% | 0 | 417 | +0.00 | 417 | +0 |
| 4 | `explicit:RUNTIME_OP_10` | 295 | 6.0% | 0 | 295 | +0.00 | 295 | +0 |
| 5 | `explicit:RUNTIME_OP_DESC84` | 284 | 5.7% | 0 | 284 | +0.00 | 284 | +0 |
| 6 | `explicit:RUNTIME_OP_32` | 269 | 5.4% | 0 | 269 | +0.00 | 269 | +0 |
| 7 | `call_indirect_unresolved` | 253 | 5.1% | 71 | 255 | +0.26 | 253 | +0 |
| 8 | `underflow:binop` | 227 | 4.6% | 85 | 287 | +0.31 | 178 | +49 |
| 9 | `explicit:STRING_OP_B` | 180 | 3.6% | 3 | 180 | +0.01 | 180 | +0 |
| 10 | `explicit:STRING_OP` | 162 | 3.3% | 3 | 407 | +0.01 | 162 | +0 |
| 11 | `explicit:ARRAY/FRAME_OP` | 159 | 3.2% | 0 | 506 | +0.00 | 159 | +0 |
| 12 | `explicit:RUNTIME_CALL_FRAME` | 159 | 3.2% | 0 | 506 | +0.00 | 159 | +0 |
| 13 | `explicit:RUNTIME_THUNK_C` | 114 | 2.3% | 57 | 114 | +0.21 | 114 | +0 |
| 14 | `explicit:RUNTIME_STMT` | 86 | 1.7% | 0 | 86 | +0.00 | 86 | +0 |
| 15 | `explicit:ARG_FRAME` | 84 | 1.7% | 0 | 84 | +0.00 | 84 | +0 |
| 16 | `call_unresolved` | 64 | 1.3% | 28 | 64 | +0.10 | 64 | +0 |
| 17 | `explicit:RUNTIME_FARCALL` | 63 | 1.3% | 2 | 176 | +0.01 | 63 | +0 |
| 18 | `explicit:RUNTIME_CALL_C` | 51 | 1.0% | 47 | 51 | +0.17 | 51 | +0 |
| 19 | `underflow:store` | 33 | 0.7% | 1 | 33 | +0.00 | 33 | +0 |
| 20 | `underflow:if_cond` | 29 | 0.6% | 17 | 29 | +0.06 | 44 | -15 |

根因種類數分布（partial 敘述）：1 種×3,700、2 種×685、3 種×126、4 種×354、5 種×63、6 種×16、7 種×3。組合 Top 10：`unknown` 2,290；`family` 1,076；`explicit:RUNTIME_OP_10 + explicit:RUNTIME_OP_32 + explicit:RUNTIME_OP_DESC84 + explicit:VARIANT_FRAME_OP` 268；`family + unknown` 115；`explicit:VARIANT_FRAME_OP + unknown` 110；`underflow:binop + unknown` 109；`underflow:binop` 85；`explicit:ARRAY/FRAME_OP + explicit:RUNTIME_CALL_FRAME + explicit:STRING_OP + explicit:STRING_OP_B` 76；`call_indirect_unresolved` 71；`call_indirect_unresolved + explicit:ARRAY/FRAME_OP + explicit:RUNTIME_CALL_FRAME + explicit:STRING_OP + explicit:STRING_OP_B` 63。

#### VB2（partial 1,702/敘述 7,099；基線 partial 2,064）

根因群組：

| 群組 | 含根因敘述（現況） | 佔 partial | 唯一根因敘述 | token/事件 | 基線含根因 | 增減 |
|---|---:|---:|---:|---:|---:|---:|
| `family` | 1,368 | 80.4% | 1,076 | 2,019 | 1,701 | -333 |
| `unknown` | 246 | 14.4% | 86 | 281 | 246 | +0 |
| `explicit（合計）` | 224 | 13.2% | 107 | 397 | 372 | -148 |
| `underflow（合計）` | 131 | 7.7% | 74 | 157 | 236 | -105 |
| `call_indirect_unresolved` | 126 | 7.4% | 47 | 126 | 126 | +0 |
| `call_unresolved` | 6 | 0.3% | 6 | 6 | 6 | +0 |

根因明細（現況前 20，依含根因敘述）：

| # | 根因 | 含根因敘述 | 佔 partial | 唯一根因 | token/事件 | 唯一全修增益(pp) | 基線含根因 | 增減 |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | `family` | 1,368 | 80.4% | 1,076 | 2,019 | +15.16 | 1,701 | -333 |
| 2 | `unknown` | 246 | 14.4% | 86 | 281 | +1.21 | 246 | +0 |
| 3 | `call_indirect_unresolved` | 126 | 7.4% | 47 | 126 | +0.66 | 126 | +0 |
| 4 | `explicit:RUNTIME_STMT` | 86 | 5.0% | 0 | 86 | +0.00 | 86 | +0 |
| 5 | `explicit:ARG_FRAME` | 84 | 4.9% | 0 | 84 | +0.00 | 84 | +0 |
| 6 | `underflow:binop` | 68 | 4.0% | 38 | 78 | +0.54 | 85 | -17 |
| 7 | `explicit:RUNTIME_FARCALL` | 63 | 3.7% | 2 | 176 | +0.03 | 63 | +0 |
| 8 | `explicit:RUNTIME_CALL_C` | 51 | 3.0% | 47 | 51 | +0.66 | 51 | +0 |
| 9 | `underflow:store` | 19 | 1.1% | 0 | 19 | +0.00 | 23 | -4 |
| 10 | `underflow:if_cond` | 18 | 1.1% | 17 | 18 | +0.24 | 21 | -3 |
| 11 | `underflow:cleanup` | 17 | 1.0% | 17 | 31 | +0.24 | 0 | +17 |
| 12 | `call_unresolved` | 6 | 0.3% | 6 | 6 | +0.08 | 6 | +0 |
| 13 | `underflow:variant_op` | 3 | 0.2% | 0 | 5 | +0.00 | 56 | -53 |
| 14 | `underflow:case_test` | 2 | 0.1% | 2 | 2 | +0.03 | 8 | -6 |
| 15 | `underflow:prop_set_val` | 2 | 0.1% | 0 | 2 | +0.00 | 14 | -12 |
| 16 | `underflow:array_idx` | 1 | 0.1% | 0 | 1 | +0.00 | 1 | +0 |
| 17 | `underflow:string_store` | 1 | 0.1% | 0 | 1 | +0.00 | 28 | -27 |

根因種類數分布（partial 敘述）：1 種×1,338、2 種×273、3 種×87、4 種×4。組合 Top 10：`family` 1,076；`family + unknown` 115；`unknown` 86；`explicit:ARG_FRAME + explicit:RUNTIME_STMT` 58；`call_indirect_unresolved + explicit:RUNTIME_FARCALL + family` 48；`explicit:RUNTIME_CALL_C` 47；`call_indirect_unresolved` 47；`underflow:binop` 38；`explicit:RUNTIME_STMT + family + unknown` 26；`family + underflow:binop` 24。

#### VB3（partial 3,245/敘述 20,651；基線 partial 5,202）

根因群組：

| 群組 | 含根因敘述（現況） | 佔 partial | 唯一根因敘述 | token/事件 | 基線含根因 | 增減 |
|---|---:|---:|---:|---:|---:|---:|
| `unknown` | 2,679 | 82.6% | 2,204 | 4,705 | 4,015 | -1,336 |
| `explicit（合計）` | 712 | 21.9% | 408 | 2,978 | 1,461 | -749 |
| `underflow（合計）` | 229 | 7.1% | 49 | 284 | 300 | -71 |
| `call_indirect_unresolved` | 127 | 3.9% | 24 | 129 | 127 | +0 |
| `call_unresolved` | 58 | 1.8% | 22 | 58 | 58 | +0 |

根因明細（現況前 20，依含根因敘述）：

| # | 根因 | 含根因敘述 | 佔 partial | 唯一根因 | token/事件 | 唯一全修增益(pp) | 基線含根因 | 增減 |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | `unknown` | 2,679 | 82.6% | 2,204 | 4,705 | +10.67 | 4,015 | -1,336 |
| 2 | `explicit:VARIANT_FRAME_OP` | 417 | 12.8% | 0 | 417 | +0.00 | 417 | +0 |
| 3 | `explicit:RUNTIME_OP_10` | 295 | 9.1% | 0 | 295 | +0.00 | 295 | +0 |
| 4 | `explicit:RUNTIME_OP_DESC84` | 284 | 8.8% | 0 | 284 | +0.00 | 284 | +0 |
| 5 | `explicit:RUNTIME_OP_32` | 269 | 8.3% | 0 | 269 | +0.00 | 269 | +0 |
| 6 | `explicit:STRING_OP_B` | 180 | 5.5% | 3 | 180 | +0.01 | 180 | +0 |
| 7 | `explicit:STRING_OP` | 162 | 5.0% | 3 | 407 | +0.01 | 162 | +0 |
| 8 | `explicit:ARRAY/FRAME_OP` | 159 | 4.9% | 0 | 506 | +0.00 | 159 | +0 |
| 9 | `explicit:RUNTIME_CALL_FRAME` | 159 | 4.9% | 0 | 506 | +0.00 | 159 | +0 |
| 10 | `underflow:binop` | 159 | 4.9% | 47 | 209 | +0.23 | 93 | +66 |
| 11 | `call_indirect_unresolved` | 127 | 3.9% | 24 | 129 | +0.12 | 127 | +0 |
| 12 | `explicit:RUNTIME_THUNK_C` | 114 | 3.5% | 57 | 114 | +0.28 | 114 | +0 |
| 13 | `call_unresolved` | 58 | 1.8% | 22 | 58 | +0.11 | 58 | +0 |
| 14 | `underflow:prop_set_val` | 21 | 0.7% | 0 | 21 | +0.00 | 38 | -17 |
| 15 | `underflow:store` | 14 | 0.4% | 1 | 14 | +0.00 | 10 | +4 |
| 16 | `underflow:array_val` | 11 | 0.3% | 0 | 11 | +0.00 | 36 | -25 |
| 17 | `underflow:if_cond` | 11 | 0.3% | 0 | 11 | +0.00 | 23 | -12 |
| 18 | `underflow:fbinop` | 9 | 0.3% | 0 | 11 | +0.00 | 36 | -27 |
| 19 | `underflow:array_idx` | 2 | 0.1% | 0 | 2 | +0.00 | 2 | +0 |
| 20 | `underflow:chr` | 2 | 0.1% | 0 | 2 | +0.00 | 0 | +2 |

根因種類數分布（partial 敘述）：1 種×2,362、2 種×412、3 種×39、4 種×350、5 種×63、6 種×16、7 種×3。組合 Top 10：`unknown` 2,204；`explicit:RUNTIME_OP_10 + explicit:RUNTIME_OP_32 + explicit:RUNTIME_OP_DESC84 + explicit:VARIANT_FRAME_OP` 268；`explicit:VARIANT_FRAME_OP + unknown` 110；`underflow:binop + unknown` 109；`explicit:ARRAY/FRAME_OP + explicit:RUNTIME_CALL_FRAME + explicit:STRING_OP + explicit:STRING_OP_B` 76；`call_indirect_unresolved + explicit:ARRAY/FRAME_OP + explicit:RUNTIME_CALL_FRAME + explicit:STRING_OP + explicit:STRING_OP_B` 63；`explicit:RUNTIME_THUNK_C` 57；`explicit:RUNTIME_THUNK_C + unknown` 53；`underflow:binop` 47；`call_unresolved + unknown` 35。

解讀（供第九輪整合驗證排序）：

- 剩餘前 10 大根因（合計）：`unknown` 含 2,925（唯一 2,290）；`family` 含 1,368（唯一 1,076）；`explicit:VARIANT_FRAME_OP` 含 417（唯一 0）；`explicit:RUNTIME_OP_10` 含 295（唯一 0）；`explicit:RUNTIME_OP_DESC84` 含 284（唯一 0）；`explicit:RUNTIME_OP_32` 含 269（唯一 0）；`call_indirect_unresolved` 含 253（唯一 71）；`underflow:binop` 含 227（唯一 85）；`explicit:STRING_OP_B` 含 180（唯一 3）；`explicit:STRING_OP` 含 162（唯一 3）。
- VB2 partial 1,702 仍以 family 為主（1,368 句、唯一 1,076；family token 2,019 次、10 種家族），unknown 已大幅退場；VB3 partial 3,245 以 unknown 為主（2,679 句、唯一 2,204；unknown token 4,705 次、499 種）。兩版下一步仍不對稱：VB2 攻 family 細分/族規則，VB3 攻 unknown handler 命名。
- explicit 類多為整段序列共現（唯一根因低或 0 者單修增益為 0），排序須看組合表而非單項含根因數；underflow 多為次生症狀（與 family/unknown/explicit 共現），主因修好後可能自行消失或轉形。唯一根因增益皆為上界，實作後須重跑本腳本驗證（修好可能暴露新 underflow/未對應）。
- VB2 family token 前列（保留敘述內）：`ARRAY_FAMILY`×308、`LOAD/STORE_FAMILY`×303、`CALL/LOCAL_FAMILY`×280、`BRANCH/FOR_FAMILY`×227、`CONST/TYPE_DESC_FAMILY`×193、`PROP/CTL_FAMILY`×181、`ARITH/CMP_FAMILY`×181、`RUNTIME_DISPATCH_FAMILY`×128、`BRANCH/END_FAMILY`×120、`VARIANT/STRING_RUNTIME_FAMILY`×98。
- VB3 unknown token 前列（保留敘述內）：`0x7604`×92、`0x34b4`×89、`0x1060`×75、`0x3dc0`×74、`0x0d57`×74、`0x756a`×73、`0x6132`×71、`0x3503`×66、`0x77b8`×66、`0x39b9`×65、`0x75f5`×64、`0x10f1`×63、`0x4c14`×63、`0x38ef`×62、`0x52f4`×58。

### 3.3 已消除/大幅減少的基線根因（第八輪成效對照）

| 根因 | 基線含根因 | 現況含根因 | 增減 |
|---|---:|---:|---:|
| `explicit:RUNTIME_CALL_793F` | 507 | 0 | -507 |
| `explicit:RUNTIME_THUNK_B` | 230 | 0 | -230 |
| `explicit:RUNTIME_CALL` | 158 | 0 | -158 |
| `explicit:PUSH_浮點常數` | 108 | 0 | -108 |
| `explicit:RUNTIME_THUNK` | 69 | 0 | -69 |
| `underflow:variant_op` | 71 | 3 | -68 |
| `explicit:RUNTIME_CALL_B` | 50 | 0 | -50 |
| `underflow:prop_set_val` | 52 | 23 | -29 |

（僅列基線含根因 ≥50 且現況降至一半以下者；全表見 stats.json `vb23_compare`。）

### 3.4 restored 內保守渲染現況（不計 partial、語意缺漏）

rendered 層（渲染文字含標記，含跨敘述堆疊攜帶；分母 restored 22,803）：

| 標記 | restored 敘述（現況） | partial 敘述 | 出現次數 | 基線 restored 敘述 |
|---|---:|---:|---:|---:|
| `desc_identity_name` | 19,125 | 2,555 | 35,252 | 17,198 |
| `prop_identity_name` | 5,668 | 508 | 6,827 | 1,084 |
| `if_goto_structure` | 3,228 | 581 | 3,809 | 2,766 |
| `goto_rendering` | 1,404 | 320 | 1,898 | 1,335 |
| `for_next_comment_only` | 372 | 84 | 472 | 351 |
| `frame_cleanup_comment` | 325 | 267 | 594 | 73 |
| `method_args_unknown` | 191 | 73 | 264 | 189 |
| `for_setup_rendered` | 147 | 5 | 152 | 0 |
| `select_expr_rendered` | 140 | 0 | 140 | 0 |
| `arg_ref_rendering` | 111 | 29 | 158 | 111 |
| `frame_placeholder` | 66 | 40 | 106 | 64 |
| `empty_no_expr` | 11 | 193 | 204 | 14 |
| `explicit_fallback_ellipsis` | 0 | 610 | 610 | 0 |
| `question_mark_placeholder` | 0 | 294 | 346 | 0 |
| `unresolved_call_name` | 0 | 221 | 221 | 0 |

token 層（敘述含觸發 token；述詞已依第八輪現版更新：Variant OP_TABLE/TYPE_CHECK 定案 +/- 不列 placeholder、BOOL_CMP 方向定案不列推定、FOR_SETUP_INT/NEXT_INT 已渲染不列註解、SELECT 已渲染運算式改列 select_expr_rendered——與基線 token 層數字不可直接比，rendered 層可比）：

| 類別 | restored 敘述 | partial 敘述 | token 次數 | 說明 |
|---|---:|---:|---:|---|
| `prop_identity_name` | 6,327 | 847 | 8,527 | 屬性 prop_xx 身分名（真屬性名未還原，設計如此） |
| `type_info_dropped` | 5,863 | 1,603 | 10,326 | TYPE_DESC/PUSH_TYPE 型別資訊靜默丟棄 |
| `if_goto_structure` | 3,228 | 581 | 3,824 | If (cond) = False Then GoTo @addr，區塊結構未還原 |
| `goto_rendering` | 1,404 | 320 | 1,898 | BRANCH 渲染 GoTo @addr |
| `coercion_dropped` | 1,060 | 827 | 3,795 | 型別轉換 token 靜默丟棄 |
| `push_zero_kind_dropped` | 991 | 159 | 1,215 | PUSH_0B/0C 皆渲染 0，kind 差異丟棄 |
| `prop_idx_index_dropped` | 811 | 145 | 1,011 | GET/SET_PROP_IDX、LOAD_PROP_REF 只推描述子名，索引運算式未入運算式 |
| `variant_op_assumed` | 504 | 120 | 715 | Variant 運算子推定渲染（VARIANT_AND→And 已證實、VB2 VARIANT_CMP→=） |
| `dim_silent` | 492 | 192 | 826 | DIM_/ARRAY_BOUNDS/INIT_LOCAL 靜默丟棄，宣告不渲染 |
| `method_args_unknown` | 385 | 160 | 545 | method 引數個數未定案 obj.method_N(...)，引數全缺 |
| `for_next_comment_only` | 372 | 84 | 472 | For/Next 只渲染註解（不含已渲染 For var=/Next var 的 FOR_SETUP_INT/NEXT_INT） |
| `frame_cleanup_comment` | 325 | 267 | 594 | CALL_FRAME 只渲染註解 ' frame cleanup |
| `for_setup_rendered` | 147 | 9 | 156 | For var = start To limit 已渲染（FOR_SETUP_INT） |
| `next_rendered` | 140 | 4 | 144 | Next var 已渲染（NEXT_INT） |
| `select_expr_rendered` | 140 | 0 | 140 | Select Case 運算式已渲染（Case 值/本體邊界仍缺） |
| `arg_ref_rendering` | 134 | 65 | 283 | arg_ref(...)/arg_ref_N 引數框渲染 |
| `adj_sp_frame` | 62 | 23 | 85 | ADJ_SP frame_space 佔位/彈堆疊 |
| `store_local_variant_identity` | 37 | 58 | 95 | STORE_LOCAL_VARIANT 渲染 local_variant_N 身分名 |
| `push_frame_words` | 2 | 65 | 67 | PUSH_FRAME_WORDS 渲染 frame_words 佔位 |
| `variant_op_placeholder` | 0 | 0 | 0 | Variant 運算子未定案 placeholder（現版僅 VB3 VARIANT_CMP；OP_TABLE/TYPE_CHECK 已定案 +/-） |
| `select_comment_only` | 0 | 0 | 0 | Select 只渲染註解（現版已渲染 Select Case 運算式，應為 0） |
| `bool_cmp_direction_inferred` | 0 | 0 | 0 | BOOL_CMP 方向推定（第八輪已定案 <=/>=，應為 0） |

token 層有、rendered 層無（restored 敘述含觸發 token 但最終渲染行不含對應標記，語意在堆疊殘留中遺失或攜帶至他敘述）：`prop_identity_name` 679 句、`method_args_unknown` 216 句、`arg_ref_rendering` 32 句。method 類此落差最大，嚴格敏感度以 rendered 層（讀者可見）計，token 層為暴露上界。

嚴格敏感度（restored 內註解/placeholder 聯集降級）：ALL 899 句 -> 21,904/27,750（78.9%）；VB2 444 句 -> 69.8%；VB3 455 句 -> 82.1%。身分名/If…GoTo/GoTo/型別資訊丟棄等設計性保守類不降級、另指標追蹤（同 VB1 §2.1）。

## 4. 整合規格（供第九輪整合，非本研究實作）

### 4.1 VB1 計數函數改法

現況：`pseudo_basic_proc_v5` 的 `stats` 只有 statements/restored/partial，`render_statement_v5` 回傳 `(text, restored_bool)`，結構覆寫（Select/Case/End Select/Loop/Do/Exit）在 proc 層硬設 `restored=True`，partial 幾乎不觸發。

建議最小改法（不改渲染文字、只改計數）：

1. 新增純函數 `classify_vb1_strict(text) -> set[str]`（本腳本 `classify_vb1` 為規格原型：先剝字串字面、切 code/comment，再判 comment_only/explicit_guess/placeholder_*/return_exit_ambiguity/bare_exit_fallback/identity_name/goto_at 等旗標），附單元測試（字串內 ?/.../推測不得誤判、Const 未加引號、Left$?、Method_N、modeN、Static/Currency 各至少一例）。
2. `pseudo_basic_proc_v5` 每敘述渲染後（結構覆寫之後）統一分類，`stats` 擴充：

```python
stats = {"statements": 0, "restored": 0,          # 寬鬆（舊口徑，保留）
         "restored_strict": 0,                    # Strict-A 同分母分子
         "statements_exec": 0,                    # 可執行分母
         "restored_strict_exec": 0,               # Strict-A 可執行分子
         "strict_reasons": Counter(),             # 降級原因（旗標計數）
         "identity_name_stmts": 0, ...}           # 身分名追蹤（不降級）
# 每敘述：flags = classify_vb1_strict(text)
#   restored（寬鬆）照舊；strict_bad = flags & STRICT_FLAGS
#   if not strict_bad: restored_strict += 1
#   if not flags & {comment_only, return_exit_ambiguity}:
#       statements_exec += 1; if not strict_bad: restored_strict_exec += 1
```

3. `analyze()` totals 新增 `pseudo_restored_strict`、`pseudo_statements_exec`、`pseudo_restored_strict_exec`、`pseudo_strict_reasons`；既有 `pseudo_restored` 保留為寬鬆別名（相容 GUI/測試/外部引用），文件明示其口徑。
4. 完成度：保留 `completion.percent`（寬鬆），新增 `completion_strict`（同分母）與 `completion_strict_exec`（可執行分母），公式同七元件、僅偽 Basic 元件換率。GUI 總覽與 README 並列三口徑（§2.4 格式），勿只顯示嚴格值造成與舊版不可比。
5. `test_samples.py`：寬鬆下限不動；新增 Strict-A 同分母與可執行分母下限（本報告 §2.3 逐支實測值，容許 0.2pp 浮點差），只能升不能降。
6. 後續消除降級原因的優先序（增益以瀑布增量計）：明標推測身分定案（1,080 句，方法碼 375 為最大宗）> 型別未定/placeholder ? > Const 未加引號（呈現 bug，先修）；註解/Return/Exit 不靠消除、靠分母口徑。

### 4.2 VB2/VB3 計數與驗證

1. `_vb23_pseudo_proc` 將 `reasons` Counter 匯入 `stats`（`pseudo_partial_reasons`，逐敘述 delta 或至少程序合計），未來盤點免注入；同時匯出保守渲染計數（method/for 註解/frame 註解/variant_op/empty）供嚴格敏感度追蹤。
2. 第九輪整合驗證以本報告 §3 為基線：逐支 restored/partial、群組與明細含根因/唯一/token 數、rendered 保守類，皆須與 `stats.json` 對帳；唯一根因增益為上界，實作後重跑 `analyze_tighten.py` 驗證實際增益與新暴露根因。
3. 若 VB2/VB3 亦採嚴格口徑，降級集合與 VB1 一致（註解/placeholder），現況影響 ALL 899 句（82.2% -> 78.9%）；身分名/結構未還原不降級、另指標追蹤，避免反灌水。

## 5. 產出檔案

`report.md`（本檔）、`stats.json`（逐支/合計/瀑布/旗標/範例、VB2/VB3 逐支/群組/明細/組合/保守渲染/基線對照全表）、`analyze_tighten.py`（可重跑）。
