# VB2/VB3 偽 Basic restored 提升研究（第七輪 C 線）

日期：2026-12-28。只研究、未改 `vb1_decoder.py` 本體；樣本與
VBRUN200/300 只靜態分析（NE 解析 + interpreter segment objdump
反組譯），絕不執行。原型與統計在 `work_v7/pseudo/`。

## 結論先行

第六輪 restored 低（VB2 21.1%、VB3 16.8%）的主因不是 token
語意覆蓋不足，而是**渲染器角色模型與 handler 實際堆疊效果不符**，
其中三項是標籤錯誤等級：

1. **VB3「CALL_DESC4」不是呼叫，是陣列存取**（10,161 次）。
   `00CC/006A/007E/0609/050F/0481/024A/0425` 的 handler 與 VB2
   陣列 token 是同一段低位址程式碼（VBRUN200/300 interpreter
   `0x0000–0x0FFF` 89.8% 位元組相同）：`lodsw cx=[dim]、
   lodsw bx=[desc]、call 0xB57`（陣列元素位址）後
   `push [bx]`（load）或 `pop [bx]`（store）。operand 是
   `[維度, 描述子]`，不是 `[nargs, 呼叫描述子]`。連帶影響：
   第六輪「VB3 呼叫對應 0/10,161」的分母本身是陣列存取，
   真正的 VB3 CALL_PROC 是被標成 `STMT_MARK_DESC_B/C` 的
   `62DD/62A7`（437 次，handler 與 VB2 `55F6` 同構）。
2. **屬性取值/設定標籤互換**：VB2 `PROP_DISPATCH_C (4AC6)` 與
   VB3 `STORE_DESC (4C72)` 是設定（descriptor kind `0x12`，
   dispatch kind `0x0C` 存入）；VB2 `PROP_DISPATCH_8 (4A5D)` 與
   VB3 `STORE_DESC_B (4C09)` 是取值（kind `0x11`，dispatch
   kind `0x08`）；VB2 `GET_PROP_DESC (48B5)` 與 VB3
   `COERCE_ONLY (4A63)` 是屬性參照解析（kind `0x11`，只呼叫
   coerce helper `4840/49EE`）。現版把 `STORE_DESC_B` 當 store
   渲染，663 句 restored 的賦值方向是反的。
3. **VB2 陣列 load/store 標籤錯位**：`00CC LOAD_ARRAY_ELEM`
   handler 尾是 `pop [bx]`（store），`006A/007E` 才是 load
   （`push [bx]`）；`2DDC LOAD_GLOBAL_STRING_VAR` descriptor
   kind `0x0C` 是字串存入。資料初始化敘述（值、索引、00CC）
   因此全被判堆疊殘留。

只修精確 token 角色（不動家族/未知、不改逐敘述堆疊重置），
原型實測 restored 即大幅提升；再加跨敘述持久堆疊與
Variant/For/呼叫引數框、家族 kind 分類後：

| 階段 | VB2 restored | VB3 restored | 說明 |
|---|---:|---:|---|
| 0 現版 | 1,463/6,949 = 21.05% | 3,079/18,277 = 16.85% | 與第六輪逐樣本一致 |
| 1 精確角色修正 | 3,657 = **52.63%** | 12,183 = **66.66%** | 逐敘述堆疊重置不變 |
| 2 +持久堆疊/引數框 | 4,144 = 59.63% | 13,122 = 71.80% | 跨 BOS 延續 |
| 3 +Variant/For/Select/method | 4,995 = 71.88% | 14,080 = 77.04% | |
| 3r 同上+resync 保守版 | 4,923 = **70.84%** | 14,033 = **76.78%** | partial 回滾堆疊 |
| 4 +家族/未知 kind 分類 | 5,676 = 81.68% | 15,371 = 84.10% | 推定上限 |
| 4r 同上+resync | 5,643 = **81.21%** | 15,353 = **84.00%** | 建議引用值 |
| 5 +runtime 近似 | 5,975 = 85.98% | 16,428 = 89.88% | 上限，函數身分未定案 |

階段 1–3 的修法皆有 handler 證據；階段 4 為 descriptor kind +
handler 型態分類（推定，逐類信心見 §5）；階段 5 只是
「彈引數推回傳」近似，不可直接當 restored 計分。

## 1. 方法與口徑

