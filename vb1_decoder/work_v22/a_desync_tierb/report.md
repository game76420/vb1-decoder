# VB 解碼器第二十二輪 A 路（desync + Tier B）報告

工作目錄 `work_v22/a_desync_tierb/`；主目錄原檔未改。樣本/runtime/VBX 只靜態分析，未執行、未打包、未上傳。

## 交付物

- 改後副本：`vb1_decoder_v22a.py`、`vb1_gui_v22a.py`（GUI 僅共用 `_fp_parse_props` 段同步）
- Patch：`patch_v22a_decoder.diff`、`patch_v22a_gui.diff`（diff -u 對主目錄原檔）
- 量化：`quant_v22a.json`（collect126）、`census126_v22a.json`、`resid1.json`
- 證據：`segflags.json`、`desync_locate.json`、`raw_desync.log`、`thunk_print_vb3.txt`、`thunk_dispatch_vb3.txt`

## 1. Desync 4 → 0（逐支逐程序根因）

### 1.1 WindowsMailManager（VB2）seg4_Proc17 @0x5866 token 0x6231
- 根因：operand 長度模擬誤計 5，實為 4。handler：`lods frame; lods 型別表位移; push si; add bp,di; call 61C3`（遞迴走型別表釋放 string/object/record），callee 首指令 `inc si` 操作的是型別表指標（p-code SI 已 push 保存），模擬器誤算 p-code operand +1，奇數偏移後全段錯位至 desync @0x5871。
- 證據：oplen=4 後 `58F2 PROC_EPILOGUE / 0E5E END_PROC / 0E5B END_PROC2 / 479B BOS4` 乾淨對齊；operand=[0xFE7A frame 負偏移, 0x01F0 型別表位移]；出現於程序尾。
- 修法：VB2_OVERRIDE 0x6231=4；身分定案 `LOCAL_CLEANUP_B`（identity prefix，不產敘述）。
- 影響：WMM 4,377/5,215 → 6,150/6,890（分母 +1,675：VB2 FOR_LONG oplen 修正一併恢復，見 1.2）。

### 1.2 FontMonster（VB3）OKButton_event_ff0b @0x23E8 token 0x1A8F FOR_LONG_SETUP
- 根因：operand 實為 4（[frame, Next cell 位址]），VB3 模擬誤計 2，VB2 同族（0x1A75/0x1A8C）模擬誤計 6。handler：`lods frame; pop step/limit/start; mov si,es:[si]` 取第二 operand 為 Next 後 cell 位址，1CCF 檢查：續迴圈 `mov si,[cell]`=迴圈體首、結束 `inc si,inc si` 跳 cell 後敘述。NEXT_LONG（0x1CC1）本已 oplen=4，FOR 端不一致。
- 證據：FontMonster operand2=0x2416，cell 內容 0x23EE=迴圈體 BOS 位址，cell 前為 NEXT_LONG 0x1CC1 [0xFFD0]；全語料 FOR_LONG 後「假 token」（32B2/301A/255E/74B2 等）皆為 cell 位址值。
- 修法：VB3_OVERRIDE 0x1A8F=4；VB2_OVERRIDE 0x1A75=0x1A8C=4。
- 影響：FontMonster 7,824/8,423 → 8,045/8,607（含 1.4）；VB2 全體分母 +1,774、restored +2,711（WMM 為主，BOS 不再被吞）。

### 1.3 Infothek（VB3）seg7_Proc79 @0x9CDA token 0x1F6D（VB2 對應 0x1F53）
- 根因：可變長度跳表 operand，模擬只計首 word=2，目標位址 0x9DFC 被當 token（≥handler 長度）desync，後段 1,238 bytes 未解。
- 證據：handler `xor cx,cx; lods ax; pop bx; dec bx; shl bx,1; cmp bx,ax; jbe 落空; add si,ax; mov si,[bx+si]`——operand=[表位元組數][目標位址…]，索引為堆疊整數（語料 4 例皆 LOAD_ERR 後，表長皆 2=單目標）；VB 語言中此形態即 `On expr GoTo` 跳表（Select Case 為逐一比較，非跳表）。
- 修法：operand_len 回傳新種類 `"jumptable"`，decode 依首 word 推進 2+表長（奇數/越界仍 desync 明標）；身分 `ON_GOTO_TABLE`，step pop 表達式渲染 `On {expr} GoTo @目標…`。
- 影響：Infothek 3,464/3,736 → 3,540/3,803。

