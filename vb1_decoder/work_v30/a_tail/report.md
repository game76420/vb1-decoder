# 第三十輪 A 路（敘述長尾）報告

基線：v29 主程式 `vb1_decoder.py` SHA-256
`910026a8234b757588f7c967887edcab98cf0aa1e44fb87febec2f6f6f32164a`。
本路只複製到 `work_v30/a_tail/` 修改（`pkg_before_decoder.py` →
`pkg_after_decoder.py`／凍結版 `pkg_after_frozen1.py`），主目錄未動
（交付前已核對主程式雜湊不變）。樣本／runtime／VBX 只靜態分析，
未執行、未打包。推定身分明標「推定」，不計證實。

## 1. 普查（269 支，v29 量化 reason 分佈）

269 支 v29：439,602 / 468,541 = 93.82%，desync 0。未 restored
敘述的降級 reason（一敘述可多個）前列：

| reason | 數 | 性質 |
|---|---:|---|
| expr_operand_lost | 1,266 | 結構（殘留運算元） |
| call_indirect_unresolved | 905 | 結構（id2 間接呼叫身分） |
| underflow:call_arg | 760 | 結構（多為誤標 token 連鎖） |
| unknown | 355 | 多為 oplen 誤讀 |
| family | 266 | VB2 family token |
| bare_residual_unconsumed | 227 | 結構 |
| digit_method_receiver_lost | 226 | 結構（method 引數區彈過頭） |
| underflow:prop_idx | 190 | 結構（GET_PROP_IDX_D 模型） |
| spurious_literal | 161 | 多為編譯器清理敘述 |
| underflow:store | 155 | 結構（同 call_arg 根因） |
| placeholder_operand | 139 | 多為 Circle 省略 color |
| underflow:array_idx | 92 | 跨敘述索引 |
| 其餘 | <100/類 | 見 quant_before reasons |

結論：最大宗是結構降級而非 GUESS token；本輪逐類找根因，
以 runtime handler 靜態反組譯（objdump i8086，VBRUN200/300.DLL）
＋語料語境定案。

## 2. 定案與證據

### 2.1 VB3 0x3180/0x317D 誤標 STORE（最大根因，證實）
kind 0x0B LOAD 入口鏈（`ax=000B`）；handler `lods desc` 後
push `[bx+2]`、push `[bx]` far ptr，無 pop。舊標
`STORE_GLOBAL_VARIANT` 使 step pop＋渲染指派，Declare byref
buffer 註冊被吞，連鎖 `underflow:call_arg`（758 敘述中 529 含
0x3180、237 含 0x317D）與 `underflow:store`（136 中 107/19）。
更名 `LOAD_GLOBAL_VARIANT_REF`。對照 kind 0x0C 才是 STORE
（VB3 0x2DF8 `ax=000C` 確為 store，未動）。
例：IconWorks GetPrivateProfileString 框，修後堆疊
`[0, section, key, default, buffer, Len(buffer), file]`，
CALL nargs 6 正確彈 6 引數。

### 2.2 VB3 陣列元素 C 家族補齊（證實）
0x7210 kind13 call 0x7130/0x7135、0x72DB kind14 04 call 0x7135，
與既有 0x72C3/0x72D0/0x72EE 同家族（operand=[dim,desc]，
堆疊頂 base farref、其下索引）。舊標 LOAD_DESC_DWORD_B /
STORE_DESC_WORD_C 只彈 farref 致 expr_operand_lost
（AMAZONS.EXE 為主，120＋89 敘述）。更名
LOAD_ARRAY_ELEM_DWORD_C / STORE_ARRAY_ELEM_WORD_C 並加入
既有 C 家族 step 分支。

### 2.3 VB3 0x11BB 是 Variant 字串 tag 非字面 8（證實）
handler `push 8`，鄰 0x11C3 `push 0x8008`、0x11DD
`push 0x8009` 型別 tag 家族；語境恆在 UCASE/LEFT/LTRIM/STR/
RIGHT/MID 等字串函數後、COERCE/STORE_LOCAL_VARIANT 前。
舊標 PUSH_8 把 tag 當字面運算元殘留（expr_operand_lost 池中
出現 582 次）。更名 TAG_STRING_B（identity）。其餘 PUSH_n
已查：0x381C、VB2 0x3696 為真字面，未動。

### 2.4 VB3 oplen 修正（證實，影響分母另列）
- 0x6AE2 ARG_FRAME_CALL_C：handler 連呼叫 0x6B35＋0x6B53
  兩 lods helper = 2 operand（舊讀 1，第二字 0/1/2 誤讀
  unknown，72 敘述）。0x6B1B 只呼叫 0x6B35，未動。
