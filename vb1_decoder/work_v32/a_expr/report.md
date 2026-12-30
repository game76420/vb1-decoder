# VB 解碼器第三十二輪 A 路（敘述長尾）報告

工作目錄 `work_v32/a_expr/`；基底主程式 `vb1_decoder.py`（v31，SHA-256
`f2ee38424d45b1fc3ea4cb673632d358c016276c04086df34d9906978ed5e30d`，與
`work_v31/quant_v31.json` 記錄一致）唯讀未改。修改只在副本
`work_v32/a_expr/vb1_decoder.py`，`patch_decoder.diff` 為對基底的
`diff -u`。樣本 exe/dll/runtime/VBX 全程只靜態分析（handler 反組譯用
objdump 對 runtime interpreter segment 切片），未執行任何樣本；未打包、
未上傳，未改 README/GUI。

## 量化（全 332 支，同口徑）

| 範圍 | 前（v31） | 後（v32A） | desync |
|---|---|---|---|
| all332 | 531358/562889 = 94.40% | **532169/562904 = 94.54%**（+811） | 0 → 0 |
| all311 | 503743/532310 = 94.63% | 504546/532325 = 94.78%（+803） | 0 |
| blind31 | 27615/30579 = 90.31% | 27623/30579 = 90.33%（+8） | 0 |
| VB1（110 支） | 118426/146511 = 80.83% | 不變 | 0 |
| VB2（109 支） | 200923/202889 = 99.03% | 201429/202902 = 99.27%（+506） | 0 |
| VB3（113 支） | 212009/213489 = 99.31% | 212314/213491 = 99.45%（+305） | 0 |

量化檔：`quant_before.json`（v31 基底，SHA 與主程式一致）、
`quant_after2.json`（副本 SHA-256
`609f39716647a95dde7d84450d36d08a0b87b335a625e4dc8c2f3aef121c3603`），
errors 皆 []。93 支 restored 增加。

主要 reasons 變化（all332）：expr_operand_lost 693→254、
spurious_literal 208→97、unknown 208→108、
call_indirect_unresolved 102→7、family 201→126、
bare_residual_unconsumed 189→114、bare_array_fragment 80→67、
underflow:method_obj 7→0、underflow:method_arg 4→0；
增加項誠實明列：comment_only 27862→27909（spurious 轉移）、
underflow:array_idx 155→181、bare_var_ident 67→72、
underflow:array_val 4→9、underflow:mid 30→35。

逐支無退步檢查：332 支中 2 支 restored 微降，皆為誠實降級非真回歸：SotCalc20 1825→1823、ZBWIN 1833→1832。基底版以殘留堆疊假值呈現（如 SotCalc20 `var_seg5_00e8(local_00e6) = 0` / `= local_00fe`、`global_00fa = (0 & Format$(0, "0.00"))`）計 restored；修正後假值來源被正確消費，該敘述值未還原呈 `?` 降 partial。其餘330 支無退步。

分母說明：FOR_SINGLE_SETUP 等 operand 長度修正使原被誤吃為 operand 的
BOS 字正確切分，少數樣本敘述總數小幅增加（WindowsMailManager
6884→6888、ViaPrint 4423→4431、ViaPrint15 4854→4856、PGTW
5026→5027），非改分母灌分；`comment_only` 仍計入分母、未攻。

## 逐類根因／證據／改法

### 1. expr_operand_lost（693 → 254）

普查（census：儀器化 `_vb23_pseudo_proc` 記錄每敘述 delta reasons、
堆疊前後、token 序列）顯示多數不是運算元遺失，而是堆疊模型少彈
一格、殘留被 guard 誤判。逐形修正：

- **索引屬性 0xC000+prop 形**：VB3 handler `0x4EC7`/helper `0x4EEA`
  pop dx/bx/es，恆彈物件 far+索引；舊版只在 operand 0x8000–0x8FFF
  彈物件，0xC000+prop 形把物件誤作索引、真索引殘留。改為
  operand≥0x8000 彈物件，≥0xC000 呈 `obj.prop_xx(index)`。
