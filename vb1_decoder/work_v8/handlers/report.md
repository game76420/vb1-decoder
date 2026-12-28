# 第八輪研究B：handler 語意定案

只研究、未改 `vb1_decoder.py` 本體。樣本與 runtime（VBRUN200/300.DLL）只做 NE 解析 + `objdump -m i8086` 靜態反組譯，絕未執行。

## 結論先行

1. **Variant 運算子表已定案（證實）**：VB3 `40DF`=Variant `+`、`416A`=Variant `-`、`4160`=Variant `*`；VB2 `3F56`=Variant `+`、`3FD0`=Variant `-`（現名 `VARIANT_TYPE_CHECK(_B)` 為誤名）。現行 `variant_op` placeholder 可直接換成真運算子（不增 restored 數，但消除 placeholder）。
2. **發現 runtime dispatch id 系統**：handler `call` dispatch helper 後的描述子 byte `b` 決定函數 **id = b+1**（b=0xFF 時 id=0x100|下一 byte），經 thunk segment 跳轉表到 runtime 函數；**VB2/VB3 共用同一 id 表**。由此證實：id32=字串串接 `&`（VB2 `3BC1`/VB3 `3D47`）、id6=`Chr$`（`678D`/`74C9`）、id10=`Mid$`（`6872`/`75BC`）。推定強：id45=`Str$`/`CStr`、id36=`Space$`、id37=`String$`、id18=`Left$`、id9=`Len`、id21=`LTrim$`、id30=`RTrim$`。
3. **BOOL_CMP 方向有真 bug**：VB3 `448C` 應為 `<=`，現碼渲染 `>`（錯）；`44B0`=`>=` 正確。證據：BCRYP 範圍檢查 `x; PUSH 30000; 448C; x; PUSH -30000; 44B0; VARIANT_AND`，且 handler jcc 方向吻合（448C ja 為假即真、44B0 jae 為真）。
4. **最大單一槓桿 VB3 `4CA8`**（571 次、sole 上界 405）：物件/屬性參照載入，堆疊效果證實（push 1 參照、吸收 operand[0] 型別字），盲測樣本（CLOCKSOL 247/CARDWAR2 157/TTT 87）partial 主因即此。
5. **預估增益（上界口徑，見下）**：Tier A（證實）VB2 +348 敘述（70.93%→75.83%）、VB3 +1,937（74.81%→84.19%）；再加 Tier B（堆疊證實、身分推定，明標不建議直接計 restored）VB2→80.66%、VB3→87.76%。

## 統計口徑

20 支樣本（第七輪 16 支 + 盲測 GOLF/CARDWAR2/CLOCKSOL/TTT）。以 `analyze()` 指令 + pseudo 行 `partial @` 標記對齊 BOS 敘述切分（同 `_vb23_pseudo_proc` 的 meaningful 過濾，逐 proc assert 對齊）；explicit = 精確 mnemonic 但 `step()` 落入 else 分支（複刻其 predicate）。「sole 上界」= partial 敘述僅含一個壞 token 者；underflow/間接呼叫未對應無法由靜態掃描排除，故 sole 與增益模擬皆為**上界**。腳本 `stats_partial_v8.py`、結果 `stats_partial_v8.json/.txt`；上下文 `contexts.py/.txt`；增益模擬 `gain_sim.py/.json`。

| 版本 | 敘述 | restored | partial | partial 無三類 token（≈underflow/呼叫） |
|---|---|---|---|---|
| VB2 | 7,099 | 5,035（70.93%） | 2,064 | 140 |
| VB3 | 20,651 | 15,449（74.81%） | 5,202 | 92 |