- 複刻 `_vb23_pseudo_proc` 判定逐敘述標根因（`stats_partial.py`），
  16 支樣本敘述/restored 計數與解碼器輸出逐支一致（16/16），
  確認統計口徑無誤。分母同第六輪：BOS 切分、排除僅
  epilogue/cleanup/mark 敘述。VB2 6,949 句、VB3 18,277 句。
- 根因分類：一敘述可多根因（「含根因」），另計「唯一根因」
  （只修該類即可 restored 的敘述數，衡量單類槓桿）。
- handler 證據：`handler_dump.py` 擷取 interpreter segment
  （VB2 seg23、VB3 seg25）以 objdump `-m i8086` 反組譯，
  輸出存 `h_*.txt`。descriptor kind 取 handler 入口前 2 bytes
  低 byte（結構 `[desc word][handler]`，前一 handler 以 jmp 跳過）。
- 原型 `proto_render.py` 分階段模擬，分母不變；resync 版在
  partial 敘述後回滾堆疊、呼叫回傳未被消費時丟棄，避免
  持久堆疊灌水（與非 resync 差 VB2 −0.8%、VB3 −0.1%，穩健）。

## 2. partial 根因統計

### VB2（partial 5,486 / 6,949）

| 根因 | 含根因敘述 | 唯一根因 | token 次數 |
|---|---:|---:|---:|
| 堆疊殘留 stack_residual | 3,157 | 998 | — |
| 明確標 partial 前綴 explicit | 2,467 | 393 | 3,685 |
| 家族 token | 1,675 | 394 | 2,657（敘述內；總量 2,776 含 BOS 家族） |
| 精確但未處理 mnemonic | 1,234 | 212 | 1,327 |
| 堆疊下溢 | 899 | 216 | 965 |
| 未知 token | 240 | 8 | 275 |
| 空運算式 | 198 | 23 | — |
| CALL_PROC 目標未對應 | 126 | 8 | 126 |

明細前列（token 次數）：`4AC6 PROP_DISPATCH_C` 1,012、
`365F PUSH_0B` 881、`4273 CMP_VARIANT_TEST` 369、
`4A5D PROP_DISPATCH_8` 344、`365C PUSH_0C` 310、
`3BC1 RUNTIME_CALL` 289、`4DA6 DIM_LOCAL` 196、
`1958 RUNTIME_FARCALL` 176、`1983 ARRAY_BOUNDS` 176、
`49B5 CALL_RECORD10` 175、`2A87/2A81 LOAD/STORE 家族` 144/133、
`37E4 CMP_EQ_INT_B` 96、`36BE PUSH_-1B` 40。
唯一根因明細：CMP_VARIANT_TEST 369 句全為唯一根因（Select Case
測試，渲染成二元比較即可全數 restored）、PUSH_0B 129、
CMP_EQ_INT_B 80、IF_FALSE 下溢 71（條件在前一敘述）。

### VB3（partial 15,198 / 18,277）

| 根因 | 含根因敘述 | 唯一根因 | token 次數 |
|---|---:|---:|---:|
| 堆疊殘留 | 11,042 | 3,093 | — |
| CALL_DESC4 未對應（實為陣列） | 7,385 | 965 | 10,161 |
| 明確標 partial 前綴 | 3,241 | 436 | 8,226 |
| 未知 token | 3,102 | 812 | 5,898 |
| 精確但未處理 | 1,421 | 172 | 2,262 |
| 堆疊下溢 | 1,160 | 426 | 1,305 |
| 空運算式 | 280 | 1 | — |

明細前列：`00CC CALL_DESC4_A` 4,459、`006A CALL_DESC4_B` 3,199、
`40DF VARIANT_OP_TABLE` 1,119、`3D47 RUNTIME_CALL_793F` 1,030、
`0609 CALL_DESC4_C` 801、`3767 PUSH_浮點/描述字` 611、
`050F CALL_DESC4_D` 591、`1972 RUNTIME_CALL_FRAME` 506、
`199D ARRAY/FRAME_OP` 506、`42FD VARIANT_CMP` 465、
`2137 VARIANT_FRAME_OP` 411、`6A63 STRING_OP` 407、
`416A VARIANT_OP_TABLE_B` 339、`2ACE/2A0D LOAD` 337/334、
`74C9 RUNTIME_THUNK` 304、`44B0/448C BOOL_CMP` 207/205、
`3791 PUSH_SINGLE_1` 206、`4B61 CALL_METHOD_DESC` 175。

