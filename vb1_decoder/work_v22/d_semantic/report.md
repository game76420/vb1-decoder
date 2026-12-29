# 第二十二輪 D 路：語意抽查（seed 20270112）

鐵則遵守：樣本/runtime 只靜態分析、絕不執行；未改主目錄原檔
（`vb1_decoder.py` SHA-256 `df5470b0…f7f9` 前後不變，與
`work_v22/backup_v21/` 一致，即 v21 最終版）。產出全在
`work_v22/d_semantic/`。抽查口徑與 v21 一致：restored 子集內、
身分名可接受口徑（VB2/VB3 判 identity、VB1 真名判 correct、
推測明標同 v21 判 correct），**不是語意正確率**；小樣本 CI 明標。

## 0. 結論先行

1. **VB2+VB3 n=210**（VB2 108、VB3 102）：加權可接受
   **99.85%**（VB2 **99.34%**、VB3 **100%**），未加權 209/210，
   Wilson 95% CI **97.4–99.9%**。對照 v21（seed 20270111）
   99.66%、CI 97.4–99.9%：同母體（pools 逐項相同）、CI 重疊，
   不宣稱進步/退步。與 v21 樣本重疊 2/246。
2. **VB1 n=36 雙軌**：舊母體（含註解層）加權 **74.73%**、
   新母體（註解移出，n=34）**87.48%**，與 v21 逐位相同
   （錯誤層構成相同）。Wilson CI 舊 68.1–92.1%、新 73.4–95.3%
   （未加權口徑）。
3. **錯誤**：VB2 唯一錯誤新形狀 `E_BARE_FRAGMENT_END_STMT`
   （VB2-102，Icicle END_STMT 誤呈堆疊殘留裸片段）；VB3 0 錯
   （v21 的 resid=1 Sgn 形狀本輪抽樣未命中，但全池仍在，見 §3）；
   VB1 `return_exit_confusion` 4/4 再現、`comment_counted_restored`
   2/2（舊軌）。
4. **patch（P1–P4，副本實作）**：VB2+VB3 20 支 restored
   26,283→**26,299/26,759（+16）**＝End 建模 +17、Select Case
   頭建模 +10、Sgn resid1 誠實降級 −11、R10 裸片段守衛 0
   （兜底）。建模增與守衛降分開揭露，不混稱進步。

## 1. 方法（同 v21）

沿用 `work_v21/audit_v21.py`（複製為 `audit_v22.py`，僅改
seed 20270112、輸出名、ROOT 路徑）：分層隨機、配額
VB2 108/VB3 102（assign 補入 VB2 +27→57、VB3 +21→51）、
VB1 36（assign12/if6/structure5/exit4/dim3/call4/comment2）、
分類函數原樣、層內 (sample, proc, off) 排序後簡單隨機；
人工逐句對照 token/operand 與前後敘述判定，固化
`make_verdicts_v22.py`→`verdicts_v22.json`，統計
`summarize_v22.py`→`verdict_stats_v22.json`（加權＝
Σ層母體×層內可接受率/Σ已抽層母體；Wilson CI 為未加權口徑）。

母體 pools 與 v21 逐項相同（VB2 restored 收集池 5,701、
VB3 18,737、VB1 舊母體 19,773），確認抽的是同一 v21 輸出；
加權率為收集子集內加權（結構化行無 @off 漏收，同前輪限制）。

## 2. 結果

| 組 | n | correct | identity | error | 未加權 | 加權 | Wilson 95% CI |
|---|---:|---:|---:|---:|---:|---:|---|
| VB2 | 108 | 0 | 107 | 1 | 99.07% | **99.34%** | 94.9–99.8% |
| VB3 | 102 | 0 | 102 | 0 | 100% | **100%** | 96.4–100% |
| VB2+VB3 | 210 | 0 | 209 | 1 | 99.52% | **99.85%** | 97.4–99.9% |
| VB1 舊母體 | 36 | 30 | 0 | 6 | 83.33% | **74.73%** | 68.1–92.1% |
| VB1 新母體 | 34 | 30 | 0 | 4 | 88.24% | **87.48%** | 73.4–95.3% |

逐層錯誤：VB2 bare_expr 1/12（其餘層 0）；VB3 全層 0；
VB1 exit_error_goto 4/4、comment_only 2/2（其餘層 0）。
小樣本敏感度：VB2 bare 層 1 句翻轉移動 VB2 加權約 0.66pp；
VB1 exit 層 1 句約 2.7pp（舊軌）。VB2/VB3 correct 0 為身分名
設計使然。

## 3. 錯誤分類、resid=1 與 VB1 Return/Exit 追蹤

### 3.1 E_BARE_FRAGMENT_END_STMT（新，抽樣命中 VB2-102）

Icicle `Icicle_Proc0 @0x460` 唯一 token `END_STMT`（End），
因 END_STMT 在 `_VB23_IDENTITY_PREFIX` 不渲染，parts 落到
堆疊殘留 `var_seg5_009a(0, 4)`（源自 @0x324
GET_PROP_FIELD_GUESS partial 句），計 restored。同形句
@0x324 已降 partial，殘留副本逃過 R2 裸 ident 守衛（含括號）
與 pending_bare（深度未增）。全池普查：裸 ident/陣列片段
restored 僅 **2 句**（此句＋Crossword Buffer_Proc2 @0x2552
Select Case 頭裸呈 `var_seg5_0060(local_005a)`）；END_STMT
敘述共 23 句（皆單 token），舊呈現 17 partial
（comment_only/虛構字面值/bare_var_ident）＋6 restored 錯字
（殘留 method_16()/field/陣列片段）。