- VB2：family 2,690 次/1,701 敘述/284 相異；unknown 281/246/38；explicit 789/372/6。family 長尾（284 相異）是 VB2 上限主因，單 token sole 上界最大僅 35。
- VB3：unknown 7,294/4,015/518；explicit 4,653/1,461/13；無 family。VB3 restored 低於第七輪 77.7% 是盲測三支（CARDWAR2 192/519、CLOCKSOL 161/490、TTT 297/591）拉低。
- restored 內 placeholder/推定（已計 restored、語意未定案）：VB3 `40DF` 244、`44B0` 210、`448C` 208、`1B37` FOR 116、`416A` 86；VB2 `49B5` CALL_RECORD/method 171、FOR_NEXT 族 76/62/55/48、`3FD0` 40、`3F56` 38。本輪已定案其中 Variant 運算子與 BOOL_CMP 方向；method 引數個數仍未定（見下）。

## Runtime dispatch id 系統（新發現）

- Dispatch helper：VB2 `6BEE/6BF3/6C07/6C1B`、VB3 `793F/7944/7958/796C`，結構相同。handler `call helper` 後跟描述子 byte `b`，**id = b+1**（b=0xFF 時 id=0x100|下一 byte）。bx=2*id，門檻 bx<0x9A（id<0x4D）、<0x11E（id<0x8F）、其餘高段，far jump 至 thunk segment 入口。
- Thunk segment：VB2 seg48@0x594（id<0x4D）、seg50@0x54A（中段）、seg57@0x32（id>=0x8F）；VB3 seg49@0x594、seg51@0x524、seg58@0x32。入口 `jmp cs:[bx+disp]`，表項 `(disp+2*id)&0xFFFF` 為同段函數 near offset。NE relocation type-2（selector）項佐證（如 VB3 0x79B3→seg51）。
- NE exports 僅 WEP/VARPTR/THUNRTMAIN，runtime 內部函數無名，身分靠 thunk 函數反組譯 + 上下文判定。
- **id 表 VB2/VB3 共用**：同語意 token 同 id（`3BC1`/`3D47` 皆 id32、`678D`/`74C9` 皆 id6、`68C0`/`760A` 皆 id45）。工具 `runtime_id.py`（scan + thunk_target）、`thunk_dump.py`、輸出 `runtime_id.txt`、`thunk_vb2_a/b.txt`。注意 scan 視窗 128 bytes，後段命中可能是鄰近 handler，以首命中為準。

### Runtime 身分定案

| id | token（VB2/VB3） | 身分 | 信心 | 證據摘要 |
|---|---|---|---|---|
| 32 | 3BC1 / 3D47 | 字串串接 `&` pop2 push1 | 證實 | thunk seg48:7E0A 兩長度相加、rep movs；上下文 `desc & "str" & Chr$(13)` |
| 6 | 678D / 74C9 | `Chr$` pop1 push1 | 證實 | 配 1 字元、bh=0 檢查、存 byte、lret 2；prev PUSH 13/10 |
| 10 | 6872 / 75BC | `Mid$` pop3 push1 | 證實（上下文） | thunk 7A8E lret 0xC，字串+start/len longs；BCRYP `Mid$(s,i,1)` |
| 18 | 321B 續 / 6E70 | `Left$` | 推定強 | thunk 7C61 自字串開頭複製 cx 字元、lret 6 |
| 36 | — / 7604 | `Space$` | 推定強 | al=0x20 固定 call 7B34；`PUSH_10;INT_TO_LONG;7604` 後串接 |
| 37 | 6946 / 7690 | `String$` | 推定強 | al 取自引數、lret 6 |
| 38 | 694C / 7696 | `Asc` 疑 | 推定 | thunk 7B59 讀字串首字元 call 84B4 |
| 9 | 684C / 7596 | `Len` 疑 | 推定強 | thunk 78EC 字串長度（82DC+84B4）、lret 4 |
| 21 | 68AB / 75F5 | `LTrim$` 疑 | 推定 | thunk 7BD5 自開頭掃空格 0x20 |
| 30 | — / 75FE | `RTrim$` 疑 | 推定 | thunk 7BB8 std 自尾掃空格 |
| 45 | 68C0 / 760A | `Str$`/`CStr`（al=2 Integer） | 推定強 | thunk al=2、lea bp+6、call 7C51 轉換、lret 2；int 串接/存 desc |
| 46–49 | 7610/7639/7621/763F | 型別轉換族（al=0x14/8/4/0x18） | 推定 | 7C51 ah=0x2E dispatch；CInt/CLng/CSng/CDbl/CVar 對應未定 |
| 50 | 6915 / 765F | `Format$` 疑 | 未定 | thunk 8C82 大函數 sub sp,0x236 |
| 19/24 | 756A / 75EF | Right$ 族疑 | 未定 | thunk 7A6C/7A52 |
| 31 | 6A63 續 | 字串引數登記/比較輔助 | 未定 | thunk 7D62 比較 far ptr/值 |
| 15/42 | 3BC1 鄰近核心 7EAF/7EB2 | 字串相等比較（repz cmpsb） | 推定強 | dl=1/0 兩入口 |
| 148/146 | 3A44 | 浮點一元（Int 疑） | 推定 | seg57 FPU 核心 ax=0x400/0xC00；上下文 Int(Rnd*n)+1 型態 |