堆疊殘留是兩版最大根因，但多數不是「敘述本身不平衡」，
而是角色錯誤（陣列 store 被當 load、屬性設定被當分派、
字串存入被當載入）與跨 BOS 延續（條件/運算元在前一敘述、
Select Case 左值、For 變數參照）造成。唯一根因殘留的典型型態：
VB2 `PUSH_STRING_LIT; 2DDC` x381（Hangem 字串存入）、
`值; 索引; 00CC` 陣列初始化；VB3 `值; TAG; LOAD_DESC; STORE_DESC`
x1,142（3DXWD）、`LOAD_DESC_DWORD; TAG; LOAD_DESC; STORE_DESC`
x608（WinTriv）——皆為單一賦值敘述被模型拆錯。

## 3. handler 定案與渲染修法（階段 1–3）

### 3.1 陣列存取（VB2/VB3 共用低位址）

handler 共同骨架：`lodsw cx=[dim]; lodsw bx=[desc];
（全域版 deref [bx] + 全域 ds）; lea bx,[bx+6]; call 0xB57`
（依 cx 個索引算元素位址，回傳 ds:bx），尾端決定存取：

| Token | 尾端 | 語意 | 現標籤 |
|---|---|---|---|
| `006A` | `push [bx]` | 全域陣列 load | VB2 LOAD_B ✓ / VB3 CALL_DESC4_B ✗ |
| `007E` | `push [bx]`（不 deref） | 陣列 load | VB2 LOAD_C ✓ / VB3 CALL_DESC4_H ✗ |
| `00CC` | `pop [bx]` | 全域陣列 **store** | VB2 LOAD ✗ / VB3 CALL_DESC4_A ✗ |
| `00E0` | `pop [bx]`（不 deref） | 陣列 store | VB2 STORE ✓ / VB3 未知（42 次） |
| `024A` | `fstps [bx]` | Single 陣列 store | VB3 CALL_DESC4_F ✗ |
| `0425` | `push dx; push bx` | 元素位址 load（lvalue） | VB3 CALL_DESC4_G ✗ |
| `0481` | `push dx,bx; call 7958` | 字串/Variant 元素 load | VB3 CALL_DESC4_E ✗ |
| `050F` | `push dx,bx; push [desc-2]; call 793F` | 型別分派元素 load | VB3 CALL_DESC4_D ✗ |
| `0609` | `mov ax,[bx]; jmp 型別表` | Variant 元素 load | VB3 CALL_DESC4_C ✗ |

堆疊順序（上下文+handler）：store 為 `值, 索引1..N, token`
（先彈索引、再彈值）；load 為 `索引1..N, token` 推元素。
VB3 `2F9A LOAD_ARRAY_ELEM`（單 operand、mov ax,0x0C）是
描述子字串/Variant 存入、`3234 LOAD_ARRAY_ELEM_B`
（mov ax,0x0B）是描述子參照載入，皆非陣列；現版以
operand[0] 當維度造成下溢（380+334 次）。

### 3.2 屬性/描述子 get/set/resolve

coerce helper（VB2 `4840` / VB3 `49EE`）：`lodsw ax=[operand
型別字]; pop bx; pop es`（目標 far ptr），以 operand
（如 `0xC00E/0x8005`，低 byte 為屬性/型別索引）做型別轉換
dispatch kind 0。之後：

- **設定**（kind `0x12`）：VB2 `4AC6`、VB3 `4C72`。
  helper 後 `pop bx; pop es; jmp` 至 dispatch kind `0x0C` 存入。
  堆疊：`值, TAG, 目標參照, token` → 賦值敘述。
- **取值**（kind `0x11`）：VB2 `4A5D`、VB3 `4C09`。
  helper 後 dispatch kind `0x08` 取值 + 型別表分派，推
  Variant 值（+tag 合併）。堆疊：`目標參照, token` → 值。
- **參照解析**（kind `0x11`）：VB2 `48B5/48A9`、VB3 `4A63`。
  只呼叫 helper 即 NEXT：`目標參照, token` → 屬性參照
  （供後續設定）。現版 VB3 把 `4A63 COERCE_ONLY` 列 identity
  跳過，賦值左值遺失（389 句 partial 含此、10 句 restored
  含此但左值錯誤）。
