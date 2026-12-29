# 第二十輪任務 C：語意抽查重跑（第十九輪 v19 輸出）

鐵則遵守：樣本/runtime 只靜態分析、絕不執行；未修改主檔
`vb1_decoder.py`（SHA-256
`a79af7cda0c3e183c5156dee443b7847425124748d7829ffa9514e1ce3013774`，
抽查前後不變）、未改 GUI/README、未上傳 GitHub。產出全在
`work_v20/c_semantic/`。抽查母體總數與 README 第十九輪完全吻合
（VB2 6,634/6,874、VB3 19,653/19,881、VB1 16,892/19,773、
主 31 支 43,179/46,528＝92.80%），確認抽的是 v19 輸出。

## 0. 結論先行

1. **主抽查（新 seed 20270109，v19 輸出）**：VB2+VB3 分層加權
   可接受 **98.5%**（n=70；VB2 **100%** n=36、VB3 **98.1%**
   n=34），對照第十二輪輸出 **95.1%**（第十三輪抽查）。
   配對 seed 20270102（上次主 seed 對 v19 母體重抽）為
   **99.2%**。近似 95% CI 主抽查 **92.3–100%**，基線 95.1%
   在 CI 內，且母體口徑已變（見 §2.3），**不宣稱顯著進步**；
   98.5% 是 restored 子集內、身分名可接受口徑的小樣本點估計，
   不是語意正確率。
2. **VB1 雙軌**（v13 報告 §7 建議首度執行）：舊母體（含註解層）
   主 **82.8%**、配對 **77.4%**（基線 80.1%，n=36）；新母體
   （註解不計 restored）主 **96.9%**、配對 **90.6%**
   （基線反事實 93.7%）。兩軌皆在寬 CI 內波動，錯誤仍全為
   歷輪已知 Return/Exit 與舊口徑註解，無新類別。
3. **錯誤類別**：主+配對 VB2+VB3 共 2 錯，新類別兩種——
   `E_EXPR_OPERAND_LOST`（複合條件運算元遺失，Crossword
   Timer1_Timer，主 VB3-022）與 `E_SINGLE_CONST_BITS`
   （Single 常數後綴誤讀 IEEE bits，Icicle，配對 VB2-019）。
   歷輪主犯 bare 片段/ctl prop 遺失/裸身分名兩組 0 錯、
   全池同形 restored 0 句（R1–R9 守衛已攔下）。另普查發現
   Exit 歧義 4 句漏降（R9 文字守衛看不到結構化階段文字）。
4. **修法 patch（P1–P3，`patch_snippets_v20.py`，未套用主檔）**
   副本驗證：P1 常數建模修正（37 句字面值更正、計數不變）、
   P2 運算元遺失守衛（降 24）、P3 Exit 歧義守衛補洞（降 5），
   主 20 支 VB2+VB3 restored 26,287→**26,257/26,755**
   （−30，含連鎖 1；口徑變嚴非退步）。主 31 支估計
   92.80%→**92.74%**。

## 1. 方法（同第十三輪抽查，seed 明寫）

沿用 `work_v13/audit/audit_v13.py`：分層隨機、配額
VB2 36/VB3 34/VB1 36、分類函數 `category23_v11`/`category1`
原樣、判定 `correct/identity/error`、可接受＝correct+identity、
加權＝Σ(層母體 × 層內可接受率)/Σ(已抽層母體)，殘差層另列；
層內以 (sample, proc, off) 排序後簡單隨機；人工逐句對照
token/operand 與前後敘述判定（判定固化於
`make_verdicts_v20.py`，錯誤逐句理由）。

- **主抽查 seed 20270109**（新 seed 明標；歷輪語意抽查 seed
  v9 20261229→v10 20261230→v11 20261231→v12 20270101→
  v13 20270102，本輪跳號對應第二十輪、避開視覺抽查
  20270103）。與第十三輪主抽查樣本重疊 **1/106**。
- **配對 seed 20270102**：上次主 seed 對 v19 母體重抽，
  RNG 消耗順序同 audit_v13。與主抽查重疊 **0/106**、與
  第十三輪主抽查重疊 11/106。兩組合計判定 212 句。
- VB1 仍抽舊母體（含 comment_only 層配額 2）保跨輪可比，
  另雙軌算新母體（註解層移出），見 §2.2。

母體與分母：

| 組 | restored 總數（v19） | 收集池（帶 @off） | 覆蓋 | 加權分母（已抽層） | 殘差層 |
|---|---:|---:|---:|---:|---:|
| VB2（9 支） | 6,634 | 5,687 | 85.7% | 5,687 | 0 |
| VB3（11 支） | 19,653 | 18,758 | 95.4% | 18,758 | 0 |
| VB1（11 支） | 16,892（新口徑） | 19,773（舊母體全收） | 100% | 19,773（舊）/16,892（新） | — |