- 0x34E5 IF_FALSE_LONG_B：假跳目標字（`mov si,es:[si]` /
  `add si,2`），約 35 敘述 unknown 目標值。
- 0x3708 FILE_INPUT_VAR_E：`inc si`×2 跳 operand。
- 0x2A36 FAR_STUB：`inc si`×2 跳 operand 0x4000
  （FAR_STUB_GUESS 本身仍 partial，只修 oplen）。

### 2.5 GET_PROP_IDX_D 單 operand 形（證實）
VB2 only，davedude 146＋WavSorter 44 = underflow:prop_idx
全部 190，皆 sole reason。單 operand 恆在 LOAD_GLOBAL_STRING
後，operand 為控制項索引（0x8000–0x8FFF），堆疊僅物件
farref、無索引；舊模型 dim=1 多彈不存在的索引渲染
`ctl_N(?)`。修：只彈物件、push 控制項身分名（寬 2）。

### 2.6 Circle 省略 color（證實）
placeholder_operand 139 sole 中 138 以 CIRCLE_CLOSER 結尾。
VB Circle color 引數可省略；無 GFX_COLOR_SET 即源碼省略，
非運算元遺失。修：color="?" 時渲染
`obj.Circle (coords), radius`（有 start/end 則
`,, start, end`）。BLACKOUT 41、WordsearchMania 34、
MultiLabel 23。

### 2.7 CALL_METHOD 引數區彈取上界（證實）
digit_method_receiver_lost 226 sole：arg_words=3、nargs=1、
ADJ_SP frame_space 填充，引數寬度低估（ADDR/GET_PROP/call
回傳寬 1）使舊模型彈掉 frame＋引數＋物件，物件變 PUSH_0
渲染 `0.method_2(...)` 等。修：已彈滿 ops[4] 個非
frame_space 條目且堆疊頂非 frame_space 時停彈——供給引數
數界定非填充條目，餘下 arg 區是填充不得彈物件。
上界加守衛：堆疊頂其下為 PUSH_0 return 槽（即頂為物件）
才停彈；其下非 0 者為真引數續彈——Cloner AddItem
item+index 形 ops[4]=1 但供給 2 引數，初版上界曾致
Cloner −1，守衛修正後 931/964 恢復且 3DXWD 增益保留，
全量逐支退步 0。

### 2.8 SET_PROP_IDX_D prop-id 形（證實）
operand[1] ∈ 0xC000–0xCFFF 時堆疊為 [value, tag/dummy, obj]
（InvestorsToolkit 例），舊模型渲染 `prop_1f(var) = 0`＋殘留。
修：彈 obj/tag/val 渲染 `obj.prop_XX = val`。非 prop-id 形
保留舊 PIM/Calendar 模型。

### 2.9 Currency 乘法（證實）
VB3 0x3D1D：`fildll [bx]`、`fildll [bx+8]`、`fmulp`、
`fdivs 10000`、`fistpll`，兩 8B Currency 運算元。
標 CURRENCY_MUL 加入 binop 表（寬度預設 1，未改寬表；
InvestorsToolkit 修後殘 1 underflow:currency_binop，見未解）。

### 2.10 VB2 0x3248 Declare 引數參照（證實）
handler `lods desc; push ds; push bx; push [bx-2]`，Declare
字串 buffer byref 註冊，堆疊運算式身分維持。舊 family 標
致 family 降級 44 敘述。標 ARG_FRAME_REF_B（identity）。

### 2.11 dispatch 身分（推定明標，不計證實）
- id75 DATE_FN（VB2 0x4FBF／VB3 0x5289）：push1 dispatch
  variant double；語境恆 Format$(x,"short date"/"Long Date"/
  "mmddyy")、與 CVDate 比較/相減、與 id61 Now/Time 對照
  （Notebook23 同敘述日期格式＋h:mm 兩呼叫）。渲染 Date()
  附註「dispatch id75 Date 推定」。25 敘述。
- id33 ERROR_STR_FN（VB2 0x66EC／VB3 0x7428）：語境恆
  LOAD_ERR 後。渲染 Error$(Err)。10 敘述。
- VB2 0x6B1E STRCOMP_FN：兩字串＋模式 0/1 → int，handler
  pop 比較、`mov ax,1`。BioBase StrComp(LTrim,LTrim,1)、
  WEREWOLF =1 比較。12 敘述。
- VB3 0x362B SEEK_FN：pop 檔案號 push Long；Seek #1,(x+4)、
  While x<LOF 語境。9 敘述（原 OPEN_FILE_B 誤名）。
- VB2 0x3021 STORE_DESC_VARIANT_SWAP：lods desc、pop tag、
  xchg 值入 desc 指向 frame 槽。渲染 `desc = val`。17 敘述。