- **LOAD_LOCAL_VARIANT_ADDR 消費堆疊值**：VB2 handler `0x5D63` call
  `0x5E53` 把堆疊值轉 Variant 暫存再 push 位址，值恆被消費；舊版
  僅字串字面值消費，prop/運算式值殘留。改為頂非 `0`/`frame_space`/
  `arg_ref` 時彈值呈 `arg_ref(value)`。
- **呼叫回傳槽 PUSH_0**：編譯器在引數下方預置 `0` 回傳/status 槽
  （同既有 CALL_METHOD 模型）；直接/間接呼叫彈完引數後若頂為 `0`
  彈之。例外：`PUSH_0` 後接 `PUSH_TYPE` 為真 Variant 0 運算元
  （MathWiz `0 - call`），標記 `(0)` 避免誤吃——此形曾造成
  underflow:binop +2，修正後消失。
- **STORE_LOCAL_VARIANT 為 peek**：VB2 handler `0x5D72` 迴圈複製
  Variant 至本機暫存槽，堆疊值保留供後續 IF/store 消費；舊版 pop
  使後續運算誤吃 PUSH_0 回傳槽（條件呈 0 卻計 restored）。改 peek
  不 pop。連帶 CALL_METHOD 引數彈取停止條件補強（供給引數已滿且
  堆疊剩 ≤2 格即停，Infothek 回歸修正）。
- **STORE_DESC_STRING 位址形**：VB3 token `0x6FE8/0x6FEB` handler
  `lods desc; pop bx; add bx,[di+6]; pop ds`，堆疊
  `[.., value, target_far]`、operand 為型別描述子；desc 形 `0x32C8`
  為 push desc 目標。舊版通用 STORE 只彈一格呈 desc 名，值與目標
  殘留/互換。位址形改彈 target+value 呈 `target = value`。
- **STORE_FIELD_WORD/DWORD/CURRENCY**：handler pop target far 後
  pop value 存入；舊版只彈 value 呈 desc 名。改彈 target+value。
- **LOAD_ADDR_DOUBLE_DEREF（VB2 0x5F52，原誤名 LOAD_DESC_DOUBLE）**：
  handler `lods desc; pop bx; add bx,[di+6]; pop ds; fldl [bx]`，
  彈 far 位址、operand 為型別 desc。PGTW 比較形
  `array(i) >= global` 舊版推 desc 名致位址殘留。改彈位址呈其值。
- **LOAD_PICTURE_FN dispatch 形**：operand `[0x8000+id, nargs]` 且
  nargs>1 為通用 dispatch 呼叫（MathWiz ARG_FRAME_PUSH 後 6 引數），
  非 LoadPicture；舊版只彈 1 引數。改彈 nargs 引數呈身分名
  `call:dispatch_xx(...)`（原方法名未知，不宣稱還原）。
- **CALL_FRAME 不彈回傳值**：VB3 handler `0x4FFC` 為 Variant temp
  清理迴圈，不彈呼叫回傳值；舊版彈 `call:` 呈 Call 敘述，致後續
  store/binop/setprop 消費回傳值時 underflow（CardsMore25
  underflow:store 9、Spades27 prop_set_val 3、PrintLabel binop）。
  改保留回傳值，敘述尾裸 `call:` 由既有敘述尾渲染 Call 敘述、
  次敘述首 consuming 檢查清理。此形在回傳槽修正前被殘留 `0`
  假值掩蓋（`local = 0` 計 restored），屬誠實化連帶修正。

### 2. unknown（208 → 108）

VB3 handler 靜態反組譯定案新 token：

- `0x3DD2/0x3DED` STR_GE_CMP/STR_LE_CMP（call 字串 cmp helper
  `0x3D73` 後 jae/jbe；VB2 `0x3C4C/0x3C67` 對應形，補齊 GE/GT/LT/LE）。