加權率是**收集子集內**加權（同前輪限制：結構化行無 @off
漏收）。`goto`/`variant_op`/`for_select_comment` 層母體 0，
未填配額依預先規則補入 assign（VB2 +9→19 句、VB3 +7→17 句，
同前輪）。VB23 comment_only 殘差層已消失（R6 守衛降 partial）。
bare 層母體 VB2 719→**451**、VB3 1,666→**1,011**
（第十二輪輸出池→v19 池；守衛降級＋EXPR_MARK 合併）。

## 2. 結果

### 2.1 主抽查（seed 20270109）與配對（seed 20270102）

|  | n | correct | identity | error | 未加權 | 加權 | 近似 95% CI | 第十二輪輸出加權 |
|---|---:|---:|---:|---:|---:|---:|---|---:|
| 主 VB2 | 36 | 0 | 36 | 0 | 100% | **100%** | 92.8–100% | 93.9% |
| 主 VB3 | 34 | 0 | 33 | 1 | 97.1% | **98.1%** | 90.2–100% | 95.4% |
| 主 VB2+VB3 | 70 | 0 | 69 | 1 | 98.6% | **98.5%** | 92.3–100% | **95.1%** |
| 配對 VB2 | 36 | 0 | 35 | 1 | 97.2% | **96.3%** | 86.4–100% | — |
| 配對 VB3 | 34 | 0 | 34 | 0 | 100% | **100%** | 92.8–100% | — |
| 配對 VB2+VB3 | 70 | 0 | 69 | 1 | 98.6% | **99.2%** | 93.2–100% | （配對 96.8%） |

逐層（錯誤/抽樣）：主 VB2 assign 0/19、if_goto 0/7、call 0/4、
method 0/2、bare 0/4；主 VB3 assign 0/17、**if_goto 1/7**、
call 0/4、method 0/2、bare 0/4。配對 VB2 **assign 1/19**、
其餘 0；配對 VB3 全層 0。VB2/VB3 嚴格 correct 0/70 為身分名
設計使然（同前輪）。bare 層兩組 16 句 0 錯（第十二輪輸出
主抽查 bare 4/8 錯）——但 bare 母體已因守衛縮小，見 §2.3。

### 2.2 VB1 雙軌

|  | n | correct | identity | error | 舊母體加權 | 新母體加權 | 基線（舊/新反事實） |
|---|---:|---:|---:|---:|---:|---:|---|
| 主 | 36 | 23 | 10 | 3 | **82.8%** | **96.9%** | 80.1% / 93.7% |
| 配對 | 36 | 22 | 9 | 5 | **77.4%** | **90.6%** | 80.1% / 93.7% |

逐層：主 exit_error_goto 1/4 錯（Return/Exit）、comment 2/2
錯（舊口徑）、其餘 0；配對 exit 3/4 錯、comment 2/2 錯、
其餘 0。新母體值即同判定移出 comment 層重算（加權池
19,773→16,892）；舊母體 82.8/77.4 與新母體 96.9/90.6
不可混比，跨輪對照須同軌。exit 層 n=4，1 句翻轉移動舊母體
加權約 2.7 個百分點，兩組差異屬抽樣波動。

### 2.3 判讀限制（重要）

- **母體口徑已變，98.5% 與 95.1% 非同口徑直接比較**：
  (a) 第十三輪 R1–R9 守衛把 bare 片段等錯誤形狀降 partial，
  restored 子集本身變乾淨（bare 母體 VB2 −37%、VB3 −39%）；
  (b) 第十九輪 EXPR_MARK 合併使分母 −1,154、敘述切分改變；
  (c) Tier B 升級（InStr/Asc/Timer 等）使部分句由 partial
  進 restored。點估計上升與「錯誤形狀被誠實降級」一致，
  不等於同句語意變正確。
- 小樣本：VB3 if_goto 層 1 句翻轉移動 VB3 加權約 1.9pp、
  VB23 約 1.5pp；VB2 assign 層 1 句約 3.7pp（VB2）。主
  98.5%、配對 99.2%、基線 95.1% 皆在彼此 CI 內。
- 身分名判 identity 含 `desc_????`（全池 restored 僅剩 1 句，
  第十三輪 22）、`method_vt28/30`（151 句）、`ext_desc_`
  （332 句）、`frame_words`（78 句）、MsgBox title −1
  sentinel（57 句，v12 已文件化原樣保留）。改判 error 屬
  口徑裁決，非本輪判定。
- 單人判定、無原始碼對照、身分名 slot 對應不在範圍。
  VB1 `On Error GoTo 0 ' 推測`、`Open/Print（推測）`、
  Method 推測判 identity（推定明標）；`End Select`
  （BRANCH+DISCARD 推定）判 identity。