- **索引屬性參照**（kind `0x13/0x14`）：VB2 `4CD9 SET_PROP_IDX`
  （operand `[1, 0x8001]`，handler `call 4836; call 4D13`
  跳過 4 bytes operand 後推 far 參照）、`4AD1 GET_PROP_IDX`
  （跳過 operand[0]、lodsw desc、推 far 參照）；VB3 未知
  `4EB0`（93 次，kind `0x13`）同型。現版把 SET_PROP_IDX 當
  store 彈值，方向錯誤。
- 參照載入：VB3 `4A6E LOAD_DESC`（push `[desc+2],[desc]` far
  ptr）、`4AA7 LOAD_GLOBAL_DESC`（全域版）；VB2
  `48FB LOAD_GLOBAL_STRING`、`48C0 LOAD_LOCAL_STRING` 同型。
  渲染為 `desc_xxxx` 參照，由後續 get/set 決定讀寫。
- VB2 `2DDC`（mov ax,0x0C 後 lodsw desc、push far、call
  dispatch `6C07`）為全域字串存入；`2DDF` 入口跳過 mov，
  推定同義（上下文同為字串字面量後接，信心中）。

### 3.3 小常數/比較/浮點（VB1 稽核同類風險）

- `365F PUSH_0B`：`push 0; NEXT`；`365C PUSH_0C`：
  `mov ax,0xE4; push 0`；皆推 0（差別在 descriptor kind）。
  `36BE PUSH_-1B`：`mov ax,-1; push ax`。現版因名稱非純數字
  未處理（881+310+40 次）。
- `37E4 CMP_EQ_INT_B`：`mov ax,0xA6` 後落入 `37E7` 比較核心，
  與 CMP_EQ_INT 完全同義（96 次）。
- **VB2 比較方向錯誤**：`3833 CMP_LE_INT` handler
  `pop cx=b; pop ax=a; cmp a,b; jle 跳過 dec`，真值（-1）
  條件為 **a>b**；`3846 CMP_GE_INT` 同理真值為 **a<b**。
  標籤 LE/GE 應改 GT/LT，現版渲染 `<=`/`>=` 兩者皆錯
  （restored 中各含 21/23 句，partial 中更多）。EQ/NE 方向正確。
  VB3 `39CC CMP_LT_INT` 方向正確（真值 a<b）；`396A CMP_EQ`
  為 `mov ax,0xA6` descriptor 入口落入 `396D`，同義。
- VB3 `44B0/448C BOOL_CMP`：call Variant 比較 helper `4415`
  後 `mov ax,-1; jae`（真值 a>=b，推定）/ `mov ax,0; ja`
  （真值 a>b），推結果+tag 2。現版未處理（412 次）。
- VB3 `3767/376A/376D PUSH_浮點`：`mov ax,0x78/0x69/0x86`
  鏈落入 NEXT，是型別描述字 identity（同 VB2 TYPE_DESC），
  非浮點常數（926 次）。`3791 PUSH_SINGLE_1` 為 `fld1`（206 次）。
  `3B77 浮點運算變體` 為 `fsubrp` 二元減（136 次）；
  `3B6E FADD_SINGLE` 現版已處理。FPU 順序：`fdivp/fsubp`
  為 st(1) op st，a 先推入時結果 a/b、a-b 正確；
  `fsubrp` 為 st−st(1)，渲染方向須以推入順序驗證（推定 a−b，
  編譯器可能反序推入，未定案）。

### 3.4 Variant 運算

- VB2 `4273 CMP_VARIANT_TEST`：`mov cx,0x3A94` 比較表、
  `dx=-1`、型別分派；上下文恆為 Select Case：
  `BRANCH; 右值; TAG; 4273; IF_BRANCH2[真,假]`，左值保留在
  堆疊下層。渲染為 `(左值 = 右值)` 且不彈左值，369 句
  唯一根因全可 restored。
- VB2 `3C70 VARIANT_CMP`：call `3BED` 後 `je dec`，Variant
  等值比較二元運算（86 次）。`42C6 VARIANT_EQ` 現版已處理。
- VB2 `3F56/3FD0 VARIANT_TYPE_CHECK(_B)`：`mov dx,di` 型別表
  結構同 Variant 二元運算（非型別檢查），191 次；原型以二元
  運算建模有 84 次下溢，顯示部分上下文為一元/轉換，須再分。
