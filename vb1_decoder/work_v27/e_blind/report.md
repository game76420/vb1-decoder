# VB 解碼器第二十七輪 E 路：新盲測／回歸量化

日期：2026-12-30。工作目錄 `work_v27/e_blind/`，只改副本
`vb1_decoder.py`（SHA-256 `f6da025a…3aaa`），根目錄 v26 本體
未改（SHA-256 `3bd6c43b…b3e46`，與 `backup_v26_decoder.py`
相同）。修法以 `vb_decoder_v27_e.patch`（56 行，
`apply_patch.py` 套回 v26 基線逐位相同已驗 PATCH_REPRO_OK）
交付。樣本/runtime 只靜態分析、絕不執行、不打包、不上傳
公開包；來源全登記 `sources.json`。

## 結論先行

1. **新盲測 21 支**（VB1 7／VB2 7／VB3 7，exe SHA-256 不在
   既有 1,529 hash 盤點內、exe basename 不在既有語料、
   archive ID 不在歷輪已用 255 ID 內）：v26 本體 restored
   **20,457/22,310＝91.69%**、**desync 0**、表單 119、
   控制項 1,959、parse_error 0。
2. **缺口已修**：VB3 Currency 欄位 load/store（0x6C10/
   0x6D3B）、STORE_DESC_DOUBLE 本體入口（0x2F1B/0x2F1E）、
   STR_CURRENCY_FN（0x763F id49）、MID_ASSIGN_STMT 本體
   入口（0x773A）、FILE_INPUT_VAR_B 本體入口（0x36BC）、
   FILE_INPUT_VAR_C（0x369E id124，含渲染分支）、
   RUNTIME_STMT_AL6D_GUESS（0x6039，Tier B 明標）。
   修後 **20,526/22,310＝92.00%**（+69）、desync **0**、
   parse_error **0**、unknown **135→51**。
   BMASTER1 97.00→**99.94%**、WINSTIME 93.82→**96.73%**、
   RUMMY500 96.55→96.63%。
3. **quant 腳本已備**：`quant_v27.py <decoder> <out.json>`
   跑 185＋v25 盲 21＋v26 盲 21＋新 21＝**248 支**
   （plan 已驗 248，VB1 82／VB2 81／VB3 85），agg 含
   all185/all206/all227/all248/blind25/blind26/blind27
   及各版別與歷輪組，供整合後同口徑對照（v26 全 227 支
   93.46%）。本路未跑全語料（整合後跑）。

## 1. 新盲測選樣與量化

選樣：630 合輯已枯竭（v26），改用 archive.org 新池：
`win3_*`（未用 1,564，sorted 每 13 取 1、offset 0 與 6
兩批）＋`win31_festival_*`（未用 146，每 3 取 1）＋
VBRUN300 未用 `*_ZIP` 單品全取 14，共試取 300 個候選
（`candidates_0/6.json`、`fetch*.log`）。NE import 驗版本
（VBRUN100/200/300），來源 URL／archive id／zip 與 exe
bytes+SHA-256 全登記 `sources.json`（含排除 396 項：
non-VB 343、hash 已在語料 37、basename 已見 7、
installer 5、批內重複 3、exe>2MB 1）。選樣規則量測前
定案（`make_sources.py`）：fresh hash、basename 未見、
distinct zip+basename 取最大 exe、非 installer、
exe≤2MB、每版依 exe bytes 排序等距取 7 支。

