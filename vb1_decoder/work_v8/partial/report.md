# 第八輪研究A：VB2/VB3 partial 敘述根因分類盤點

只研究、不改 `vb1_decoder.py` 本體；樣本/runtime 只靜態分析、絕不執行。產出：`partial_stats.py`（本報告與 `stats.json` 皆由其產生，可重跑）。

## 方法與驗證

- `_vb23_pseudo_proc` 的 `reasons` Counter 未匯出：以 `inspect.getsource` 複製函式原始碼，四處最小注入（改名、新增 `stmt_records`、敘述前快照 `reasons`、敘述後記錄 delta/token/rendered 並回傳），每處注入點 assert 恰出現 1 次；注入版在模組命名空間副本中 exec。
- monkeypatch 包裝器對**每個程序**同時跑原函式與注入版，assert `lines` 與 `stats` 全等（20 支共 1206 個程序全過）。
- 逐支 assert：注入版彙總 statements/restored = `analyze()` totals 的 `pseudo_statements`/`pseudo_restored`，且 = 第七輪公布數字（16 支 `work_v7/stats_v7.json` + 盲測 4 支 `work_v7/blind/results.json`，含未登記 `test_samples` 的 CLOCKSOL）。20/20 一致。
- 已知 16 支小計複核：VB2 4,917/6,949、VB3 14,799/19,051，與背景數字（4917/6949、14799/19051）相同；加盲測 4 支後見下表。
- `vb1_decoder.py` SHA-256 `44e8f42d7e514e3f879ccd2b7c6904e8bdd05e38f59126846338017db69319e7`，跑前跑後相同（本體未改）。
- 口徑：敘述 = BOS 切分、meaningful 過濾後保留者（Else/End If 標記行不計）；`含根因敘述` = delta 含該根因；`唯一根因敘述` = delta 根因種類恰一種（修好至多直接轉 restored 的上界）；`token/事件次數` = delta 計數總和（underflow 為 pop 失敗次數，其餘為 token 事件）。

## 總覽（20 支）

| 樣本 | 版 | 來源 | restored | statements | partial | restored% | 程序 |
|---|---|---|---:|---:|---:|---:|---:|
| HANGEM.EXE | VB2 | known | 968 | 1,176 | 208 | 82.3% | 28 |
| BALLCLIM.EXE | VB2 | known | 104 | 210 | 106 | 49.5% | 10 |
| FS.EXE | VB2 | known | 766 | 1,188 | 422 | 64.5% | 84 |
| DBLMATCH.EXE | VB2 | known | 498 | 910 | 412 | 54.7% | 89 |
| NEDWORLD.EXE | VB2 | known | 1,326 | 1,640 | 314 | 80.8% | 73 |
| ZANTI05.EXE | VB2 | known | 412 | 570 | 158 | 72.3% | 38 |
| KINGCORN.EXE | VB2 | known | 722 | 985 | 263 | 73.3% | 61 |
| ICICLE.EXE | VB2 | known | 121 | 270 | 149 | 44.8% | 27 |
| GOLF.EXE | VB2 | blind | 118 | 150 | 32 | 78.7% | 26 |
| 3DXWD.EXE | VB3 | known | 7,170 | 9,125 | 1,955 | 78.6% | 141 |
| BOGLE.EXE | VB3 | known | 441 | 1,025 | 584 | 43.0% | 62 |
| NOISY.EXE | VB3 | known | 563 | 1,043 | 480 | 54.0% | 63 |
| AMAZONS.EXE | VB3 | known | 375 | 681 | 306 | 55.1% | 32 |
| ACCORD.EXE | VB3 | known | 78 | 257 | 179 | 30.4% | 29 |
| SWATM.EXE | VB3 | known | 1,085 | 1,443 | 358 | 75.2% | 68 |
| WINTRIV.EXE | VB3 | known | 182 | 228 | 46 | 79.8% | 27 |
| BCRYP.EXE | VB3 | known | 4,905 | 5,249 | 344 | 93.5% | 242 |
| CARDWAR2.EXE | VB3 | blind | 192 | 519 | 327 | 37.0% | 29 |
| CLOCKSOL.EXE | VB3 | blind | 161 | 490 | 329 | 32.9% | 39 |
| TTT.EXE | VB3 | blind | 297 | 591 | 294 | 50.2% | 38 |
| **VB2 合計** | | | **5,035** | **7,099** | **2,064** | **70.9%** | |
| **VB3 合計** | | | **15,449** | **20,651** | **5,202** | **74.8%** | |
| **ALL 合計** | | | **20,484** | **27,750** | **7,266** | **73.8%** | |

## 「無 reasons 但 partial」不可能——確認

原碼 `partial = sum(reasons.values()) > before`，partial 與「本敘述 reasons 有增量」同義，結構上不可能無 reasons 而 partial。實測 20 支：partial 且 delta 空 = 0、restored 且 delta 非空 = 0，與定義一致。

## 根因群組（合計，依含根因敘述排序）