## Variant 運算子表定案

結構（VB3）：handler 設 dx=運算核心表基底、di=型別對→結果型別表；pop tag ax、找另一運算元 tag、bl=結果型別（2..9）；cx=`cs:[dx+2*bl-4]`（算術核心 offset），jmp `cs:[0x3EB6+2*bl]`（運算元載入 stub）。運算子由 dx 基底位移決定，核心為各型別 add/sub/imul/fadd/fsub/fmul。皆二元 pop2 push1。

| token | dx | 運算子 | 核心證據 | 信心 |
|---|---|---|---|---|
| VB3 40DF VARIANT_OP_TABLE | 0x3EF8 | `+` | 3FFA add int、4014 add long、4067/407A fadd、409F currency、4083 date；入口有字串串接特殊例（0x8008/string tag） | 證實 |
| VB3 416A VARIANT_OP_TABLE_B | 0x3EE8 | `-` | 4005 sub、4022 sub long、4070/4095 fsub、40B3、408C | 證實 |
| VB3 4160（unknown） | 0x3EDC（di=0x3F48） | `*` | 400E imul、4040 long mul、4075/409A fmul、40B9 | 證實 |
| VB2 3F56 VARIANT_TYPE_CHECK | 0x3D72 | `+` | 3E74 add、3E8E add long、3EE1 fadd；含字串特殊例。現名為誤名 | 證實 |
| VB2 3FD0 VARIANT_TYPE_CHECK_B | 0x3D62 | `-` | 3E7F sub、3E9C sub long、3EEA fsub；無字串特殊例 | 證實 |

Variant 邏輯：VB3 `42FD`=And（證實，call 4208/4264 後 and 堆疊 Variant）；鄰近 `4310`=Or、`4293`=Xor、`42A6`=Eqv?、`42B4`=Imp? 皆**推定**（xor/not+xor 核心位置），採用前須再驗。
Variant 比較（helper 4415，xor 0x80 bias 有號比較）：`448C`=`<=`（ja 為假即真）、`44B0`=`>=`（jae 為真）上下文證實級；`449E`=`<`、`44C2`=`>` 消去法推定。**現碼 448C 渲染 `>` 應改 `<=`。**
Float 比較（helper 3C02 fxch/fcompp/sahf，CF=1 表 a<b、ZF=1 表相等）：`3C3D`=`>`（ja）、3C50 入口=`>=`（jae）、3C63 入口=`<=`（非 ja）、`3C76`=`<`（jb），證實；鄰近 3C17=`=`?、3C2D=`<>`? 推定。

## 逐 token 定案（前列）

完整機器可讀版見 `tokens.json`（868 筆：全部 partial token + placeholder 定案；tier A=證實可攻、B=堆疊證實身分推定、C=未定/長尾）。以下為前列摘要（次數/sole 上界）。

### VB3