### 3.2 resid=1 形狀（v21 唯一錯誤類，本輪抽樣未命中、全池仍在）

副本插樁普查（`census_v22.py`→`census_residual_v22.json`，
VB2+VB3 20 支）：rendered+restored 殘留 resid=1 共 **738 句**
（zero_slot 226、resid 在 parts 內 101、call 回傳 44、
select_expr 5、other 362），resid=2 僅 2 句（皆 artifact
豁免形）。other 362 中 BCRYP 213（resid `var_seg4_03d0`
farref 複本形）多為合法延續，不宜全降。

Sgn 形狀全池 **11 句**仍 restored：`Sgn(0#)`×8、`Sgn(1#)`、
`Sgn((-1))`、`Sgn(6865135)`（Crossword 10＋Four Seasons 1），
皆 resid=1 真運算元遺失（如 v21 VB3-094 同句 seg6_Proc8
@0x3ac4 仍在）。SGN_FN 真語意未定案：ArcSine 上下文
（ElseIf x=1→π/2、x=−1→−π/2）與註冊碼
（Val(code)=6865135）指向等值比較，Bogle 形狀
（Int(y) resid＋Sgn(y)）指向符號/小數部，證據衝突，
**不猜建模**，先 targeted 守衛降級（P4）。Bogle Sgn(expr)
7 句 resid 為他運算元，未納入 P4、列未解。

### 3.3 VB1 Return/Exit 再現

exit_error_goto 層 4/4 全 `Return/Exit`（Rockford/Rattler/
BBRRW×2，皆 RETURN+END_PROC），歷輪已知、種類推定未做；
comment 層 2/2 舊軌計錯、新軌已移出。無新 VB1 類別。

## 4. 修法 patch 與副本量化

副本 `decoder_v22d.py`（SHA-256 `3bcbecb2…ff3`），
`patch_v22d.diff`（diff -u 對主檔），驗證
`verify_patch_v22.py`→`verify_patch_v22.json`（20 支實測）：

| Patch | 修法 | 實測影響 |
|---|---|---|
| P1 R10 守衛 | `_vb23_guard_reason_v13` 加裸陣列片段 `bare_array_fragment` | 降 0（P2/P3 建模後無殘形，兜底） |
| P2 End 建模 | 無 rendered_parts 且含 END_STMT → 渲染 `End`＋推測註記 | 23 句文字更正；restored **+17**（17 原 partial、6 原 restored 錯字更正不增） |
| P3 Select 頭建模 | bare 且含 DUP_SELECT(_B) → 渲染 `Select Case <expr>`＋註記 | 15 句文字更正；restored **+10**（10 原 partial bare_var_ident、5 原 restored 裸呈更正） |
| P4 Sgn resid1 守衛 | rendered 含 `Sgn(<字面值>)` 且 resid=1 非 artifact → `expr_operand_lost_resid1` 降 partial | 誠實降 **11**（Crossword 10、Four Seasons 1） |

合計 26,283→**26,299/26,759（+16）**；逐支變化：Hangem
+4、Double Match +2、Neural Ned +7、Zanti! +1、King's
Corners +3、Icicle +5、Noisy +1、Crossword −7、Four
Seasons 0（End/Select + 與 Sgn − 相抵），其餘 11 支不變。
分母不變。整合注意：P2 的 End 為 handler 推測（註記明標）；
P3 後結構化層 Select Case 行與 record 行同文並存（舊版亦
並存裸呈＋結構化行，非新增重複）；P4 降級句結構化呈現改
partial_if 保留標籤（同既有 partial If 形）。

## 5. 產出檔案與重現

- `audit_v22.py`→`manual_samples_v22.json/.txt`、`pools_v22.json`、
  `full_pool_v22.jsonl`、`audit_stdout.txt`
- `make_verdicts_v22.py`→`verdicts_v22.json`；
  `summarize_v22.py`→`verdict_stats_v22.json`
- `census_v22.py`（需先複製主檔為 decoder_instr.py 並插樁，
  方法見腳本與 census_summary.txt）→`census_residual_v22.json`
- `decoder_v22d.py`＋`patch_v22d.diff`；
  `verify_patch_v22.py`→`verify_patch_v22.json`；
  `end_select_diff.txt`（新舊文字對照）

重現：`python3 audit_v22.py && python3 make_verdicts_v22.py &&
python3 summarize_v22.py && python3 verify_patch_v22.py`
（於本目錄；audit 約 1 分鐘）。

## 6. 仍未解

- SGN_FN 真語意（等值比較 vs Sgn）未定案，P4 僅降級 11 句；
  Bogle Sgn(expr) resid 他運算元 7 句未處理。
- resid=1 other 362 句未逐句查證（多為合法延續形，如 BCRYP
  farref 複本 213）；全降會誤傷，不做。
- VB1 Return/Exit 種類推定未做（4/4 再現）；VB1 抽查下輪
  建議改抽新母體（comment 配額移 assign），雙軌已跑三輪。
- END_STMT=End 為 handler 推測；若未來證據推翻，P2 需回退
  為守衛降級（23 句）。
- 抽查池覆蓋限制同前輪（結構化行無 @off）；單人判定、
  無原始碼對照、身分名 slot 對應不在範圍。