## 3. 量化（同口徑 269 支）

修前：v29 quant（work_v29/quant_v29.json all269，269 =
290 − v29blind21），439,602 / 468,541 = 93.82%，desync 0。
修後：`quant_v30.py pkg_after_frozen1.py quant_after.json`
（269 支 plan 同 work_v29/a_tail）。

修後：441,779 / 468,545 = 94.29%，desync 0，errors []。
淨增 restored +2,177（+0.47pp）；statements 分母 +4
（oplen 修正，WordsearchMania +1、Spades27 +1、
GradeBook302 +2），與 restored 淨增分開計。
逐支對照（269 支同名同路徑）：退步 0 支；96 支有增益，
前列 davedude +154、RUMMY500 +154、HebrewCalendar +147、
FontMonster +117、Ultima21 +113、Notebook23 +108。
版別：VB1 90,812 不變（80.22%）、VB2 163,236→163,612
（98.48%→98.71%）、VB3 185,554→187,355（97.87%→98.82%）；
main31 42,297→42,334。
reason 前後（269）：underflow:call_arg 760→1、
expr_operand_lost 1,266→721、digit_method_receiver_lost
226→2、underflow:prop_idx 190→0、underflow:store 155→15、
placeholder_operand 139→1、unknown 355→238、
bare_residual_unconsumed 227→177、family 266→222、
underflow:binop 62→31、DISPATCH_75_GUESS 25→0、
DESC_OP_GUESS 17→0、DISPATCH_42_GUESS 12→0、
DISPATCH_33_GUESS 10→0、OPEN_FILE_B 9→0。
小幅上升（誠實列）：underflow:mid 26→30、
spurious_literal 161→162、underflow:currency_binop 2→3；
逐支 restored 無退步，屬 reason 轉移。
量化檔：quant_before.json（v29 all269 子集）、
quant_after.json（修後凍結版 SHA-256
6d42caccc0acf97a5e21f0eb180d57454d2aaf709db6a2e09269b984b5a32053）。

定向 probe（修前→修後，batch1 凍結前版本，10 支）：
3DXWD 8454→8464、AMAZONS 634→652、InvestorsToolkit
3208→3275、IconWorks 1278→1290、QDialer 1368→1370、
WavSorter 3381→3448、FontMonster 8392→8509、
HebrewCalendar 7228→7375、BLACKOUT 2309→2351、
davedude 8203→8357；desync 全 0，無逐支退步。

## 4. 測試

test_v30.py（test_decoder.py 副本，import 改指
pkg_after_frozen1、路徑調整）在修後副本上跑：
253 PASS / 1 FAIL（test_result.log）。
唯一 FAIL「VB2 偽 Basic partial 明標」：Ball Climber 修前
204/205（partial 1）、修後 205/205（partial 0），測試
預期「存在 partial 行」已過時，整合時應更新該預期，
非功能退步。

## 5. 整合注意

- 定案標籤區塊插在 `vb23_token_semantics` 前；其他路若同位置
  插入，後插入者覆寫同 token，整合順序需注意。
- TAG_STRING_B 與 CALL_METHOD 上界為廣域模型變更，已以
  全量逐支對照驗退步（見 §3）。
- oplen 修正使 statements 分母變化，淨增分開列。

## 6. 未解（誠實列）

- call_indirect_unresolved 905：id2 間接呼叫身分模板延伸，
  本輪未攻。
- expr_operand_lost 殘：EssentialHomeInventory
  Left$/Len 條件重複載入 60、Declare copy-back 殘留
  [0, arg_ref...]、LINE_CLOSER_NOCOLOR 32（GRAPHICS_COORD
  pop 數未定）、FPU 堆疊重複模型等。
- LODS_OP 殘 3（VB3 0x4B28）：handler lods operand、far call
  resolve、Set 語境，身分未證。
- DISPATCH_69/8/138/29/82/66/90/7 等身分未證，保留 GUESS。
- family 殘：VB2 0x0E9D/0x68F5/0x50F3/0x106F/0x67BA/0x3B00
  等 handler 已看、身分未定，不標 identity 灌分。
- unknown 殘：0x09CB（陣列 desc 清理/Erase 形）、0x70D2
  （字串欄位載入形）、0x3DED（Currency 比較方向未證）等。
- spurious_literal 161：多為 ERR_HANDLER_POP 等編譯器清理；
  排除分母屬口徑變更，本輪不做（restored +0、分母 −X，
  避免灌水嫌疑）。
- exit_ambiguous 46、comment_only 60、bare_*、underflow:
  array_idx（跨敘述索引）未攻。
- CURRENCY_MUL 結果寬度未入寬表（預設 1 vs Currency 4），
  影響未測，留待整合後驗證。