### 1.4 FontMonster seg4（假程序 seg4_Proc0，desync @28）
- 根因：非 p-code 模組段被當 code segment 解碼。seg4 flags=0x1D10（與 seg3 描述子段相同），內容為描述子資料；seg3 模組表只含 seg5–18。
- 證據：全 126 支 VB2/VB3 共 862 段 index≥4，861 段 flags=0x1C10，僅此段 0x1D10（`segflags.json`）。
- 修法：`analyze_vb23` code segment 排除 flags&0x0100 段（兩處：主掃描與 seg3 程序數掃描）。分母變化屬段分類更正，非語意增益，明標。
- 影響：desync -1、假程序 -1。

## 2. Tier B 定案升級（證據：handler 本體 / dispatch thunk 靜態反組譯 / 跨版本同 id 對照）

全 126 GUESS token occ：8,828（221 distinct）→ 見量化節。升級清單（occ 為 v21 census）：

| 類別 | token | 新身分 | occ | 證據 |
|---|---|---|---:|---|
| Print Tab | VB2 5458 / VB3 613F | PRINT_TAB | 484 | al=0x62；thunk id98：abs、寬度取模、目前欄位算空格數（Tab 非 Spc） |
| Print 空字串分號 | VB2 5416 / VB3 60FD | PRINT_EMPTY_SEMI | 504 | push 0,0 + al=0x78；id120 字串型/分號模式 |
| Print 字串分號 | VB2 541D | PRINT_ITEM_STRING_SEMI | 425 | al=0x78 同 VB3 6104 已定案 |
| Print # 設定 | VB2 35D5 | FILE_PRINT_SETUP | 541 | dispatch id79 同 VB3 375B 已定案 |
| On Error GoTo | VB3 1FC6 | ON_ERROR_GOTO_B | 380 | lods 標籤/push si/錯誤框，同 VB2 1FAA 已定案（原誤標 LODS_OP_GUESS） |
| field 字串 load | 70D5/32AF/32B2/326F/326C/3296/3282/3293/66B3 | LOAD_FIELD_STRING | 761* | dispatch id18（*含 FOR_LONG 假 token 32B2 93 例，修正後消失） |
| field 字串 store | 70EE/32EF/32EC/32F8/66C2 | STORE_FIELD_STRING | 377 | dispatch id20 定長字串存入，同 VB2 63B2 已定案 |
| Input # 變數 | 3512/3559/3698；3536/36B6 | FILE_INPUT_VAR[_B] | 146 | dispatch id123（bl=2）/id127（bl=3） |
| Date$/Time$ | id62/id64 | DATE_STR_FN/TIME_STR_FN | 60 | DOS AH=2A/2C + 格式化 |
| DateSerial/TimeSerial | id51/id53 | DATESERIAL_FN/TIMESERIAL_FN | 44 | 三引數轉 Double 日期 |
| MkDir/RmDir | id105/id125 | MKDIR_STMT/RMDIR_STMT | 32 | DOS AH=39/3A |
| Loc/FileDateTime/VarType | id96/id88/id139 | LOC_FN/FILEDATETIME_FN/VARTYPE_FN | 35 | 位置+1 / DOS 日期解包 / 型別碼映射 |
| Atn/Cos/Exp/Log/Sin/Tan | id143–153 | ATN/COS/EXP/LOG/SIN/TAN_FN | 137 | fpatan/fcos/f2xm1/fyl2x/fsin/fptan |
| Currency Abs/Neg/Sub/Mul | id154/156/157/158 | CURRENCY_ABS/NEG/SUB/MUL | 13 | 64-bit 符號/取負/減（lret 8）/×10000 正規化 |
| Kill/EOF/Now | id102/id91/id61 | KILL_STMT/FILE_EOF_ID91/DATE_NOW_ID61 | 254 | DOS AH=41 / 既有 id 定案對照 |

step 渲染同步補齊（引數 pop、回傳寬度、敘述/表達式形），非僅改名。