| 樣本 | 版 | v26 restored | 修後 restored | desync | 表單/控制項 | parse_err | 來源 |
|---|---|---|---|---|---|---|---|
| EXDEC | VB1 | 234/265 88.30% | 同 | 0→0 | 3/13 | 0→0 | win3_EXECD |
| FINDIT | VB1 | 184/220 83.64% | 同 | 0→0 | 1/91 | 0→0 | win3_FINDIT |
| que | VB1 | 272/365 74.52% | 同 | 0→0 | 4/41 | 0→0 | win3_que |
| BRAKTHRU | VB1 | 190/241 78.84% | 同 | 0→0 | 2/27 | 0→0 | win3_BRAKTHRU |
| stampwin | VB1 | 4906/5962 82.29% | 同 | 0→0 | 10/122 | 0→0 | win3_stampbas |
| REDDOG | VB1 | 219/254 86.22% | 同 | 0→0 | 1/45 | 0→0 | win3_REDDOG |
| ZONEONE | VB1 | 618/750 82.40% | 同 | 0→0 | 18/142 | 0→0 | win3_ZONEONE |
| EMOTICON | VB2 | 74/74 100.0% | 同 | 0→0 | 1/11 | 0→0 | win3_emoticn |
| 4acalc | VB2 | 175/178 98.31% | 同 | 0→0 | 1/121 | 0→0 | win3_4acalc |
| DPROTECT | VB2 | 348/354 98.31% | 同 | 0→0 | 6/31 | 0→0 | win3_dpro3win |
| VOCAB | VB2 | 286/297 96.30% | 同 | 0→0 | 3/25 | 0→0 | win3_vocabb2c |
| SCANBASE | VB2 | 589/593 99.33% | 同 | 0→0 | 7/279 | 0→0 | win3_scbase30 |
| STICKEM | VB2 | 1705/1738 98.10% | 同 | 0→0 | 6/85 | 0→0 | win3_stickm10 |
| LOTTOPC | VB2 | 1266/1274 99.37% | 同 | 0→0 | 13/182 | 0→0 | win3_lottop |
| BIMPZIP | VB3 | 75/80 93.75% | 同 | 0→0 | 1/8 | 0→0 | BIMPZIP2_ZIP |
| RECALL | VB3 | 275/287 95.82% | 同 | 0→0 | 2/28 | 0→0 | TXTREC11_ZIP |
| WINSTIME | VB3 | 516/550 93.82% | 532/550 96.73% | 0→0 | 3/65 | 0→0 | win31_festival_WSTIM51B |
| TAMAGO | VB3 | 498/521 95.59% | 同 | 0→0 | 9/88 | 0→0 | win3_tamagotchi |
| BMASTER1 | VB3 | 1583/1632 97.00% | 1631/1632 99.94% | 0→0 | 8/211 | 0→0 | win3_bmaster1 |
| RUMMY500 | VB3 | 5594/5794 96.55% | 5599/5794 96.63% | 0→0 | 17/310 | 0→0 | win31_festival_RUMMY500 |
| PDHPRO | VB3 | 850/881 96.48% | 同 | 0→0 | 3/34 | 0→0 | win3_PDHunt |
| **合計 21** | | **20,457/22,310＝91.69%** | **20,526/22,310＝92.00%** | **0→0** | **119/1,959** | **0→0** | |

分版修前→修後：VB1 6,623/8,057＝82.20%（不變，VB1
reasons 口徑未記錄）、VB2 4,443/4,508＝98.56%（不變）、
VB3 9,391/9,745＝96.37%→9,460/9,745＝**97.08%**。
表單覆蓋：119 表單、1,959 控制項、生成控制項名 0；
parse_error 修前後皆 0（本批無新 VBX 類別缺口）。
EMOTICON 100% 已核：statements 74、reasons 空（小樣本，
名稱層不在 restored 口徑，明標）。

## 2. 系統性錯誤分類（修前 reasons）

- **desync 0、parse_error 0**：本批無段截斷、無表單串流
  缺口（v26 的 operand/VBX 型缺口未再現）。
- **unknown 135**（全 VB3）：BMASTER1 54（0x6C10×26、
  0x6D3B×12、0x773A×8、0x763F×5、0x36BC×3，皆 handler
  乾淨入口未入表）、WINSTIME 26（0x2F1E×21＋殘 5）、
  RUMMY500 25（operand 誤讀 0x1FD/0x13D×11、0x369E×5、
  0x6039×4、token 1×4、0x41E0×1）、TAMAGO 19
  （LODS/VARIANT guess 後 operand 誤讀）、PDHPRO 6、
  BIMPZIP 5（token 0）。修後 unknown **135→51**。
- **既有長尾（本輪未修，非新系統性錯誤）**：
  underflow:call_arg 64＋underflow:store 52＋
  expr_operand_lost 54（RUMMY500 為主）、
  bare_residual_unconsumed 40、VARIANT_OP_GUESS 30、
  LODS_OP_GUESS 22、RUNTIME_STMT_AL6C_GUESS 21、
  family 18（VB2）、PRINT_MODE_GUESS 16、
  ON_ERROR_GUESS 14、VB1 未 restored 1,434（82.20%，
  stampwin 單支佔分母 74%）。皆 A 路／Tier B 範疇，
  本路不以推定灌分。

## 3. 修法（handler 證據，副本驗證）

證據：VBRUN300 handler segment 靜態反組譯
（`probe_handler.py`、`probe_handler.log`、
`probe_handler2.log`，objdump i8086）、盲測敘述上下文
（`probe_ctx.py`、`probe_unknown.py`）。

1. **0x6C10/0x6D3B LOAD/STORE_FIELD_CURRENCY**：field
   族 kind 入口 11 14/12 14（WORD 11 04/12 04、DWORD
   12 08、SINGLE 11 0c/12 0c 同族），lods operand 後
   pop base、push/pop [bx+6..0] 共 8B；BMASTER1 語境
   證實 Currency（CURRENCY_FROM_INT 後 store、
   CURRENCY_LT/NE_CMP 與 PUSH_TYPE_8006 前 load）。
   既有 LOAD_FIELD_ 渲染分支直接適用（width 2）。