Tier A（證實）：`3D47` &（1030/151）、`4CA8` 屬性參照載入（571/405）、`75BC` Mid$（233/200）、`2F3B` STORE_LOCAL_INT（196/83）、`1A7E` For 設定 Integer pop3（156/68）、`31C2` 全域位址載入（156/32）、`1C8A` FOR_NEXT_INT（144/73）、`37D8` push Single 10（108/105，常數表 0x3774 起實讀 2..10）、`4A7F` LOAD_LOCAL_DESC_FAR（98/40）、`4EB0` 索引屬性參照（93/49）、`3C3D` Single `>`（89/0）、`2F74` STORE_LOCAL_SINGLE（79/26）、`3200` LOAD_LOCAL_ADDR 變體（79/0）、`379A` push Single 2（77/27）、`74C9` Chr$（304/4）、`4FC3` DIM_LOCAL 等效 identity（344/110）、`3B89` fdivrp `/`（88/0，方向比照 FSUBR 推定）、`3B80` fmulp `*`（71/3）、`3C76` Single `<`（69/4）、`2CC4` LOAD_DESC 變體（69/0）、`2CF0` LOAD_DESC_SINGLE（68/0）、`6823` Single 存堆疊槽 identity（80/0）、`4160` Variant `*`。
Tier B（推定，明標）：`1972`/`199D`/`6A63`/`6A72` Declare 呼叫 frame 族 identity（506/506/407/180，sole 皆≈0，須整族一起攻；SWATM 型態 `PUSH_0;LOAD;PUSH_STRING;&;STRING_OP;1972;PUSH_0;CALL_FRAME_PUSH;199D;CALL_PROC_C;STRING_OP_B`）、`2137` Scale frame（417/0）、`22E9`/`2314` 圖形座標對 pop2（295/269）、`26C1` Line 敘述（284/0）、`760A` Str$（114/47）、`7604` Space$（92/28）、`6132` Print（71/0，al=0x74，同 VB2 544B）、`3503` IF_FALSE Integer（66/40）、`34B4` IF_FALSE Variant（89/5）、`77B8` Variant coerce identity（66/2）、`1060` Variant dispatch identity（75/0）、`3DC0`+`0D57` 字串比較分支對（74/74）、`75F5` LTrim$ 疑（64/0）。
Tier C（未定）：`756A` id19（73/2）、`39B9`（65/43）、`4C14`（63/36）、`38EF`（62/33）、`10F1`（63/0）。

### VB2

Tier A（證實）：`3BC1` &（292/20）、`2A87`/`2A81` 全域 Variant 載入（144/34、133/35）、`678D` Chr$（100/9）、`360B` fld1（38/0）、`39E8` faddp（37/0）、`0729`/`007B`/`0055` 陣列載入變體（32/19、30/12、21/7）、`3856` NOT（27/23）、`3820` 整數 `>=`（24/24）、`0D09` 複製條件+分支（30/29）、`0DA1` pop2 清理（30/30）、`321B` 全域位址載入（25/10）、`3164` 全域值載入（25/1）、`0F1C` push 0x8003 型別標記（24/0）、`3659` push 0（29/0）。
Tier B（推定，明標）：`1958` Declare frame（176/3）、`544B` Print（86/0，字串為版權/載入文字）、`211B` Scale frame（84/0）、`4875` 方法 vtable 0x30 identity（37/31）、`3A44` Int 疑（37/0）、`19DB` Rnd 疑（36/2）、`35D5`+`2108` Variant frame 對（35/35）、`4CF0`/`4CD2`/`4D06` 索引屬性參照（31/24、29/23、25/24）、`68C0` Str$（30/3）、`692D` Variant→字串 dispatch identity（28/10）、`1DF1`/`1DEE` For/Next Variant（26/26、24/24）、`6872` Mid$（22/1）、`5EF1`/`10B5`/`5DE2`/`5E1B`/`35B5`/`34AB`/`350C`/`3530`。
Tier C（未定）：`501E` vtable 式呼叫（51/14，MsgBox/屬性皆未證）、`0E35` 旗標分支（26/25）、`2D53`（22/4）、`684A`（20/2）。