| # | 根因 | 含根因敘述 | 佔 partial | 唯一根因敘述 | token/事件次數 | 唯一全修增益(pp) |
|---:|---|---:|---:|---:|---:|---:|
| 1 | `unknown` | 4,261 | 58.6% | 3,410 | 7,575 | +12.29 |
| 2 | `explicit（合計）` | 1,833 | 25.2% | 1,164 | 5,442 | +4.19 |
| 3 | `family` | 1,701 | 23.4% | 1,209 | 2,690 | +4.36 |
| 4 | `underflow（合計）` | 536 | 7.4% | 144 | 632 | +0.52 |
| 5 | `call_indirect_unresolved` | 253 | 3.5% | 60 | 255 | +0.22 |
| 6 | `call_unresolved` | 64 | 0.9% | 28 | 64 | +0.10 |

註：群組 `stmt_with` 以敘述為單位去重（同敘述多個 explicit 只計 1）；群組間重疊（同敘述可含多群組），合計大於 partial。
原碼 `pop(why)` 可能的 underflow why 中，20 支未發生者：`underflow:prop_resolve`、`underflow:prop_set_target`、`underflow:arg_store`、`underflow:store_variant`、`underflow:neg`、`underflow:abs`、`underflow:bool_cmp`、`underflow:adj_sp`（其餘 why 見明細表，逐項全列）。

## 根因明細 ALL（partial 7,266 / statements 27,750，依含根因敘述排序）

| # | 根因 | 含根因敘述 | 佔 partial | 唯一根因敘述 | token/事件次數 | 唯一全修增益(pp) |
|---:|---|---:|---:|---:|---:|---:|
| 1 | `unknown` | 4,261 | 58.6% | 3,410 | 7,575 | +12.29 |
| 2 | `family` | 1,701 | 23.4% | 1,209 | 2,690 | +4.36 |
| 3 | `explicit:RUNTIME_CALL_793F` | 507 | 7.0% | 288 | 1,030 | +1.04 |
| 4 | `explicit:VARIANT_FRAME_OP` | 417 | 5.7% | 0 | 417 | +0.00 |
| 5 | `explicit:RUNTIME_OP_10` | 295 | 4.1% | 0 | 295 | +0.00 |
| 6 | `explicit:RUNTIME_OP_DESC84` | 284 | 3.9% | 0 | 284 | +0.00 |
| 7 | `explicit:RUNTIME_OP_32` | 269 | 3.7% | 0 | 269 | +0.00 |
| 8 | `call_indirect_unresolved` | 253 | 3.5% | 60 | 255 | +0.22 |
| 9 | `explicit:RUNTIME_THUNK_B` | 230 | 3.2% | 200 | 233 | +0.72 |
| 10 | `explicit:STRING_OP_B` | 180 | 2.5% | 3 | 180 | +0.01 |
| 11 | `underflow:binop` | 178 | 2.5% | 112 | 213 | +0.40 |
| 12 | `explicit:STRING_OP` | 162 | 2.2% | 3 | 407 | +0.01 |
| 13 | `explicit:ARRAY/FRAME_OP` | 159 | 2.2% | 0 | 506 | +0.00 |
| 14 | `explicit:RUNTIME_CALL_FRAME` | 159 | 2.2% | 0 | 506 | +0.00 |
| 15 | `explicit:RUNTIME_CALL` | 158 | 2.2% | 31 | 292 | +0.11 |
| 16 | `explicit:RUNTIME_THUNK_C` | 114 | 1.6% | 47 | 114 | +0.17 |
| 17 | `explicit:PUSH_浮點常數` | 108 | 1.5% | 105 | 108 | +0.38 |
| 18 | `explicit:RUNTIME_STMT` | 86 | 1.2% | 0 | 86 | +0.00 |
| 19 | `explicit:ARG_FRAME` | 84 | 1.2% | 0 | 84 | +0.00 |
| 20 | `underflow:variant_op` | 71 | 1.0% | 2 | 104 | +0.01 |
| 21 | `explicit:RUNTIME_THUNK` | 69 | 0.9% | 10 | 304 | +0.04 |
| 22 | `call_unresolved` | 64 | 0.9% | 28 | 64 | +0.10 |
| 23 | `explicit:RUNTIME_FARCALL` | 63 | 0.9% | 2 | 176 | +0.01 |
| 24 | `underflow:prop_set_val` | 52 | 0.7% | 0 | 52 | +0.00 |
| 25 | `explicit:RUNTIME_CALL_C` | 51 | 0.7% | 14 | 51 | +0.05 |
| 26 | `explicit:RUNTIME_CALL_B` | 50 | 0.7% | 13 | 100 | +0.05 |
| 27 | `underflow:if_cond` | 44 | 0.6% | 20 | 44 | +0.07 |
| 28 | `underflow:prop_get` | 39 | 0.5% | 0 | 39 | +0.00 |
| 29 | `underflow:fbinop` | 36 | 0.5% | 0 | 54 | +0.00 |
| 30 | `underflow:array_val` | 36 | 0.5% | 0 | 36 | +0.00 |
| 31 | `underflow:store` | 33 | 0.5% | 1 | 33 | +0.00 |
| 32 | `underflow:string_store` | 28 | 0.4% | 0 | 28 | +0.00 |
| 33 | `underflow:method_obj` | 18 | 0.2% | 1 | 18 | +0.00 |
| 34 | `underflow:case_test` | 8 | 0.1% | 8 | 8 | +0.03 |
| 35 | `underflow:array_idx` | 3 | 0.0% | 0 | 3 | +0.00 |