### 維持推定（證據不足，明標未解）
- GET_PROP_FIELD_GUESS 492（079D：push desc[0x16]&1，屬性身分未定）
- FORMAT_VARIANT_GUESS 434、TABLE_DISPATCH_GUESS 362、STR_REGISTER_GUESS 353（id31 字串註冊/交換，來源敘述形未定）
- VARIANT_UNARY_GUESS 183、CURRENCY_OP_GUESS 177（0E9D farcall 重定位目標決定身分）、FILE_FINALIZE_GUESS 174（id114）
- DISPATCH_94 148（LOF/FileLen 未分）、DISPATCH_47/48 194（型別轉換 helper）、DISPATCH_87 67（FileCopy 候選）、DISPATCH_13 61、DISPATCH_150 48（^ 候選）、DISPATCH_86/134/128/129/74/75 等
- OBJECT_ASSIGN_GUESS 210、OBJECT_RELEASE_GUESS 27、ARG_FRAME_GUESS 128、ON_ERROR_GUESS 73（錯誤框退出形，Resume 類未定）、LODS_OP_GUESS 其餘、INT_BINOP/LONG_ADD/FPU_CMP 方向未定者

## 3. resid=1 / VB1 Return-Exit / MMControl-CommonDialog

- 全 126 VB2/VB3 resid=1 census（`resid1.json`，8,935 例）：artifact（0/call:/select_expr）4,248、字面值 695、表達式 3,992（其中 IF_BRANCH_DUP 合法 dup 845）。其餘多為跨敘述延續（索引預載、Select/Case 延續），全面降級會誤傷，不加 blanket 守衛。
- 真根因找到：原 `SGN_FN` token（VB2 3A8E/3A91/3AA4、VB3 3C14/3C17/3C2A）handler 為 `fxch+fcompp` 雙 pop + je/jne push -1/0，實為 Single 比較 `FCMP_EQ_B`/`FCMP_NE_B`，非 Sgn。舊 step 只 pop 一個運算元（把比較常數 0# 當 Sgn 引數、真運算元殘留 resid=1，即 v21 Crossword ElseIf 案例）。已更名 + binop 渲染（pop 雙運算元），expr_operand_lost 1,045→990，restored +47。

### VB1 Return/Exit
- token 0x3FD6 handler：`mov ax,ss; mov ds,ax; cmp [bp-8/-10/-12],0…; xchg ax,[2e92] 錯誤框`——程序尾清理 epilogue，非來源 Return/Exit（GoSub Return 為 0x1987，Exit Sub/Function 編譯為跳 epilogue 分支，種類已由 exit_kind 判定）。
- 改渲染 `' 程序尾清理（epilogue，非 Return/Exit）`（comment-only）。口徑收緊：VB1 loose restored -4,272（全為 epilogue 敘述），strict exec 分母原已排除此類、不受影響。非退步，明標。

### MMControl / CommonDialog 版本變體
- 不做版本維度硬表，改「主表失敗才試變體鏈、整段走完才採、props 明標 VARIANT」fallback（decoder/GUI 共用段一致）：
  - MMControl 變體：prop {1,26,28,30,31,32,33,34,36}=u8（MissileMaster 鏈：1=0,4=0,6=0,7=geom8,10=6,…,39='WaveAudio',40=路徑，整段走完）
  - CommonDialog 變體：prop {5:str,8:str,35:u8}（SoundStage：5='Open File',8='wav',26=bool,35=0,37=geom8，整段走完）
- 結果：MissileMaster MMControl 11/11 parse_ok（原 0/11）；SoundStage CommonDialog 1 例 variant parse_ok（原 unknown prop79）；主表成功者不受影響。

## 4. 量化對照（collect126 同口徑）

| 範圍 | v21 | v22a | desync |
|---|---|---|---|
| 全126 | 212,090/235,488=90.06% | 211,855/237,519=89.19% | 4→0 |
| 全92 | 164,422/180,769=90.96% | 164,539/182,790=90.02% | 4→0 |
| 主31 | 43,175/46,532=92.79% | 42,041/46,538=90.34% | 0→0 |
| 主31 VB2 | 6,651/6,878=96.70% | 6,688/6,883=97.17% | 0 |
| 主31 VB3 | 19,632/19,881=98.75% | 19,667/19,882=98.92% | 0 |
| 主31 VB1 | 16,892/19,773=85.43% | 15,686/19,773=79.33% | 0 |
| 全126 VB2 | 69,648/75,790=91.90% | 72,392/77,564=93.33% | 1→0 |
| 全126 VB3 | 81,051/88,080=92.02% | 82,344/88,337=93.22% | 3→0 |
| 全126 VB1 | 61,391/71,618=85.72% | 57,119/71,618=79.76% | 0 |
| 盲34 | 47,668/54,719=87.11% | 47,316/54,729=86.46% | 0 |

