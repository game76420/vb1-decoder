# VB 解碼器第二十九輪 E 路：新盲測／回歸量化

日期：2026-12-30。工作目錄 `work_v29/e_blind/`，只改副本
`vb1_decoder.py`（SHA-256 `ecd00c3d…0fc7`），根目錄 v28 本體
未改（SHA-256 `b0a976a1…d607`，與 `backup_v28_decoder.py`
相同；GUI `1ed76c45…b9d` 未改）。修法以
`vb_decoder_v29_e.patch`（173 行，`apply_patch.py` 套回 v28
基線逐位相同已驗 PATCH_REPRO_OK）交付。樣本/runtime 只靜態
分析、絕不執行、不打包、不上傳公開包；來源全登記
`sources.json`。競品只學公開宣稱，未拆核心、未找破解。

## 結論先行

1. **新盲測 21 支**（VB1 7／VB2 7／VB3 7，exe SHA-256 不在
   既有 2,212 hash 盤點內、exe basename 不在既有語料、
   archive ID 不在歷輪已用 976 ID 內）：v28 本體 restored
   **16,911/18,543＝91.20%**、**desync 2**（全 CDPROW）、
   表單 125、控制項 2,167、parse_error 0、unknown 111。
2. **缺口已修**：CDPROW desync 2 根因 operand 誤計
   （0x363A DESC_REF_REGISTER operand 2→4、0x689F
   ARG_FRAME_CALL_D operand 0→4，兩段截斷復原 +457 敘述）；
   VB3 欄位 Double/Variant load/store（0x6C52/0x6C6C/
   0x6D7F/0x6D9B）、STORE_DESC_RECORD（0x2DE6）、
   IsNull/VarType（0x4832/0x483A）、PUSH_VARIANT_NULL
   （0x41E0）、STR_CURRENCY/DIR 本體入口（0x115F/0x53D1）、
   ARG_FRAME_CLEANUP_C（0x694F）、LOCAL_RECORD_CLEANUP
   （0x6F79）、LONG_GE/LE_CMP（0x3B36/0x3B2A）、
   RND_FN_ARG（0x19FB）、7135 陣列元素位址 load/store
   （0x72C3/0x72D0/0x72EE）、PUSH_IMM16_C（0x76A8）；
   VB2 GRAPHICS_COORD_10_G（0x22EE）。Tier B guess 明標
   不計 restored：DISPATCH_33/69_GUESS（0x7428/0x0EBC）、
   RECORD_COPY_GUESS（0x76AF）、VARIANT_TABLE_OP_GUESS
   （0x74E1）。修後 **17,573/19,000＝92.49%**（敘述
   +457 為 desync 復原、restored +662）、desync **2→0**、
   unknown **111→2**、family 10 不變。
   CDPROW 92.38→**97.24%**（4,654/4,786）、DIVSLOTS
   90.61→91.44%、Z-SHARE 96.15→96.39%、invoice
   98.97→99.05%。
3. **quant 腳本已備**：`quant_v29.py <decoder> <out.json>`
   跑 269＋新 21＝**290 支**（plan 已驗 290，VB1 96／
   VB2 95／VB3 99），agg 含 all185/all206/all227/all248/
   all269/all290、blind25/26/27/28/29 及各版別與歷輪組，
   供整合後同口徑對照。本路未跑全語料（整合後跑）。

## 1. 新盲測選樣與量化

選樣：archive.org `win3_*`（未用 unique 812，sorted 每 13
取 1、offset 0/2/4/6/7/8/9/11 八批；前四批新鮮命中不足
7 支/版故續抓四批，量測前定案）＋`win31_festival_*`
（未用 0，已枯竭），共試取 499 個不重複 archive ID
（`candidates_*.json`、`fetch*.log`；VBRUN*_ZIP 單品池
unused_ZIP 0，`search_*.json`）。NE import 驗版本
（VBRUN100/200/300），來源 URL／archive id／zip 與 exe
bytes+SHA-256 全登記 `sources.json`（含排除 612 項：
non-VB 531、hash 已在語料 67、basename 已見 11、
installer 2、exe>2MB 1）。選樣規則量測前定案
（`make_sources.py`）：fresh hash、basename 未見、
distinct zip+basename 取最大 exe、非 installer、
exe≤2MB、每版依 exe bytes 排序等距取 7 支
（pool distinct VB1 16／VB2 14／VB3 11）。