## 根因明細 VB2（partial 2,064 / statements 7,099，依含根因敘述排序）

| # | 根因 | 含根因敘述 | 佔 partial | 唯一根因敘述 | token/事件次數 | 唯一全修增益(pp) |
|---:|---|---:|---:|---:|---:|---:|
| 1 | `family` | 1,701 | 82.4% | 1,209 | 2,690 | +17.03 |
| 2 | `unknown` | 246 | 11.9% | 66 | 281 | +0.93 |
| 3 | `explicit:RUNTIME_CALL` | 158 | 7.7% | 31 | 292 | +0.44 |
| 4 | `call_indirect_unresolved` | 126 | 6.1% | 39 | 126 | +0.55 |
| 5 | `explicit:RUNTIME_STMT` | 86 | 4.2% | 0 | 86 | +0.00 |
| 6 | `underflow:binop` | 85 | 4.1% | 66 | 93 | +0.93 |
| 7 | `explicit:ARG_FRAME` | 84 | 4.1% | 0 | 84 | +0.00 |
| 8 | `explicit:RUNTIME_FARCALL` | 63 | 3.0% | 2 | 176 | +0.03 |
| 9 | `underflow:variant_op` | 56 | 2.7% | 1 | 86 | +0.01 |
| 10 | `explicit:RUNTIME_CALL_C` | 51 | 2.5% | 14 | 51 | +0.20 |
| 11 | `explicit:RUNTIME_CALL_B` | 50 | 2.4% | 13 | 100 | +0.18 |
| 12 | `underflow:string_store` | 28 | 1.4% | 0 | 28 | +0.00 |
| 13 | `underflow:store` | 23 | 1.1% | 0 | 23 | +0.00 |
| 14 | `underflow:if_cond` | 21 | 1.0% | 20 | 21 | +0.28 |
| 15 | `underflow:prop_set_val` | 14 | 0.7% | 0 | 14 | +0.00 |
| 16 | `underflow:case_test` | 8 | 0.4% | 8 | 8 | +0.11 |
| 17 | `call_unresolved` | 6 | 0.3% | 6 | 6 | +0.08 |
| 18 | `underflow:array_idx` | 1 | 0.1% | 0 | 1 | +0.00 |

## 根因明細 VB3（partial 5,202 / statements 20,651，依含根因敘述排序）

| # | 根因 | 含根因敘述 | 佔 partial | 唯一根因敘述 | token/事件次數 | 唯一全修增益(pp) |
|---:|---|---:|---:|---:|---:|---:|
| 1 | `unknown` | 4,015 | 77.2% | 3,344 | 7,294 | +16.19 |
| 2 | `explicit:RUNTIME_CALL_793F` | 507 | 9.8% | 288 | 1,030 | +1.39 |
| 3 | `explicit:VARIANT_FRAME_OP` | 417 | 8.0% | 0 | 417 | +0.00 |
| 4 | `explicit:RUNTIME_OP_10` | 295 | 5.7% | 0 | 295 | +0.00 |
| 5 | `explicit:RUNTIME_OP_DESC84` | 284 | 5.5% | 0 | 284 | +0.00 |
| 6 | `explicit:RUNTIME_OP_32` | 269 | 5.2% | 0 | 269 | +0.00 |
| 7 | `explicit:RUNTIME_THUNK_B` | 230 | 4.4% | 200 | 233 | +0.97 |
| 8 | `explicit:STRING_OP_B` | 180 | 3.5% | 3 | 180 | +0.01 |
| 9 | `explicit:STRING_OP` | 162 | 3.1% | 3 | 407 | +0.01 |
| 10 | `explicit:ARRAY/FRAME_OP` | 159 | 3.1% | 0 | 506 | +0.00 |
| 11 | `explicit:RUNTIME_CALL_FRAME` | 159 | 3.1% | 0 | 506 | +0.00 |
| 12 | `call_indirect_unresolved` | 127 | 2.4% | 21 | 129 | +0.10 |
| 13 | `explicit:RUNTIME_THUNK_C` | 114 | 2.2% | 47 | 114 | +0.23 |
| 14 | `explicit:PUSH_浮點常數` | 108 | 2.1% | 105 | 108 | +0.51 |
| 15 | `underflow:binop` | 93 | 1.8% | 46 | 120 | +0.22 |
| 16 | `explicit:RUNTIME_THUNK` | 69 | 1.3% | 10 | 304 | +0.05 |
| 17 | `call_unresolved` | 58 | 1.1% | 22 | 58 | +0.11 |
| 18 | `underflow:prop_get` | 39 | 0.8% | 0 | 39 | +0.00 |
| 19 | `underflow:prop_set_val` | 38 | 0.7% | 0 | 38 | +0.00 |
| 20 | `underflow:fbinop` | 36 | 0.7% | 0 | 54 | +0.00 |
| 21 | `underflow:array_val` | 36 | 0.7% | 0 | 36 | +0.00 |
| 22 | `underflow:if_cond` | 23 | 0.4% | 0 | 23 | +0.00 |
| 23 | `underflow:method_obj` | 18 | 0.3% | 1 | 18 | +0.00 |
| 24 | `underflow:variant_op` | 15 | 0.3% | 1 | 18 | +0.00 |
| 25 | `underflow:store` | 10 | 0.2% | 1 | 10 | +0.00 |
| 26 | `underflow:array_idx` | 2 | 0.0% | 0 | 2 | +0.00 |