分母 +2,031 來源：desync 恢復（Infothek +67、FontMonster +184 含段分類更正）+ VB2 FOR_LONG BOS 恢復（WMM +1,675 等）。VB1 下降全為 epilogue 口徑收緊（-4,272）；VB2/VB3 restored 合計 +4,037。

## 5. 測試
- test_decoder（改 import 副本）：251 PASS / 1 FAIL。FAIL 為 Rattler 完成度斷言（epilogue 口徑收緊：restored 1004→930、comment_only 141→215），整合時需更新斷言或裁決口徑。
- test_samples（改 import 副本）：204 PASS / 11 FAIL，11 FAIL 全為 VB1 主樣本完成度門檻（同 epilogue 口徑，降 0.3–1.5 點），無其他退步。
- test_gui 未跑（GUI 僅共用 `_fp_parse_props` 同步，函數與 decoder 逐字一致已驗證 import ok）；整合時建議 Xvfb 跑一次。
- GUESS token occ 8,828（221 distinct）→ 4,674（160 distinct）；unknown 932→887；family 763→764（分母恢復）。

## 6. 仍未解
- Tier B 維持推定清單如上（最大 GET_PROP_FIELD 492、FORMAT_VARIANT 434）。
- resid=1 守衛：見 census 結論。
- ON_ERROR_GUESS 錯誤框退出形身分；CURRENCY_CMP 方向；DISPATCH_94 LOF/FileLen。
- FontMonster seg4 段分類規則以 flags&0x0100 為據（語料僅 1 例），新樣本若有同旗標真模組需再驗。

## 7. 全功能盤點小表（全126，metrics126.py 同口徑 v21→v22a）

| 功能 | 分母/口徑 | v21 | v22a | 證實/推定/未解 |
|---|---|---|---|---|
| 程序切分 | procs_ok/procs | 16,239/16,243=99.98% | 16,385/16,385=100% | 證實（ENDPROC 對）；分母 +142 為 desync/FOR_LONG 恢復 |
| token 對齊 | desync 段數 | 4 | 0 | 證實 |
| token 語意命名 | known/tokens | 99.94%（family 3,294） | 99.94%（family 3,295） | precise 1,498,817→1,513,155；GUESS occ 8,828→4,674（Tier B 推定明標） |
| 型別/BOS 分類 | type_classified/type_toks | 392,679/392,698 | 396,361/396,382（99.99%） | 未分類 19→21（分母恢復帶入） |
| 描述子對應 | slot_named/slot_ops | 99.56% | 99.55% | 身分對應證實；真名 slot_true_named 0.67%→0.78%（真名本體多不在 exe，未解明標） |
| 呼叫對應 | calls_named/calls | 18,198/18,545=98.13% | 18,446/18,762=98.32% | 直接 10,831、間接已解 4,417/4,722；未解 316 |
| Declare | 池函式/名稱/link 對應 | 1,190/1,190/438 | 同 | 名稱池定案證實；描述子對應 link=w23 證實 438，其餘未驗證明標 |
| 事件名 | events_named/events | 3,347/5,557=60.2% | 3,348/5,569=60.1% | 事件→程序參照證實；事件名推定，event_ff 未命名 2,221 |
| 結構化 If | structured_if/if_goto_total | 18,157/23,018=78.9% | 18,498/23,317=79.3% | ElseIf links 766→792；retained_branch 11,033（未結構化保留 GoTo 明標） |
| 結構化 Select | chains/tests | 1,641/5,128 | 1,677/5,221 | 證實鏈；VB3 chains 685→678（分母/形狀變化） |
| 結構化 For/Do/While | for_paired/do/while | 3,518/415/273 | 3,557/424/303 | 配對證實；loop_cond 398→407 |
| 常數/字串提取 | form_strings/scalar | 47,068/25,077 | 47,072/25,081 | inline 字串證實；截斷上限 200/100 每模組（完整度上限明標） |
| 表單/控制項 | controls parse_ok | 20,746/21,023=98.68% | 20,762/21,023=98.76% | variant 明標 16；geometry 17,807、caption 12,988 不變 |
| 偽 Basic | restored/statements | 90.06% | 89.19% | VB1 epilogue 口徑收緊 -4,272；VB2/VB3 +4,037 |

未提升項（證據不足維持推定）：事件名（ff 索引→名稱對照表未全）、Declare 描述子對應（link=0 者）、描述子真名、GET_PROP_FIELD/FORMAT_VARIANT 等 Tier B、間接呼叫未解 316。