- VB3 `40DF/416A VARIANT_OP_TABLE(_B)`：`mov dx,0x3EF8/0x3EE8;
  mov di,0x3F08`，兩種 Variant 二元運算（dx 表區分，推定
  `+`/`&` 或 `*`，未定案運算子），1,458 次。
- VB3 `42FD VARIANT_CMP`：call `4208/4264` 後 `and` 堆疊
  Variant，實為 **Variant And**（465 次）；鄰近 `4310` 為 Or。
- `4468 BOOL_COERCE`、`1050/10A3 COERCE_DISPATCH`、
  `1062 VARIANT_DISPATCH` 為一元轉換（彈 tag、轉換值），
  identity 建模正確；`211B ARG_FRAME` / VB3 `2137
  VARIANT_FRAME_OP` 為 `pop ax,es; sub sp,0x4C` Variant frame
  轉換，現版 VB2 列 identity 錯誤（84/411 次）。

### 3.5 呼叫/引數框/For/Select/Dim/method

- **CALL_PROC 不彈 nargs**：VB2 `55F6`（mov ax,0x23）/
  `55F9` handler `inc si; inc si` 跳過 operand[0]，lodsw
  desc；`55C0 CALL_PROC_C` 同樣跳過 operand[0] 後以
  `[desc]` 呼叫。引數經 `5DD5 STORE_LOCAL_ADDR`（call `5E35`
  算 slot、pop 值入 `[bp+di]`、推 far 參照）與
  `5D63 LOAD_LOCAL_VARIANT_ADDR` 放入 frame。現版彈 nargs 個
  堆疊值當引數，引數內容錯誤且造成下溢（CALL_PROC/B 下溢
  123 次；restored 中 CALL_PROC 148 句、CALL_PROC_B 101 句
  引數多半錯位）。修法：引數框收集 arg 參照，CALL 只推回傳。
  VB2 目標對應：CALL_PROC 268/268、CALL_PROC_B 174/174 對到
  seg3 描述子；CALL_PROC_C 126 次 operand desc 為小值
  （如 `[4,18]`）未對應，維持 partial。
- VB3 `62DD`（mov ax,0x23）/`62E0`/`62A7` 為 CALL_PROC 家族
  （437 次），operand `[nargs, desc]`，desc 為模組描述子區
  offset（如 392），與 seg3 程序描述子 desc_off 不同空間，
  對應未解（0/437），渲染 `call_desc_xxxx` 並標 partial，
  但堆疊效果可建模。
- For/Next：VB2 `1C70 FOR_NEXT_INT`（lodsw slot、limit 在
  `[bp+di]`、pop 變數 far ptr、inc、cmp、jg 出口、operand[1]
  迴圈目標）、VB3 `1C8A` 同型（未知標籤，87 次）、
  `1A7E` For 設定（pop limit/start/變數 far，92 次）、
  `1B1D/1B37 FOR_VARIANT/FOR` Variant 版、`1E08 SELECT_CASE`
  （mov ax,0x4D，92 次）。渲染標頭並管理變數參照堆疊。
- Dim：`4DA6 DIM_LOCAL`（pop/push far 參照、登記 cleanup，
  堆疊中性）、`1983/199D ARRAY_BOUNDS`（operand 為堆疊
  offset、修正陣列描述子，identity）、`4DDF/4FFC
  LOCAL_CLEANUP`、`5B19 ADJ_SP`（add sp,operand，彈/推
  operand/2 字）、`31F3 INIT_LOCAL_DESC`（推 local far 參照）。
  現版全標 explicit（VB2 合計約 600 次）。
- method 呼叫 `49B5 CALL_RECORD10` / VB3 `4B61
  CALL_METHOD_DESC`：operand `[vtable offset, 堆疊 offset,
  continuation 49AC/4B5x, ?, ?]`，handler 以
  `les bx,ss:[sp+operand1]` 取 object far ptr、vtable 分派
  far call。上下文多為 `...; CALL_RECORD; LOCAL_CLEANUP`。
  引數個數未定案（operand[3] 推定引數 bytes），原型以
  彈 object 推回傳建模（175/175 次）。

### 3.6 跨敘述堆疊與結構（Else/單行 If）

BOS 不是堆疊重置點：IF_FALSE 單獨成句（VB2 71 句唯一根因
下溢）、OR_INT+IF_FALSE（VB3 262 句）、CASE_BRANCH 單獨、
MUL_INT 單獨等，皆為運算元在前一 BOS 敘述。持久堆疊
（階段 2）VB2 +487 句、VB3 +939 句。