## 根因組合 Top 25（合計）

| 組合 | 敘述數 |
|---|---:|
| `unknown` | 3,410 |
| `family` | 1,209 |
| `explicit:RUNTIME_CALL_793F` | 288 |
| `explicit:RUNTIME_OP_10 + explicit:RUNTIME_OP_32 + explicit:RUNTIME_OP_DESC84 + explicit:VARIANT_FRAME_OP` | 264 |
| `explicit:RUNTIME_THUNK_B` | 200 |
| `underflow:binop` | 112 |
| `family + unknown` | 111 |
| `explicit:PUSH_浮點常數` | 105 |
| `explicit:ARRAY/FRAME_OP + explicit:RUNTIME_CALL_FRAME + explicit:STRING_OP + explicit:STRING_OP_B` | 76 |
| `explicit:VARIANT_FRAME_OP + unknown` | 71 |
| `call_indirect_unresolved` | 60 |
| `explicit:ARG_FRAME + explicit:RUNTIME_STMT` | 56 |
| `explicit:RUNTIME_CALL + family` | 54 |
| `family + underflow:variant_op` | 52 |
| `explicit:RUNTIME_CALL_793F + unknown` | 52 |
| `call_indirect_unresolved + explicit:RUNTIME_FARCALL + family` | 48 |
| `explicit:RUNTIME_THUNK_C` | 47 |
| `underflow:binop + unknown` | 39 |
| `explicit:RUNTIME_CALL_793F + explicit:VARIANT_FRAME_OP + unknown` | 39 |
| `underflow:prop_get + unknown` | 37 |
| `call_indirect_unresolved + explicit:ARRAY/FRAME_OP + explicit:RUNTIME_CALL_793F + explicit:RUNTIME_CALL_FRAME + explicit:STRING_OP + explicit:STRING_OP_B` | 37 |
| `underflow:prop_set_val + unknown` | 35 |
| `underflow:array_val + unknown` | 35 |
| `call_unresolved + unknown` | 35 |
| `underflow:fbinop + unknown` | 32 |

- VB2 partial 敘述的根因種類數分布：1 種×1,475、2 種×449、3 種×126、4 種×14。
- VB3 partial 敘述的根因種類數分布：1 種×4,092、2 種×545、3 種×133、4 種×346、5 種×30、6 種×44、7 種×12。
- ALL partial 敘述的根因種類數分布：1 種×5,567、2 種×994、3 種×259、4 種×360、5 種×30、6 種×44、7 種×12。

群組共現（同敘述同時含兩群組；對角線 = 該群組含根因敘述數）：

- VB2：`explicit（合計） × family` 215；`family × unknown` 164；`family × underflow（合計）` 139；`call_indirect_unresolved × family` 76；`explicit（合計） × unknown` 60；`call_indirect_unresolved × explicit（合計）` 60；`underflow（合計） × unknown` 9；`call_indirect_unresolved × unknown` 5
- VB3：`explicit（合計） × unknown` 366；`underflow（合計） × unknown` 251；`call_indirect_unresolved × explicit（合計）` 85；`call_indirect_unresolved × unknown` 43；`call_unresolved × unknown` 36；`explicit（合計） × underflow（合計）` 2；`call_unresolved × explicit（合計）` 1
- ALL：`explicit（合計） × unknown` 426；`underflow（合計） × unknown` 260；`explicit（合計） × family` 215；`family × unknown` 164；`call_indirect_unresolved × explicit（合計）` 145；`family × underflow（合計）` 139；`call_indirect_unresolved × family` 76；`call_indirect_unresolved × unknown` 48

## family / unknown 明細（token 層）

- **VB2** family token（保留敘述內） 2,690：`LOAD/STORE_FAMILY`×630, `ARRAY_FAMILY`×475, `CALL/LOCAL_FAMILY`×280, `ARITH/CMP_FAMILY`×269, `CONST/TYPE_DESC_FAMILY`×260, `BRANCH/FOR_FAMILY`×227, `PROP/CTL_FAMILY`×181, `RUNTIME_DISPATCH_FAMILY`×150, `BRANCH/END_FAMILY`×120, `VARIANT/STRING_RUNTIME_FAMILY`×98
- **VB2** unknown token（保留敘述內） 281：`0x2108`×35, `0x692d`×28, `0x6e0e`×19, `0x4320`×18, `0x6a1c`×18, `0x6587`×16, `0x603d`×14, `0x6958`×12, `0x4fe5`×10, `0x63b2`×9, `0x6946`×9, `0x6d9c`×9, `0x659f`×8, `0x6952`×7, `0x6399`×7
- **VB3** family token（保留敘述內） 0：無
- **VB3** unknown token（保留敘述內） 7,294：`0x4ca8`×571, `0x4fc3`×344, `0x2f3b`×196, `0x1a7e`×156, `0x31c2`×156, `0x1c8a`×144, `0x4a7f`×98, `0x4eb0`×93, `0x7604`×92, `0x3c3d`×89, `0x34b4`×89, `0x3b89`×88, `0x6823`×80, `0x2f74`×79, `0x3200`×79
- **ALL** family token（保留敘述內） 2,690：`LOAD/STORE_FAMILY`×630, `ARRAY_FAMILY`×475, `CALL/LOCAL_FAMILY`×280, `ARITH/CMP_FAMILY`×269, `CONST/TYPE_DESC_FAMILY`×260, `BRANCH/FOR_FAMILY`×227, `PROP/CTL_FAMILY`×181, `RUNTIME_DISPATCH_FAMILY`×150, `BRANCH/END_FAMILY`×120, `VARIANT/STRING_RUNTIME_FAMILY`×98
- **ALL** unknown token（保留敘述內） 7,575：`0x4ca8`×571, `0x4fc3`×344, `0x2f3b`×196, `0x1a7e`×156, `0x31c2`×156, `0x1c8a`×144, `0x4a7f`×98, `0x4eb0`×93, `0x7604`×92, `0x3c3d`×89, `0x34b4`×89, `0x3b89`×88, `0x6823`×80, `0x2f74`×79, `0x3200`×79