| 樣本 | 版 | v28 restored | 修後 restored | desync | 表單/控制項 | parse_err | 來源 |
|---|---|---|---|---|---|---|---|
| myclock | VB1 | 39/59 66.10% | 同 | 0→0 | 1/16 | 0→0 | win3_myclock |
| DDETEST | VB1 | 302/348 86.78% | 同 | 0→0 | 2/31 | 0→0 | win3_pfe00402 |
| NUMGES | VB1 | 157/199 78.89% | 同 | 0→0 | 5/124 | 0→0 | win3_NUMGUESS |
| DRAGON | VB1 | 1084/1200 90.33% | 同 | 0→0 | 5/80 | 0→0 | win3_dragonc |
| arcshell | VB1 | 332/533 62.29% | 同 | 0→0 | 7/63 | 0→0 | win3_arcshell |
| NDWIN | VB1 | 853/1106 77.12% | 同 | 0→0 | 6/90 | 0→0 | win3_ndwin |
| EUCHRE | VB1 | 1478/1821 81.16% | 同 | 0→0 | 8/125 | 0→0 | win3_winech10 |
| 4alaunch | VB2 | 84/84 100.0% | 同 | 0→0 | 2/15 | 0→0 | win3_4alnch10 |
| unarjsw | VB2 | 140/150 93.33% | 同 | 0→0 | 3/63 | 0→0 | win3_unarjsw |
| COLORMW | VB2 | 67/67 100.0% | 同 | 0→0 | 2/33 | 0→0 | win3_color12 |
| circular | VB2 | 775/799 97.00% | 同 | 0→0 | 4/45 | 0→0 | win3_circular |
| APPLMATH | VB2 | 2265/2333 97.09% | 同 | 0→0 | 6/86 | 0→0 | win3_APPLMATH |
| invoice | VB2 | 1253/1266 98.97% | 1254/1266 99.05% | 0→0 | 13/386 | 0→0 | win3_invit |
| GTG | VB2 | 820/884 92.76% | 同 | 0→0 | 17/263 | 0→0 | win3_GettheGi |
| TELEPATH | VB3 | 320/322 99.38% | 同 | 0→0 | 1/25 | 0→0 | win3_telepath |
| RVBJ | VB3 | 696/712 97.75% | 同 | 0→0 | 5/58 | 0→0 | win3_RVBJ21 |
| 3SHUFF | VB3 | 232/232 100.0% | 同 | 0→0 | 2/31 | 0→0 | win3_3SHUFF10 |
| CDPROW | VB3 | 3999/4329 92.38% | 4654/4786 97.24% | 2→0 | 15/344 | 0→0 | win3_cdprow |
| Z-SHARE | VB3 | 800/832 96.15% | 802/832 96.39% | 0→0 | 11/147 | 0→0 | win3_ZombieCa |
| PDH2JD | VB3 | 781/788 99.11% | 同 | 0→0 | 8/118 | 0→0 | win3_PDHunt2 |
| DIVSLOTS | VB3 | 434/479 90.61% | 438/479 91.44% | 0→0 | 2/24 | 0→0 | win3_Diversio |
| **合計 21** | | **16,911/18,543＝91.20%** | **17,573/19,000＝92.49%** | **2→0** | **125/2,167** | **0→0** | |

分版修前→修後：VB1 4,245/5,266＝80.61%（不變，VB1
reasons 口徑未記錄）、VB2 5,404/5,583＝96.79%→
5,405/5,583＝**96.81%**、VB3 7,262/7,694＝94.39%→
7,923/8,151＝**97.20%**（分母含 desync 復原 +457）。
表單覆蓋：125 表單、2,167 控制項、生成控制項名 0。
4alaunch/COLORMW/3SHUFF 100% 已核：statements
84/67/232、reasons 空（名稱層不在 restored 口徑，明標）。

## 2. 系統性錯誤分類（修前 reasons）

- **desync 2**：全 CDPROW，兩段截斷（seg5_Proc3
  0x363A operand 誤計 2、seg6_Proc10 0x689F operand
  誤計 0），修後 desync 0、敘述 +457。parse_error 0。
- **unknown 111**（VB3 110／VB2 1）：CDPROW 96
  （0x6C6C×21、0x7428×15、0x6D9B×12、0x0EBC×11、
  0x6D7F×10、0x6C52×9、0x4832×6、0x2DE6×4 等）、
  DIVSLOTS 8、Z-SHARE 3、PDH2JD 2、TELEPATH 1、
  invoice 1。修後 unknown **111→2**（TELEPATH/Z-SHARE
  各 0x0000 operand 誤讀 1）；desync 復原區新 unknown
  （0x53D1/0x694F/0x7428 增至 19）一併定案。
- **family 10**（VB2）不變，本批無新 operand 誤讀族。
- **既有長尾（本輪未修，非新系統性錯誤）**：
  call_indirect_unresolved 155→21（多為 desync 截斷
  連帶）、expr_operand_lost 92→94、bare_residual 25、
  VARIANT_COERCE_GUESS 36、DESC_OP_GUESS 19、
  DISPATCH_74_GUESS 13、VB1 未 restored 1,021
  （80.61%）。皆 A 路／Tier B 範疇，本路不以推定灌分。