### Method / 間接呼叫

- Method（VB2 `49B5`/VB3 `4B61`，已計 restored 內 171 次）：operand 5 words `[vtable_offset, stack_offset_of_object, continuation(0x49AC/0x4B58), op3, op4]`；handler bx=sp+op1（物件 far ptr）、push op4、lcall vtable[op0]。引數已在堆疊，op3 見 2/4/10/15/16/19，疑引數 bytes 或 method id，**未定**；典型型態 `PUSH_0;LOAD obj;DIM_LOCAL;TYPE_DESC_78;ADJ_SP[-2];CALL_METHOD[120,2,...,15,0];LOCAL_CLEANUP[1]`，PUSH_0 疑唯一引數。現模型 pop 物件 push `obj.method_N(...)` 留引數殘差（未檢查）。引數個數推定，不建議宣稱增益；vtable offset 對應方法名未知。
- 間接呼叫（VB2 `55C0`/VB3 `62A7`）：operand `[nargs, slot]`，slot 執行期填入，靜態目標未解（同第七輪）。partial 無三類 token 者 VB2 140/VB3 92 含此類與 underflow。

## 可攻下清單與預估增益

增益模擬（`gain_sim.py`）：partial 敘述所有壞 token 都在攻下集合內才計轉 restored；不排除 underflow/間接呼叫，故為**上界**，實作後須以真實 pseudo 重跑驗證。

| 集合 | VB2 | VB3 |
|---|---|---|
| 現況 | 5,035/7,099 = 70.93% | 15,449/20,651 = 74.81% |
| +Tier A（證實）上界 | +348 → 75.83% | +1,937 → 84.19% |
| +Tier B（推定，明標）上界 | 再 +343 → 80.66% | 再 +738 → 87.76% |

建議順序：(1) VB3 `4CA8`+`4FC3`+`4EB0`+`4A7F` 參照載入族與 `3D47`/`75BC`/`74C9` runtime 身分；(2) Variant 運算子真渲染 + `448C` 方向修正（不增數、消除 placeholder 與錯渲染）；(3) VB2 全域載入 `2A87`/`2A81` + `3BC1`/`678D`；(4) Tier B 整族（Declare frame、圖形 frame/座標、Print、Str$/Space$）須明標推定，是否計 restored 由張書維裁決；(5) VB2 family 長尾 284 相異逐一攻收益低，優先以 dispatch id/描述子 kind 歸納族規則。

## 未解

- Method 引數個數（op3 語意）與 vtable offset 方法名；間接呼叫靜態目標。
- Runtime id19/24（Right$ 族）、id38 Asc、id41、id20、id50 Format$、id46–49 轉換對應、id31、id66/67、id79–81/99/107/127–130/134/138、id2 本機 Variant 輔助。
- VB2 `501E`、`0E35`；VB3 `756A`、`39B9`、`4C14`、`38EF`、`10F1`。
- Variant Or/Xor/Eqv/Imp 入口、float 比較 `=`/`<>` 入口、BOOL_CMP `<`/`>` 入口皆推定待驗。
- `6A63` 淨堆疊效果（id31 lret 未查）、`26C1` 精確 pop 數。

## 產出檔案

`report.md`（本檔）、`tokens.json`（868 筆逐 token：次數/sole 上界/pop/push/語意/渲染規則/信心/runtime id/證據）、`stats_partial_v8.py/.json/.txt`、`contexts.py/.json/.txt`、`runtime_id.py/.json/.txt`、`thunk_dump.py`、`thunk_vb2_a/b.txt`、`gain_sim.py/.json`、`make_tokens.py`、handler 反組譯 `h_vb2_top1-3.txt`、`h_vb3_top1-3.txt`、`h_vb2_helpers.txt`、`h_vb3_helpers.txt`、`h_vb3_frame.txt`、`h_vb3_variant.txt`、`h_vb3_variant_cores.txt`、`heads.txt`。