結構還原現況（分支目標對 BOS offset 對齊後）：
VB2 IF 類 1,272 次：目標下一敘述 783（單行 If 本體同句或
空 Then）、向前跳 462、其中目標前一敘述以 BRANCH 跳過的
**Else 型態 159**、向後迴圈 15、未對齊 12；IF 非敘述尾
359 次（單行 If），BRANCH 非尾 594 次。
VB3 IF 類 1,208 次：向前跳 1,207、Else 型態 155、未對齊 1；
IF 非尾僅 1 次，BRANCH 非尾 306 次。
現版只渲染 `If (cond) = False Then GoTo @target`，無
Else/End If/Select/For 縮排；restored 中 branch_not_last
VB2 60 句、multi_branch 31 句、branch+store 同句 VB3 345 句、
multi_store 覆寫 VB3 317 句——這些 restored 的文字遺失
分支本體或前一賦值，計分口徑應另標 structured 與否
（比照 VB1 第五輪 If 鏈解析：假跳目標 + 前一敘述 BRANCH
判定 Else，標籤目標容忍 BOS 差）。

## 4. restored 正確性風險（現版已計 restored 但文字錯誤）

| 風險 | 量 | 證據 |
|---|---:|---|
| VB3 STORE_DESC_B 當 store（實為取值） | 663 句 | kind 0x11、dispatch kind 8 |
| VB3 LOAD_DESC+STORE_DESC 多賦值覆寫 | 317 句 | multi_store 風險計數 |
| VB3 branch+store 同句遺失本體 | 345 句 | 風險計數 |
| VB2 CALL_PROC/B 引數彈 nargs 錯位 | 249 句 | handler 跳過 operand[0] |
| VB2 CMP_LE/GE 方向全錯 | 44 句（restored 內） | §3.3 handler 逐式 |
| VB2 branch_not_last/multi_branch | 60/31 句 | 風險計數 |
| VB2 LOAD_FIELD 當一般 load | 9 句 restored、67 partial | kind 0x11 屬性參照 |
| VB3 COERCE_ONLY identity 跳過 | 10 句 restored | 左值遺失 |
| 屬性 operand 呈 prop_c0xx | PROP_DISPATCH/STORE_DESC 全體 | operand 低 byte 為屬性索引，現版 `_vb23_desc_expr` 以 >=0xC000 呈 prop_xxxx，未拆型別字 |

建議整合時同步修正計分：restored 應要求角色正確，
上述句在修正前不應計 restored（或另列 structured/正確性欄）。

## 5. 家族 token 精確化與 VB3 未知分類（階段 4）

VB2 家族 2,776 次（敘述內 2,657 + BOS 家族 119）+ 未知
275 次，相異 328 個；VB3 未知 5,898 次（4.54%），相異
502 個。分類法：descriptor kind（入口前字低 byte）+
handler 型態（FPU opcode、比較 jcc、push 常數、陣列尾、
Variant 表、BOS 鏈、runtime dispatch call 目標等）。
已知 token kind 對照驗證：0x0B load（VB2 5,218 次/19 個、
VB3 18,711/18）、0x0C store、0x0E 陣列 load/索引、
0x0F 陣列 store、0x11 取值/參照、0x12 設定、0x13/0x14
索引屬性、0x23/0x24 CALL_PROC、0x43/0x45/0x49 分支、
0x4E/0x4D/0x3E For/Next，與 handler 行為一致。

分類結果（次數 / 相異）：