註：family/unknown token 若落在被 meaningful 過濾掉的敘述（純清理/標記）不計入上表；reasons 的 family/unknown 事件數只計保留敘述，與上表 token 數應相等（見 stats.json `family_token_in_partial`/`unknown_token_in_partial`）。

## 保守渲染盤點（不計 partial、語意缺漏但計 restored）

### token 層（含觸發 token 的敘述；family/unknown 先攔截者不計）

#### ALL（restored 20,484）

| 類別 | restored 敘述 | 佔 restored | partial 敘述 | token 次數 | 說明 |
|---|---:|---:|---:|---:|---|
| `prop_identity_name` | 5,736 | 28.0% | 1,438 | 8,527 | 屬性 get/set/resolve 渲染 prop_xx 身分名，真屬性名未還原 |
| `type_info_dropped` | 4,675 | 22.8% | 2,767 | 10,302 | TYPE_DESC/PUSH_TYPE 型別資訊靜默丟棄 |
| `if_goto_structure` | 2,766 | 13.5% | 1,013 | 3,794 | If 渲染 If (cond) = False Then GoTo @addr，區塊結構未還原 |
| `goto_rendering` | 1,335 | 6.5% | 389 | 1,898 | BRANCH 渲染 GoTo @addr，結構化控制流未還原 |
| `push_zero_kind_dropped` | 957 | 4.7% | 193 | 1,215 | PUSH_0B/PUSH_0C 皆渲染 0，kind 差異丟棄 |
| `coercion_dropped` | 535 | 2.6% | 1,334 | 3,715 | 型別轉換 token（COERCE_DISPATCH/INT_TO_/SINGLE_TO_/VARIANT_DISPATCH）靜默丟棄，轉換語意缺漏 |
| `variant_op_assumed` | 444 | 2.2% | 180 | 715 | Variant 運算子以推定渲染（VARIANT_AND→And；VB2 VARIANT_CMP→=） |
| `for_next_comment_only` | 351 | 1.7% | 105 | 472 | For/Next 只渲染註解 ' FOR_... @addr，迴圈變數/起訖/步進全缺 |
| `variant_op_placeholder` | 313 | 1.5% | 455 | 1,702 | Variant 運算子未定案，渲染 (a variant_op b) placeholder（VARIANT_OP_TABLE(_B)/VARIANT_TYPE_CHECK(_B)，及 VB3 VARIANT_CMP） |
| `dim_silent` | 229 | 1.1% | 138 | 482 | DIM_/ARRAY_BOUNDS/INIT_LOCAL 靜默丟棄，宣告不渲染 |
| `bool_cmp_direction_inferred` | 211 | 1.0% | 2 | 421 | BOOL_CMP 方向（>= / >）為 handler jcc 推定，非定案 |
| `prop_idx_index_dropped` | 195 | 1.0% | 112 | 347 | GET_PROP_IDX/SET_PROP_IDX 只推描述子名，索引運算式被丟棄 |
| `method_args_unknown` | 171 | 0.8% | 374 | 545 | method 呼叫引數個數未定案，渲染 obj.method_N(...)，引數全缺 |
| `arg_ref_rendering` | 124 | 0.6% | 75 | 283 | 引數框渲染 arg_ref(...) / arg_ref_N，非原引數寫法 |
| `select_comment_only` | 122 | 0.6% | 18 | 140 | Select 只渲染註解 ' Select Case，測試式不在此敘述呈現 |
| `frame_cleanup_comment` | 73 | 0.4% | 519 | 594 | CALL_FRAME/CALL_FRAME_PUSH 只渲染註解 ' frame cleanup（並彈掉 object 參照） |
| `adj_sp_frame` | 61 | 0.3% | 24 | 85 | ADJ_SP 以 frame_space 佔位/彈堆疊，frame 調整語意未還原 |
| `store_local_variant_identity` | 37 | 0.2% | 58 | 95 | STORE_LOCAL_VARIANT 渲染 local_variant_N 身分名 |
| `push_frame_words` | 2 | 0.0% | 65 | 67 | PUSH_FRAME_WORDS 渲染 frame_words 佔位 |
| `array_dim_defaulted` | 0 | 0.0% | 0 | 0 | 陣列存取維度 operand 缺失或 >8，預設 1 維彈索引 |

#### VB2（restored 5,035）