## 3. 錯誤分類與根因（主＋配對＋全池普查）

| 代碼 | 抽樣命中 | 代表例 | 全池規模（收集子集） | 根因 |
|---|---:|---|---:|---|
| `E_EXPR_OPERAND_LOST` | 1（主 VB3-022） | Crossword Timer1_Timer If 只呈現最後一組 `(var_003a(i) Or Sgn(var_007c(i)))`，前三個運算式遺失 | resid≥2 守衛候選 24 句 | §3.1 |
| `E_SINGLE_CONST_BITS` | 1（配對 VB2-019） | Icicle `local_00de = 4.5918…e-40#`，正解 `4#` | restored 37 句 | §3.2 |
| `exit_ambiguous` 漏降 | 0（普查發現） | `Exit For/Sub/Function ' kind3c 落點程序尾` 仍計 restored | 4 句（+1 結構化重複行） | §3.3 |
| `return_exit_confusion` | VB1 主 1、配對 3 | VB1 `Return/Exit` | 歷輪已知；Strict/可執行已排除 | 程序型別+落點推定未做 |
| `comment_counted_restored` | VB1 主 2、配對 2 | `' PROCENTRY`、`' End If/Else 標記` | 新口徑已不計 restored，僅舊軌計錯 | 已修（v13 口徑），雙軌揭露 |

已消失/未再命中：`E_BARE_FRAGMENT`、`E_CTL_PROP_LOST`、
`E_SPURIOUS_BARE_IDENT`、`E_PLACEHOLDER_OPERAND`、
`E_SPURIOUS_LITERAL`、`E_ARG_VALUE_LOST`——兩組抽樣 0 錯，
全池形狀普查（裸 ident/字面值/ctl 單獨/arg_ref/0.method/
真 `?` 占位）restored 皆 0 句，R1–R9 守衛有效。

### 3.1 E_EXPR_OPERAND_LOST：有 rendered_parts 時不查堆疊殘留

`_vb23_pseudo_proc` 的 bare_residual 判定只在無
rendered_parts 時觸發；If/指派等已渲染敘述若結束時堆疊
殘留多個運算式（複合 Or 條件三組配對只呈現最後一組、
Amazons `LOAD/STORE_DESC_*_B/C` field 遺失誤渲染指派、
字串串接截斷），殘留不查、仍計 restored。副本插樁普查
（`census_residual.py`，主 20 支）：rendered+restored
殘留 739 句，resid=1 佔 713（多為 IF_BRANCH_DUP 複本、
`0` 回傳槽、select_expr、call: 合法延續，不動）；
resid≥2 共 26 句，扣除全 artifact 2 句（call:/`0`），
24 句為運算元遺失形狀（Amazons 19、Crossword 2、
Four Seasons 2、King's Corners 1）。複合條件的正確建模
（FPU Single field 與整數 Or 交錯）與 desc dword/word
field operand 定案未解，先守衛降級。

### 3.2 E_SINGLE_CONST_BITS：fild word 誤讀 dword float bits

handler 靜態證據：VBRUN200 seg23 0x3614 起、VBRUN300
seg25 0x379a 起，`mov bx,imm; fild word ptr cs:[bx]; NEXT`
鏈，bx 指向 int16 常數表 [2,3,4,…,10]，每支 token 載入
一個整數轉 Single。第十一輪 gen_patch 讀 cs:[bx] **dword**
當 IEEE float bits，後綴=(n+1)<<16|n，渲染成 denormal
（2#→2.755e-40#、4#→4.592e-40#…）。語境全指向整數：
Icicle Select Case 1#/2#/3#/4#、`Int(19*Rnd+3#)`、
`Int(Rnd*5#+1)*100`、`/2#`。收集池 restored 37 句
（VB2 14、VB3 23）。

### 3.3 Exit 歧義漏降：R9 守衛時機錯位

R9 文字守衛在 record 階段比對 parts，但 record 文字是
`Exit ' kind3c -> @tgt`；`Exit For/Sub/Function ' kind3c
落點程序尾` 是結構化階段 `exit_text()` 才產生的文字，
守衛永遠看不到。4 句 tgt 皆指向 epilogue 前 BOS0
（跳過 Next 直達程序尾，Exit For 與 Exit Sub/Function
不可區分），仍計 restored。

## 4. 修法 patch 與副本驗證

patch 見 `patch_snippets_v20.py`（自檢 11/11 PASS，未套用
主檔）；副本驗證 `verify_patch_v20.py`（複製主程式套
P1–P3、主 20 支實測，產出 `verify_patch_v20.json`；
副本檔驗證後已刪除，避免巢狀舊程式混淆）：