- `0x6CFD` STORE_FIELD_WORD（ax=0x12 入口，同 `0x6D00` 本體）。
- `0x31F4` LOAD_LOCAL_ADDR_C（kind 0x0B 入口 push desc 位址）。
- `0x0E6F` EXPR_MARK_C（mov ax,0x4AB; NEXT identity）。
- `0x385E` PUSH_SINGLE_INLINE_VALUE（flds es:[si]，operand 為
  IEEE Single 位元；舊版呈 `var = 0`）。
- `0x7281` LOAD_ARRAY_ELEM_FARREF（call `0x7130`，
  operand=[dim,desc]；模擬 operand 長度誤 0，override 4，連帶消除
  operand 字被誤解為 unknown token）。
- `0x7317` STORE_ARRAY_ELEM_FARREF（call `0x7135` 後 fstps）。
- `0x021E` STORE_ARRAY_SINGLE_ELEM（陣列 store 族首入口，ax=0xF
  預置跳 fstps 本體同 `0x024A`）。
- `0x09CB` ARRAY_ASSIGN_FILL（pop value/array far，逐元素 call
  `0x6F0B` 填入後字串指派 helper；堆疊效果與逐元素填入有 handler
  證據，確切源碼語法未證實，呈 `target() = value`，此點明列）。
- `0x1AC8` FOR_SINGLE_SETUP（fld1 step、fstps limit/start、
  operand=[frame,目標]，override operand 長度 4；舊版誤解為
  LOCAL_CLEANUP_B+unknown operand 字）。
- `0x1021/0x0FF7` PRECISION_DOUBLE_B/SINGLE_B（fstpl/fldl、
  fstps/flds 捨入 identity）。
- `0x0E88` INT_TO_SINGLE（fild [sp]; pop ax 入口）。

### 3. family（201 → 126）

VB2 handler 定案：

- `0x0E9D` CURRENCY_FROM_INT（與 VB3 同 handler 形）。
- `0x68F5` VARIANT_FROM_DOUBLE（call dispatch 後 fstpl Variant 槽、
  push tag 7）。
- `0x2C0E` LOAD_DESC_CURRENCY（lods desc，push far 4 words）。
- `0x3B00/0x3B06/0x3B0C/0x3B12` VARIANT_TO_DOUBLE 族（call `0x6C07`
  dispatch helper Variant→FPU 入口；堆疊 identity、寬度 2，
  確切轉換型別依 handler 入口+上下文，證據等級明列）。
- `0x1AAE` FOR_SINGLE_SETUP / `0x1AB4` FOR_SINGLE_STEP_SETUP
  （fstps limit/start、pop var far、operand=[frame,目標] override 4；
  1AAE fld1 step=1，1AB4 step 在 FPU 頂，堆疊
  `[var, start, limit, step?]`）。
- `0x2EEE` STORE_DESC_SINGLE（ax=0xC 入口 fstps [desc]）。

### 4. call_indirect_unresolved（102 → 7）

根因：id2 模板投票的 proc 記錄 w7 高 byte 驗證模型錯誤。模板唯一
指向已知描述子卻被誤殺：MathWiz desc4368 w7=0x0334（nargs=2）、
Infothek desc3072 w7=0x0834（nargs=1）、PictureThis10 desc712
w7=0x0734（nargs=4），w7 高 byte 非 nargs（疑引數 frame word 數）。
改驗 proc 記錄 w10 模組歸屬須在模組鏈內（Infothek seg7/11 →
desc368 w10=72 全域模組為跨模組實例；曾試「本 seg 模組或鏈首」
過嚴，Tyahoo 間接未解 6→23 回歸，放寬至鏈內後 Tyahoo 6→0）。
模板投票 unanimity 不變；無模板/不一致者維持未解不猜。

### 5. spurious_literal（208 → 97）／bare_*／comment_only