| 類別 | restored 敘述 | 佔 restored | partial 敘述 | token 次數 | 說明 |
|---|---:|---:|---:|---:|---|
| `push_zero_kind_dropped` | 957 | 19.0% | 193 | 1,215 | PUSH_0B/PUSH_0C 皆渲染 0，kind 差異丟棄 |
| `prop_identity_name` | 940 | 18.7% | 325 | 1,822 | 屬性 get/set/resolve 渲染 prop_xx 身分名，真屬性名未還原 |
| `if_goto_structure` | 855 | 17.0% | 421 | 1,289 | If 渲染 If (cond) = False Then GoTo @addr，區塊結構未還原 |
| `goto_rendering` | 741 | 14.7% | 195 | 936 | BRANCH 渲染 GoTo @addr，結構化控制流未還原 |
| `for_next_comment_only` | 235 | 4.7% | 74 | 325 | For/Next 只渲染註解 ' FOR_... @addr，迴圈變數/起訖/步進全缺 |
| `dim_silent` | 229 | 4.5% | 138 | 482 | DIM_/ARRAY_BOUNDS/INIT_LOCAL 靜默丟棄，宣告不渲染 |
| `prop_idx_index_dropped` | 195 | 3.9% | 112 | 347 | GET_PROP_IDX/SET_PROP_IDX 只推描述子名，索引運算式被丟棄 |
| `type_info_dropped` | 185 | 3.7% | 202 | 600 | TYPE_DESC/PUSH_TYPE 型別資訊靜默丟棄 |
| `method_args_unknown` | 171 | 3.4% | 86 | 257 | method 呼叫引數個數未定案，渲染 obj.method_N(...)，引數全缺 |
| `arg_ref_rendering` | 124 | 2.5% | 75 | 283 | 引數框渲染 arg_ref(...) / arg_ref_N，非原引數寫法 |
| `variant_op_placeholder` | 76 | 1.5% | 70 | 197 | Variant 運算子未定案，渲染 (a variant_op b) placeholder（VARIANT_OP_TABLE(_B)/VARIANT_TYPE_CHECK(_B)，及 VB3 VARIANT_CMP） |
| `coercion_dropped` | 69 | 1.4% | 279 | 463 | 型別轉換 token（COERCE_DISPATCH/INT_TO_/SINGLE_TO_/VARIANT_DISPATCH）靜默丟棄，轉換語意缺漏 |
| `adj_sp_frame` | 61 | 1.2% | 24 | 85 | ADJ_SP 以 frame_space 佔位/彈堆疊，frame 調整語意未還原 |
| `store_local_variant_identity` | 37 | 0.7% | 58 | 95 | STORE_LOCAL_VARIANT 渲染 local_variant_N 身分名 |
| `variant_op_assumed` | 7 | 0.1% | 73 | 86 | Variant 運算子以推定渲染（VARIANT_AND→And；VB2 VARIANT_CMP→=） |
| `push_frame_words` | 2 | 0.0% | 65 | 67 | PUSH_FRAME_WORDS 渲染 frame_words 佔位 |
| `select_comment_only` | 0 | 0.0% | 0 | 0 | Select 只渲染註解 ' Select Case，測試式不在此敘述呈現 |
| `frame_cleanup_comment` | 0 | 0.0% | 0 | 0 | CALL_FRAME/CALL_FRAME_PUSH 只渲染註解 ' frame cleanup（並彈掉 object 參照） |
| `bool_cmp_direction_inferred` | 0 | 0.0% | 0 | 0 | BOOL_CMP 方向（>= / >）為 handler jcc 推定，非定案 |
| `array_dim_defaulted` | 0 | 0.0% | 0 | 0 | 陣列存取維度 operand 缺失或 >8，預設 1 維彈索引 |

#### VB3（restored 15,449）