| Patch | 修法 | 副本實測 |
|---|---|---|
| P1 建模 | PUSH_SINGLE_CONST_ 後綴 hi=lo+1 時渲染 `f"{lo}#"`，其餘維持 float 解碼 | denormal 行 37→**0**，restored 計數不變 |
| P2 守衛 | rendered_parts 且殘留 ≥2 且非全 artifact → `expr_operand_lost` 降 partial | 降 **24**（Amazons 19、Crossword 2、Four Seasons 2、King's 1） |
| P3 守衛 | EXIT_BRANCH tgt ≥ epilogue−2 → `exit_ambiguous` 降 partial | 降 **5**（King's 4、Neural Ned 1；含結構化重複行對應句） |

合計主 20 支 restored 26,287→**26,257/26,755**（−30：
P2 24＋P3 5＋Four Seasons 連鎖 1——降級後 prev_partial
回滾改變下一句分類）；分母不變、誠實降 partial，屬口徑
變嚴。逐支：Amazons 634→615、Four Seasons 1,141→1,138、
King's Corners 955→950、Crossword 8,387→8,385、
Neural Ned 1,426→1,425，其餘 15 支不變。主 31 支估計
43,179→43,149/46,528（92.80%→92.74%）。整合時須逐支
實測對照本表（連鎖效應使模擬與實測可能差 ±1）。

整合優先序：P1（純文字更正、零計數影響）→ P3（5 句、
判準明確）→ P2（24 句，整合前抽查 Amazons 降級句確認
Get/Put 形狀無誤降合法句）。長期建模：複合 Or 條件合併、
`LOAD_DESC_DWORD_B`/`STORE_DESC_WORD_C` operand
（[1,18] field 語意）定案、VB1 Return/Exit 種類推定。

## 5. 整合建議（README 寫法）

- 可寫：「語意抽查（第十九輪輸出，seed 20270109，同分層
  方法）：VB2+VB3 加權可接受 **98.5%**（n=70，第十二輪
  輸出 95.1%；配對 seed 20270102 為 99.2%）、VB1 新母體
  **96.9%**（舊母體 82.8%，n=36）；小樣本點估計、CI 寬、
  母體口徑已變（守衛降級＋EXPR_MARK 合併），不宣稱顯著
  進步。錯誤新類別：運算元遺失、Single 常數 bits 誤讀；
  patch P1–P3 副本驗證降 30 句（92.80%→92.74%，口徑變嚴）。」
- 不要寫「語意正確率 98.5%」、不要把 VB1 新舊母體混比、
  不要把 95.1%→98.5% 寫成同口徑進步。

## 6. 產出檔案與重現

- `audit_v20.py`（一次收集、主 seed 20270109＋配對 20270102）
  → `manual_samples_v20*.json/.txt`、`pools_v20*.json`、
  `full_pool_v20.jsonl`、`audit_stdout.txt`
- `make_verdicts_v20.py` → `verdicts_v20*.json`；
  `summarize_v20.py` → `verdict_stats_v20.json`（含 VB1 雙軌）
- `census_residual.py` → `census_residual.json`
  （副本插樁堆疊殘留普查）
- `patch_snippets_v20.py`（P1–P3＋自檢，未套用主檔）；
  `verify_patch_v20.py` → `verify_patch_v20.json`（副本驗證）

重現：`python3 work_v20/c_semantic/audit_v20.py`（約 1.7 分鐘）、
`python3 work_v20/c_semantic/make_verdicts_v20.py`、
`python3 work_v20/c_semantic/summarize_v20.py`、
`python3 work_v20/c_semantic/census_residual.py`、
`python3 work_v20/c_semantic/patch_snippets_v20.py`、
`python3 work_v20/c_semantic/verify_patch_v20.py`。
全程唯讀 `analyze()` 靜態分析，不執行樣本。

## 7. 未解事項

- 複合 Or/And 條件正確建模（FPU/整數堆疊交錯）未定案，
  P2 僅守衛降級 24 句；resid=1 的 713 句未逐句查證
  （形狀多為合法 artifact，抽查未命中錯誤）。
- `LOAD_DESC_DWORD_B`/`STORE_DESC_WORD_C` operand 語意
  （Amazons Get/Put 形 19 句）未定案，守衛降級。
- VB1 Return/Exit 種類推定未做；VB1 抽查下輪應改抽新母體
  （comment 層配額移 assign），雙軌已完成一輪。
- 抽查池覆蓋 VB2 85.7%（結構化行無 @off）；bare 層組成
  漂移使跨輪對照不完全同口徑（同前輪）。
- P1 後綴 hi=lo+1 判準依常數表形狀；若未來樣本出現其他
  PUSH_SINGLE_CONST_ 後綴形狀，維持 float 解碼並須重新查證。