`spurious_literal` 主形為 cleanup 敘述（ERR_HANDLER_POP 等）呈殘留
堆疊頂 `0`。ERR_HANDLER_POP handler 證實彈錯誤鏈 frame 字、非源碼
運算式；不改分母、不排除 cleanup 敘述。上游堆疊修正使多數
spurious 轉為 `comment_only`（分類誠實化，非 restored 增益，明列
不灌分）或被真消費。GradeBook `bare_var_ident` 4→9 為同類原因
轉移（殘留清理後新露出的 cleanup 敘述），總 restored 仍 +46。

`bare_array_fragment` 普查數高於最終 reason 數，多數被下一敘述
pending-bare 機制正確消費回溯 restored；跨兩敘述以上消費未證實，
不擴大 pending 窗口（避免灌分）。

### 6. underflow:array_idx（155 → 181）

主形敘述僅 `LOAD_ARRAY_ELEM_ADDR_B [dim,desc]`+`MARK_ARRAY_DEREF`，
敘述首堆疊空、索引不在堆疊（PGTW/GradeBook）。handler 證實索引
應在堆疊；疑 BOS 切分把索引 push 切到前敘述或 frame 槽機制，
前後敘述上下文證據不足，本輪未改（誠實保留）。PGTW 此項
41→48：LOAD_ADDR_DOUBLE_DEREF 修正後新露出的陣列位址敘述，
總 restored 仍 +22，明列。

### 7. exit_ambiguous（51 → 51）

單 token EXIT_BRANCH 落點在程序尾，Exit For/Do/Sub/Function 不可
由落點區分；偽程序 step 無可靠結構化迴圈上下文，不猜，保留。

### 8. partial_unrestored VB1（286）

本輪未攻（A 路目標為 VB2/VB3 長尾）；維持原狀。

## 子集驗證（修正後 vs v31 基底，desync 皆 0）

- WindowsMailManager 6733→6826/6888（expr 73→0）
- GradeBook 12483→12529/12682（expr 27→0、spurious 39→11）
- GradeBook302 15441→15491/15721（expr 11→0、unknown 38→6）
- Infothek 3765→3775/3796（call_indirect 8→0）
- MathWiz 2042→2075/2077（expr 15→0、call_indirect 18→0）
- WealthPartner 1614→1637/1666（family 65→23）
- SuperClock13 957→976/978（unknown 21→2）
- ViaPrint 4396→4416/4431（family 15→0）
- ViaPrint15 4824→4828/4856（unknown 19→14）
- PictureThis10 1336→1351/1357（unknown 20→4、call_indirect 6→0）
- Tyahoo 916→922/934（call_indirect 6→0）
- PGTW 4896→4918/5027（expr 28→6）

## 測試

`test_decoder.py` 複製至本目錄（僅調整 BASE/樣本相對路徑指向解碼器
根目錄，import 本目錄副本 decoder；主測試未改）執行結果：
**ALL PASS（254 PASS / 0 FAIL）**，log `test_after.log`。無測試預期
需更新。

## 未解／風險

- ARRAY_ASSIGN_FILL 確切源碼語法未證實（handler 堆疊效果已證）。
- VARIANT_TO_DOUBLE 族確切轉換型別依 handler 入口+上下文。
- LOAD_PICTURE_FN dispatch 形原方法名未知，身分名呈現。
- call_return_slot 彈 `0`、LOAD_LOCAL_VARIANT_ADDR 彈值、
  索引屬性彈物件、STORE_LOCAL_VARIANT peek、CALL_METHOD 停止條件
  皆以全語料逐支無退步檢查把關（見量化節）。
- underflow:array_idx、exit_ambiguous、VB1 partial、Parsec 陣列族
  疑 operand 資料誤解形、VB2 variant 比較族（0x3B87 等運算子未定）
  維持未解不猜。
- 真機/Windows 驗證未做（只靜態分析）。