## 3. 修法（handler 證據，副本驗證）

證據：VBRUN200/300 handler segment 靜態反組譯
（`probe_windows.py`、`probe_windows*.log`、
`handler_vb3_dis.txt`，objdump i8086）、盲測敘述上下文
（`probe_ctx*.log`、`probe_unknown*.log`、`probe_desync.py`、
`probe_363a.py`）。

1. **VB3 0x363A DESC_REF_REGISTER＋override 4**：kind
   6C00，lods->[E3A]、模組 seg->[E3C]、lods->[E38]
   登記 desc far 參照，堆疊無效果 identity；模擬 operand
   誤計 2 使次字 0x0379 誤讀 token、seg5_Proc3 截斷。
   語境 While Not EOF 內 ASSIGN_REF_MODE4 前。
2. **VB3 0x689F ARG_FRAME_CALL_D＋override 4**：kind
   6C00，pop ss:[272]、cx=8、dx=68DD jmp 684B 引數框
   （6877/6881/6895 ARG_FRAME_CALL_B 同族 override 4）；
   模擬 operand 誤計 0 使 seg6_Proc10 截斷。兩修
   CDPROW desync 2→0、敘述 4,329→4,786。
3. **VB3 0x6C52/0x6C6C LOAD_FIELD_DOUBLE/VARIANT**：
   kind 11 10/11 00 入口（WORD 11 04、SINGLE 11 0C、
   CURRENCY 11 14 同族），lods desc、pop base、
   fldl [bx]／mov tag jmp cs:[2AFF+2tag] Variant 分派
   載入；通用 LOAD_FIELD_ 渲染（Variant 寬度 3）。
   CDPROW unknown 13+21（復原區含）。
4. **VB3 0x6D7F/0x6D9B STORE_FIELD_DOUBLE/VARIANT**：
   kind 12 10/12 00，fstpl [bx]／jmp 2E2F Variant 存入
   （PUSH_TYPE_8008 後欄位存字串）；通用 STORE_FIELD_
   渲染。CDPROW unknown 15+13。
5. **VB3 0x2DE6 STORE_DESC_RECORD**：kind 0C 00，
   lods desc、di=[desc]、bx=[desc-2]、push seg
   jmp 6DBC 記錄複製（2FB1 STORE_LOCAL_RECORD 同尾）；
   通用 STORE_ 渲染 `desc = val`。CDPROW +5。
6. **VB3 0x4832 ISNULL_FN／0x483A VARTYPE_FN**：kind
   2F 01/31 01，call 4862（ax=tag、依型別清堆疊、
   tag 表 480F）後 dec/cmp1/sbb 得 tag==1 布林
   （IsNull）／push ax=tag（VarType）；4841
   VARIANT_BOOL kind 30 01 同族。CDPROW +6。
7. **VB3 0x41E0 PUSH_VARIANT_NULL**：push 0,push 0,
   push 1（tag1 Null），語境欄位 Variant 存入 Null；
   渲染 push `Null` 寬度 3。CDPROW +2。
8. **VB3 0x115F STR_CURRENCY_FN／0x53D1 DIR_FN**：
   dispatch stub 本體入口（115D kind AB1C mov ax,6A
   call 793F id byte 48=id73，同 1162；53CC mov
   ax,14B call 793F id byte 55=id86 Dir$）。
9. **VB3 0x694F ARG_FRAME_CLEANUP_C**：kind 6B00
   call 6B35 引數框清理（6942 CLEANUP_B 同族），
   ARG_FRAME_ identity。
10. **VB3 0x6F79 LOCAL_RECORD_CLEANUP**：kind 6C00
    lods [bp 偏移,desc]，call 6F0B 走 desc 表釋放
    字串/物件欄位（lcall Release 迴圈），語境恆程序尾
    PROC_CLEANUP 前；identity。CDPROW +2。
11. **VB3 0x3B36 LONG_GE_CMP／0x3B2A LONG_LE_CMP**：
    kind 2C00/2B00 mov ax,DE/E2 call 3B00 Long 比較
    jae／ja 反形（LT 3B1E、GT 3B42、EQ 3B51、NE
    3B61 同族，binop 表已有 >=/<=）。DIVSLOTS +4。
12. **VB3 0x19FB RND_FN_ARG**：sub sp,4、fstps 單精度
    引數暫存、call 792B Rnd helper（19F5 RND_FN
    無引數形同 helper）；渲染 `Rnd(arg)`。Z-SHARE +1。