| 類別 | restored 敘述 | 佔 restored | partial 敘述 | token 次數 | 說明 |
|---|---:|---:|---:|---:|---|
| `prop_identity_name` | 4,796 | 31.0% | 1,113 | 6,705 | 屬性 get/set/resolve 渲染 prop_xx 身分名，真屬性名未還原 |
| `type_info_dropped` | 4,490 | 29.1% | 2,565 | 9,702 | TYPE_DESC/PUSH_TYPE 型別資訊靜默丟棄 |
| `if_goto_structure` | 1,911 | 12.4% | 592 | 2,505 | If 渲染 If (cond) = False Then GoTo @addr，區塊結構未還原 |
| `goto_rendering` | 594 | 3.8% | 194 | 962 | BRANCH 渲染 GoTo @addr，結構化控制流未還原 |
| `coercion_dropped` | 466 | 3.0% | 1,055 | 3,252 | 型別轉換 token（COERCE_DISPATCH/INT_TO_/SINGLE_TO_/VARIANT_DISPATCH）靜默丟棄，轉換語意缺漏 |
| `variant_op_assumed` | 437 | 2.8% | 107 | 629 | Variant 運算子以推定渲染（VARIANT_AND→And；VB2 VARIANT_CMP→=） |
| `variant_op_placeholder` | 237 | 1.5% | 385 | 1,505 | Variant 運算子未定案，渲染 (a variant_op b) placeholder（VARIANT_OP_TABLE(_B)/VARIANT_TYPE_CHECK(_B)，及 VB3 VARIANT_CMP） |
| `bool_cmp_direction_inferred` | 211 | 1.4% | 2 | 421 | BOOL_CMP 方向（>= / >）為 handler jcc 推定，非定案 |
| `select_comment_only` | 122 | 0.8% | 18 | 140 | Select 只渲染註解 ' Select Case，測試式不在此敘述呈現 |
| `for_next_comment_only` | 116 | 0.8% | 31 | 147 | For/Next 只渲染註解 ' FOR_... @addr，迴圈變數/起訖/步進全缺 |
| `frame_cleanup_comment` | 73 | 0.5% | 519 | 594 | CALL_FRAME/CALL_FRAME_PUSH 只渲染註解 ' frame cleanup（並彈掉 object 參照） |
| `method_args_unknown` | 0 | 0.0% | 288 | 288 | method 呼叫引數個數未定案，渲染 obj.method_N(...)，引數全缺 |
| `dim_silent` | 0 | 0.0% | 0 | 0 | DIM_/ARRAY_BOUNDS/INIT_LOCAL 靜默丟棄，宣告不渲染 |
| `adj_sp_frame` | 0 | 0.0% | 0 | 0 | ADJ_SP 以 frame_space 佔位/彈堆疊，frame 調整語意未還原 |
| `prop_idx_index_dropped` | 0 | 0.0% | 0 | 0 | GET_PROP_IDX/SET_PROP_IDX 只推描述子名，索引運算式被丟棄 |
| `arg_ref_rendering` | 0 | 0.0% | 0 | 0 | 引數框渲染 arg_ref(...) / arg_ref_N，非原引數寫法 |
| `push_frame_words` | 0 | 0.0% | 0 | 0 | PUSH_FRAME_WORDS 渲染 frame_words 佔位 |
| `push_zero_kind_dropped` | 0 | 0.0% | 0 | 0 | PUSH_0B/PUSH_0C 皆渲染 0，kind 差異丟棄 |
| `array_dim_defaulted` | 0 | 0.0% | 0 | 0 | 陣列存取維度 operand 缺失或 >8，預設 1 維彈索引 |
| `store_local_variant_identity` | 0 | 0.0% | 0 | 0 | STORE_LOCAL_VARIANT 渲染 local_variant_N 身分名 |

### rendered 層（渲染文字含標記，含跨敘述堆疊攜帶）

#### ALL

| 標記 | restored 敘述 | partial 敘述 | 出現次數 |
|---|---:|---:|---:|
| `desc_identity_name` | 17,198 | 3,606 | 33,235 |
| `if_goto_structure` | 2,766 | 1,013 | 3,779 |
| `goto_rendering` | 1,335 | 389 | 1,898 |
| `prop_identity_name` | 1,084 | 273 | 1,580 |
| `for_next_comment_only` | 351 | 105 | 472 |
| `variant_op_placeholder` | 221 | 358 | 745 |
| `method_args_unknown` | 189 | 73 | 262 |
| `select_comment_only` | 122 | 18 | 140 |
| `arg_ref_rendering` | 111 | 39 | 168 |
| `frame_cleanup_comment` | 73 | 519 | 594 |
| `frame_placeholder` | 64 | 36 | 100 |
| `empty_no_expr` | 14 | 278 | 292 |
| `explicit_fallback_ellipsis` | 0 | 1,015 | 1,015 |
| `question_mark_placeholder` | 0 | 447 | 541 |
| `unresolved_call_name` | 0 | 223 | 223 |

#### VB2

| 標記 | restored 敘述 | partial 敘述 | 出現次數 |
|---|---:|---:|---:|
| `desc_identity_name` | 3,732 | 1,290 | 7,423 |
| `if_goto_structure` | 855 | 421 | 1,276 |
| `goto_rendering` | 741 | 195 | 936 |
| `prop_identity_name` | 421 | 124 | 734 |
| `for_next_comment_only` | 235 | 74 | 325 |
| `method_args_unknown` | 189 | 70 | 259 |
| `arg_ref_rendering` | 111 | 39 | 168 |
| `variant_op_placeholder` | 103 | 56 | 191 |
| `frame_placeholder` | 64 | 36 | 100 |
| `empty_no_expr` | 14 | 93 | 107 |
| `explicit_fallback_ellipsis` | 0 | 305 | 305 |
| `question_mark_placeholder` | 0 | 231 | 268 |
| `unresolved_call_name` | 0 | 131 | 131 |

#### VB3

| 標記 | restored 敘述 | partial 敘述 | 出現次數 |
|---|---:|---:|---:|
| `desc_identity_name` | 13,466 | 2,316 | 25,812 |
| `if_goto_structure` | 1,911 | 592 | 2,503 |
| `prop_identity_name` | 663 | 149 | 846 |
| `goto_rendering` | 594 | 194 | 962 |
| `select_comment_only` | 122 | 18 | 140 |
| `variant_op_placeholder` | 118 | 302 | 554 |
| `for_next_comment_only` | 116 | 31 | 147 |
| `frame_cleanup_comment` | 73 | 519 | 594 |
| `explicit_fallback_ellipsis` | 0 | 710 | 710 |
| `question_mark_placeholder` | 0 | 216 | 273 |
| `empty_no_expr` | 0 | 185 | 185 |
| `unresolved_call_name` | 0 | 92 | 92 |
| `method_args_unknown` | 0 | 3 | 3 |