| 型態 | VB2 | VB3 | 信心 |
|---|---:|---:|---|
| kind load_desc (0x0B) | 490/27 | 711/31 | 高（kind+lodsw push） |
| kind store_desc (0x0C) | 134/19 | 440/25 | 高 |
| kind prop_idx_ref (0x13/14) | 113/6 | 138/8 | 中高 |
| kind prop_get/set (0x11/12) | 104/7、63/6 | 110/4、31/3 | 高 |
| kind array load/store (0x0E/0F) | 19/4、2/1 | 85/2、48/2 | 中高 |
| 陣列 handler 型態 | 92/6（另 array_access 110/15） | 2/1（另 159/13） | 高/中 |
| FPU 二元 / Integer 比較 / NOT | 63/4、67/4、27/1 | 155/2、90/6、43/1 | 高（opcode/jcc 定案） |
| push 常數 / 描述字 identity | 61/4、45/4 | 189/5、83/3 | 高 |
| BOS 變體 identity | 113/9 | 49/5 | 高（dec timeslice 鏈） |
| Variant dispatch/frame/二元/比較 | 92/4、35/1、16/2 | 136/3、10/2、122/2 | 中（運算子未定） |
| For/Next kind / 分支 kind | 48/6、29/1 | 202/8、107/6 | 中高 |
| DIM_LOCAL 型態 / 堆疊清理 / 浮點 frame | —/38/4、23/3 | 226/1、17/2、88/2 | 高 |
| runtime dispatch（call helper） | 264/28 | 295/24 | 身分未解 |
| **未分類** | **997/160** | **2,289/339** | — |

未分類前列：VB2 `19DB` 35（runtime farcall 變體）、
`2108` 35（Variant frame，sub sp,0x4C）、`10B5` 32
（Variant dispatch）、`5DE2/5E1B` 31/31（local Variant
addr/store，call `5E35/5E53`）、`0D09` 29（分支複製條件）、
`0DA1` 29（堆疊清理）、`3856` 27（NOT，已分類）、
`692D` 25（Variant dispatch 表）；VB3 `4FC3` 226
（DIM_LOCAL 等價，已分類）、`3C3D/3C76` 89/66（Variant
比較，已分類）、`6823` 80（浮點 frame）、`379A` 77
（fild 浮點常數）、`1060` 75（Variant dispatch）、
`3DC0` 74、`0D57` 74（分支清理）、`6132` 71
（runtime 敘述 descriptor，`b0 74 eb aa` 同 VB2 `544B`）、
`77B8` 66（Variant 二元表）、`52F4` 58（runtime farcall）、
`4160` 56（Variant 二元表 dx=0x3EDC）、`38EF` 55（Integer
乘，已分類）、`0709` 55（陣列存取）、`6819` 53、
`76A2` 51（runtime dispatch）。
runtime dispatch 入口格式：`call helper(6BEE/6C07/6C1B 或
793F/7958)` 後接 descriptor 資料（如 `68C0: e8 2b03 2c d5 00`、
`7604: e8 3803 23 d5 00`），函數 id 編碼在 descriptor/
入口位置，未定案；VB1 的 mask&0xFFF id 法不直接適用。

階段 4 以分類角色建模：VB2 81.21%、VB3 84.00%（resync）。
未分類+runtime dispatch 仍是主要殘餘（VB2 1,261 次、
VB3 2,584 次 token），逐一 handler 定案的邊際效益低於
先做階段 1–3。

## 6. 原型驗證與逐樣本預估

`proto_render.py` 階段定義見檔頭；渲染範例抽查：
Neural Ned 陣列初始化由 baseline `1 desc_00c0(1) partial`
變為 `desc_00c0(1) = 1` 等整表正確；BCRYP
`prop_c000 = desc_03d8 partial` 變為 `desc_03d8 = desc_03d0`
（字串變數賦值，屬性索引仍待命名）；Hangem Select Case
鏈在 resync 版因左值來自 runtime 結果被回滾而下溢，
非 resync 版可保留——Select 左值應標記為不可回滾的
結構堆疊條目。

逐樣本（restored/敘述）：

| 樣本 | 現版 | 階段1 | 階段3r | 階段4r |
|---|---:|---:|---:|---:|
| Hangem (VB2) | 77/1176 | 593 | 968 | 1055 |
| Ball Climber | 41/210 | 63 | 104 | 143 |
| Four Seasons | 390/1188 | 552 | 766 | 924 |
| Double Match | 225/910 | 358 | 498 | 615 |
| Neural Ned | 245/1640 | 1021 | 1326 | 1389 |
| Zanti! | 149/570 | 342 | 412 | 504 |
| King's Corners | 294/985 | 673 | 728 | 796 |
| Icicle Solitaire | 42/270 | 55 | 121 | 217 |
| 3DXWD (VB3) | 761/9048 | 6560 | 7105 | 7674 |
| Bogle | 100/1009 | 183 | 425 | 548 |
| Noisy Video Poker | 150/1010 | 331 | 526 | 737 |
| Amazons | 95/664 | 243 | 358 | 483 |
| Accordion | 42/245 | 64 | 70 | 157 |
| SWATM | 419/1438 | 941 | 1080 | 1187 |
| WinTriv | 52/219 | 167 | 169 | 194 |
| BCRYP | 1460/4644 | 3694 | 4300 | 4373 |