2. **0x2F1B/0x2F1E STORE_DESC_DOUBLE**：2F0A/2F0D
   STORE_DESC_SINGLE（fstps [desc]）同形 kind 入口＋
   本體，fstpl [desc]；WINSTIME 皆 BOS PUSH_SINGLE_0
   後（Double 變數歸零）。渲染分支既有。
3. **0x763F STR_CURRENCY_FN**：dispatch stub call 793F
   id byte 0x30（id49，STR_FN id45／STR_LONG id46／
   STR_DOUBLE id47 同族）；BMASTER1 皆 Currency load
   後、STR_CONCAT 前。渲染 STR_FN 族既含此名。
4. **0x773A MID_ASSIGN_STMT 本體入口**：7737 mov ax,8b
   後 pop ax，773A 直接 pop ax（7731 xor ax 省略長度
   變體同尾 773b）；同 mnemonic 共用渲染。
5. **0x36BC FILE_INPUT_VAR_B 本體入口**：36B6 prefix
   33c0 50 b88200 後 call 7958 id byte 7e（id127）。
6. **0x369E FILE_INPUT_VAR_C**：dispatch stub stride6，
   id byte 7b（id124，3698 FILE_INPUT_VAR id123 同族）；
   RUMMY500 Input # 變數列中。渲染分支補入同
   FILE_INPUT_VAR 堆疊效果（pop target）。
7. **0x6039 RUNTIME_STMT_AL6D_GUESS**：al 分派 stub
   （6032 al6c／603f al87／6045 al75 同族），Tier B
   明標不計 restored，僅消 unknown 分類。

## 4. quant 腳本（整合後跑）

`quant_v27.py <decoder_path> <out.json>`：以
`work_v24/collect185.py:plan166()`（實 185 支）＋v25
`sources.json` 21 支＋v26 `sources.json` 21 支＋本路
`sources.json` 21 支＝248 支，Pool(4) 平行，agg 含
all185/all206/all227/all248、blind25/blind26/blind27、
各版別、main31 與歷輪盲測組，每支含
restored/desync/forms/controls/parse_error/reasons。
plan 已驗證 248 支（未跑全語料，待整合本體）。

## 5. 交付物與測試

- `vb_decoder_v27_e.patch`（56 行）＋`vb1_decoder.py`
  副本＋`apply_patch.py`（基線重跑逐位相同）＋
  `apply_edits.py`（錨點編輯腳本，可重現副本）。
- `sources.json`（21 支來源/zip/exe bytes+SHA-256/NE
  import、排除 396 項）、`existing_inventory.json`
  （1,529 hash/255 ID/630 已用 628）、
  `blind_before/after.json`＋`.log`、`candidates_*.json`、
  `search_*.json`、`fetch*.log`、`probe_*.py/.log`、
  `quant_v27.py`、`measure_blind.py`、`make_sources.py`、
  `inventory.py`、`search_sources.py`、`search_pools.py`、
  `fetch_candidates.py`。
- 回歸：`test_decoder.py`（副本、路徑調整）**254 PASS、
  ALL PASS**（`test_decoder.log`，與 v26 同數）。GUI
  未改；整合時 GUI 若有共用 token 表須同步本路 9 個
  VB3 token 語意（0x6C10/0x6D3B/0x2F1B/0x2F1E/0x763F/
  0x773A/0x36BC/0x369E/0x6039）與 FILE_INPUT_VAR_C
  渲染分支。

## 6. 未解

1. unknown 殘 51：TAMAGO LODS/VARIANT guess 後 operand
   誤讀 19、RUMMY500 LOAD_GLOBAL_WORD 後 operand 誤讀
   （0x1FD/0x13D）11＋token 1×4、BIMPZIP token 0×5、
   WINSTIME 殘 5（0x73D7/0x76A8/0x76AF/0x539F/0x53A6，
   handler 中段非乾淨入口）、PDHPRO 6，皆待 A 路證據。
2. underflow/expr_operand_lost/bare_residual 等既有
   長尾未動；VB1 82.20%（stampwin 大樣本）reasons
   口徑未記錄，根因未分。
3. 全語料 248 支量化待整合後以 `quant_v27.py` 跑；
   本路修法對既有 227 支的影響未量（新 token 語意
   可能使舊 VB3 樣本 unknown 下降，整合 quant 須對照）。
4. 來源池：win3_* 未用仍約 1,300、festival 未用約 97、
   VBRUN300 `*_ZIP` 單品池已枯竭（14 全試取）；
   後續盲測可續用 win3/festival 不同 offset。