跨敘述攜帶（rendered 含 placeholder 但本敘述無對應 token）：variant_op 39 敘述、method 42 敘述——placeholder 表達式在先前敘述產生、經持久堆疊在本敘述才渲染，token 層口徑會低估讀者實際看到的缺漏，rendered 層為準。

前綴 mnemonic 實測清單（FOR/NEXT/SELECT/CALL_/DIM_，確認保守分支實際命中的 mnemonic，無 FORMAT 之類誤傷；`CALL_PROC(_B/_C)` 走 token 呼叫分支、非 method 保守分支，`CALL_FRAME_PUSH` 與 `CALL_FRAME` 同走 frame cleanup，`CALL_METHOD_DESC`/`CALL_RECORD10`/`CALL_DESC` 走 method）：

- VB2：`CALL_DESC`×73, `CALL_PROC`×287, `CALL_PROC_B`×174, `CALL_PROC_C`×126, `CALL_RECORD10`×184, `DIM_LOCAL`×205, `FOR_NEXT_INT`×58, `FOR_NEXT_INT_B`×80, `FOR_NEXT_STORE`×138, `FOR_VARIANT`×49
- VB3：`CALL_FRAME`×317, `CALL_FRAME_PUSH`×277, `CALL_METHOD_DESC`×288, `CALL_PROC`×511, `CALL_PROC_B`×732, `CALL_PROC_C`×129, `FOR`×147, `SELECT_CASE`×140

## 解讀

前 10 大根因（合計，依含根因敘述）：`unknown` 4,261（唯一 3,410）；`family` 1,701（唯一 1,209）；`explicit:RUNTIME_CALL_793F` 507（唯一 288）；`explicit:VARIANT_FRAME_OP` 417（唯一 0）；`explicit:RUNTIME_OP_10` 295（唯一 0）；`explicit:RUNTIME_OP_DESC84` 284（唯一 0）；`explicit:RUNTIME_OP_32` 269（唯一 0）；`call_indirect_unresolved` 253（唯一 60）；`explicit:RUNTIME_THUNK_B` 230（唯一 200）；`explicit:STRING_OP_B` 180（唯一 3）。

- VB2 與 VB3 的 partial 主因不對稱：VB2 以 `family` 為主（1,701/2,064 = 82.4%，唯一 1,209），VB3 無 family 分類、以 `unknown` 為主（4,015/5,202 = 77.2%，唯一 3,344，涉及 518 種 unknown token）；兩版的下一步分別是 family 細分與 unknown handler 命名，不可用同一招。
- 多個 explicit 根因 `唯一 = 0`（如 `VARIANT_FRAME_OP`、`RUNTIME_OP_10/32/DESC84`、`ARRAY/FRAME_OP`、`RUNTIME_CALL_FRAME`、`RUNTIME_STMT`、`ARG_FRAME`）：它們以固定 token 序列共現（見組合表），單修一種增益為 0，必須整段序列一起建模；排序時應看組合而非單項含根因數。
- `underflow` 合計含 536 敘述、唯一僅 144：多數是與 family/unknown/explicit 共現的次生症狀（前置 token 未建模、堆疊缺值），主因修好後可能自行消失或轉形，不宜單獨排優先序；`underflow:binop` 唯一 112 是其中較獨立的一支（範例多為 Select Case 式比較缺左值）。
- `唯一根因敘述` 是單一根因修好後 restored 的**上界**：修好後可能暴露新的 underflow/未對應（原先被 partial 回滾堆疊掩蓋），實際增益須實作後重跑本腳本驗證。
- 保守渲染分三級看（restored 敘述數，token 層）：(1) 真語意缺漏：`variant_op_placeholder` 313、`method_args_unknown` 171（全在 VB2；VB3 的 method 敘述全為 partial）、`for_next_comment_only` 351、`select_comment_only` 122、`prop_idx_index_dropped` 195、`coercion_dropped` 535、`bool_cmp_direction_inferred` 211、`dim_silent` 229、`frame_cleanup_comment` 73；(2) 結構未還原：`if_goto_structure` 2,766、`goto_rendering` 1,335；(3) 身分名/標註省略（原名不在 exe、屬既定設計，不應與 (1) 同等看待）：`prop_identity_name` 5,736、`type_info_dropped` 4,675，rendered 層 `desc_identity_name` 17,198。
- rendered 層 sanity：`explicit_fallback_ellipsis`、`question_mark_placeholder`、`unresolved_call_name` 在 restored 敘述皆為 0（partial 型 placeholder 不外漏）；只有 `variant_op` 與 `method_N(...)` 兩種 placeholder 會出現在計 restored 的渲染文字中。
- 保守渲染類別目前計 restored：若未來把其中任一類改計 partial，restored 率會依上表 `restored 敘述` 欄下降（類別間重疊，不可直接相加）；反之補齊其語意（如 variant_op 運算子表、method 引數、For 標頭）不改變現行 restored 數字，只提高真實還原度——建議另設指標追蹤，避免灌水或反灌水。
- 明細、每根因/保守類別的範例敘述（sample/proc/off/rendered）在 `stats.json` 的 `examples_reasons` / `examples_cons_restored`。