13. **VB3 0x72C3 LOAD_ARRAY_ELEM_ADDR_C／0x72D0
    STORE_ARRAY_ELEM_VARIANT_C／0x72EE
    STORE_ARRAY_ELEM_DWORD_C**：kind 13 00/14 00/14 08
    call 7135（lods [dim,desc]、邊界檢查、元素位址），
    load push ds:bx far 位址、store jmp 2E2F／pop
    dword（72DB STORE_DESC_WORD_C kind 14 04 同族）；
    渲染彈 base+索引。Z-SHARE +1。
14. **VB3 0x76A8 PUSH_IMM16_C**：kind 6B00 lods 後
    jmp 79F4 push ax（記錄複製大小字）。
15. **Tier B guess（明標不計 restored）**：0x7428
    DISPATCH_33_GUESS（call 7958 id byte 20=id33，
    語境恆 LOAD_ERR 後，unknown 19→explicit）、
    0x0EBC DISPATCH_69_GUESS（call 793F id byte
    44=id69，0EB9 入口已 guess，unknown 11→explicit）、
    0x76AF RECORD_COPY_GUESS（kind 89 00 pop
    cx/di/es、pop si/ds、rep movsw 記錄複製尾）、
    0x74E1 VARIANT_TABLE_OP_GUESS（mov di,74F6、pop
    tag、jmp cs:[74CD+2tag] Variant 運算表分派，
    運算身分未定案；DIVSLOTS/PDH2JD 各 2）。
16. **VB2 0x22EE GRAPHICS_COORD_10_G**：kind 61 00
    mov di,10 call 2244 座標對槽（22CD/22DA E/F
    同族），加入 _VB23_GRAPHICS_COORD。invoice +1。

## 4. quant 腳本（整合後跑）

`quant_v29.py <decoder_path> <out.json>`：v28
`quant_v28.py` plan269＋本路 `sources.json` 21 支
＝290 支，Pool(4) 平行，agg 含 all185/all206/all227/
all248/all269/all290、blind25/26/27/28/29、各版別、
main31 與歷輪盲測組，每支含 restored/desync/forms/
controls/parse_error/reasons。plan 已驗證 290 支
（VB1 96／VB2 95／VB3 99，未跑全語料，待整合本體）。

## 5. 交付物與測試

- `vb_decoder_v29_e.patch`（173 行）＋`vb1_decoder.py`
  副本＋`apply_patch.py`（基線重跑逐位相同）＋
  `apply_edits.py`（錨點編輯腳本，可重現副本）。
- `sources.json`（21 支來源/zip/exe bytes+SHA-256/NE
  import、排除 612 項）、`existing_inventory.json`
  （2,212 hash/976 ID/630 已用 628）、
  `blind_before/after.json`＋`.log`、`candidates_*.json`、
  `search_*.json`、`fetch*.log`、`probe_*.py/.log`、
  `handler_vb3_dis.txt`、`quant_v29.py`、
  `measure_blind.py`、`make_sources.py`、`inventory.py`、
  `search_sources.py`、`search_pools.py`、
  `fetch_candidates.py`。
- 回歸：`test_decoder.py`（副本、路徑調整）**254 PASS、
  ALL PASS**（`test_decoder.log`，與 v28 同數）。GUI
  未改；整合時 GUI 若有共用 token 表須同步本路 VB3
  25 token 與 VB2 1 token 語意及渲染分支
  （PUSH_VARIANT_NULL、RND_FN_ARG、ISNULL_FN、
  LOAD/STORE_ARRAY_ELEM_*_C、PUSH_IMM16_C、
  RECORD_COPY/VARIANT_TABLE_OP guess 堆疊模型、
  identity 前綴 LOCAL_RECORD_CLEANUP/DESC_REF_REGISTER、
  GRAPHICS_COORD_10_G 座標集合）。

## 6. 未解

1. unknown 殘 2：TELEPATH/Z-SHARE 各 0x0000×1
   （ARG_FRAME_CALL_C 後 operand 誤讀），待 A 路證據。
2. Tier B guess 身分未定案：dispatch id33（LOAD_ERR
   後，疑 Variant 轉換）、id69（欄位 word 後 RTrim$
   前）、RECORD_COPY（LSet 形）、VARIANT_TABLE_OP
   （74E1，疑 Variant 除法/Mod）；spurious_literal 2
   （CDPROW 復原區新出現）；family 10（VB2）未動；
   VB1 80.61% reasons 口徑未記錄，根因未分。
3. 全語料 290 支量化待整合後以 `quant_v29.py` 跑；
   本路修法對既有 269 支的影響未量（新 token 語意
   與 operand override 可能使舊 VB3 樣本 desync/unknown
   下降，整合 quant 須對照）。
4. 來源池：win3_* 未用 unique 約 313（本輪試取 499 ID
   後）、festival 未用 0、VBRUN*_ZIP 單品池已枯竭；
   後續盲測可續用 win3 剩餘 offset（1/3/5/10/12）。