注意 3DXWD/BCRYP 提升主要來自資料表初始化敘述
（陣列/描述子賦值），屬真實還原但敘述權重高；
Ball Climber/Icicle/Accordion 提升較小，殘餘多為
runtime/家族 token。

## 7. 建議整合順序（給主代理）

1. **標籤修正**（語意表）：VB3 CALL_DESC4 家族改陣列存取
   名稱並移出呼叫分母；VB3 `62DD/62A7` 改 CALL_PROC；
   VB2 `00CC` 改 STORE_ARRAY、`2DDC` 改 STORE_GLOBAL_STRING；
   `4AC6/4C72` 設定、`4A5D/4C09` 取值、`48B5/4A63` 參照解析；
   VB2 CMP_LE/GE 改 GT/LT；`365F/365C` PUSH_0、`36BE` PUSH_-1；
   VB3 `3767/376A/376D` 型別描述字、`42FD` Variant And。
   同步修正完成度呼叫元件分母（VB3 真呼叫 437 次、對應 0）。
2. **渲染角色表**：以 token 角色（push/load-ref/get/set/
   array-load/array-store/binop/branch/call）取代 mnemonic
   前綴猜測；operand 型別字拆低 byte 屬性索引。
3. **持久堆疊 + 引數框 + resync**：跨 BOS 延續、TAG 合併、
   STORE_LOCAL_ADDR 引數收集、CALL 不彈 nargs、partial 回滾、
   Select/For 結構條目不可回滾。
4. **Variant/For/Select/Dim/method** 角色（§3.4–3.5）。
5. **家族/未知分類表**：kind+handler 型態自動分類，
   精確/推定分開統計（比照現有 family 口徑），未分類維持 partial。
6. **結構渲染**：Else（159/155 處型態）、單行 If、Select Case、
   For/Next 縮排；structured 與 restored 分開計。
7. runtime 函數 id 表（descriptor 資料解碼）與 method 引數
   個數定案後，再把階段 5 納入計分。

## 8. 未解

- runtime 函數身分/引數/回傳（VB2 RUNTIME_CALL 家族約 600 次、
  VB3 RUNTIME_CALL_793F/THUNK/OP 約 2,600 次）：descriptor
  資料格式與 id 對照未定案，階段 5 僅上限近似。
- Variant 二元運算子對應（dx 表 `3EE8/3EF8/3EDC` 等）、
  VARIANT_TYPE_CHECK 一元/二元分界、BOOL_CMP 方向（推定）、
  fsubrp 推入順序。
- method 呼叫引數個數（operand[3] 語意）、object 參照來源
  （堆疊 offset operand[1]）渲染。
- VB3 CALL_PROC desc（模組描述子 offset）→ 程序對應；
  VB2 CALL_PROC_C desc 對應；屬性索引 → 屬性名（表單定義
  prop 表未解）；描述子 operand → 變數名（無符號池，同第六輪）。
- 未分類家族/未知 token：VB2 997 次/160 個、VB3 2,289 次/
  339 個，多為低頻 runtime/Variant 變體。
- 持久堆疊在分支合流點的深度一致性未驗證（程序尾殘留
  >2 的程序 stage3r VB2 144/410、VB3 119/664，多因
  unmodeled token 佔位與 Select/For 結構條目）；整合時應以
  分支目標深度檢查取代線性模擬。
- 原型 restored 為堆疊平衡+角色覆蓋口徑，文字正確性僅
  抽查（陣列初始化、字串賦值、Select 鏈）；屬性索引、
  描述子名、運算子推定處仍須明標。

## 9. 交付檔案

- `report.md`（本檔）
- `stats_partial.py/.json/.txt`：partial 根因統計（複刻現版判定）
- `proto_render.py/.json/.txt`：分階段原型渲染與預估
- `classify_tokens.py/.json/.txt`：家族/未知 handler 型態分類
- `analysis2.py/.json/.txt`：Else/結構、restored 風險、呼叫對應、上下文
- `examples.py/.txt`、`examples_render.txt`：敘述型態與渲染對照抽樣
- `handler_dump.py`、`h_*.txt`：handler 反組譯證據
