# VB 解碼器第三十一輪 E 路：新盲測／回歸量化

日期：2026-12-30。工作目錄 `work_v31/e_blind/`，只改副本
`vb1_decoder.py`（SHA-256 `2b06e704…e2ac`），根目錄 v30 本體
未改（SHA-256 `99d49e21…7fa`，與 `backup_v30_decoder.py`
相同）。修法以 `patch_decoder.diff`（124 行，相對
backup_v30，`apply_patch.py` 套回基線逐位相同已驗
PATCH_REPRO_OK；`apply_edits.py` 錨點編輯亦可重現副本）
交付。樣本/runtime 只靜態分析、絕不執行、不打包、不上傳
公開包；來源全登記 `sources.json`。競品只學公開宣稱，未拆
核心、未找破解（VBDIS/runtime 包排除規則同 v30）。

## 結論先行

1. **新盲測 21 支**（VB1 7／VB2 7／VB3 7，exe SHA-256 不在
   既有 3,406 hash 盤點內、exe basename 不在既有語料、
   archive ID 不在歷輪已用 2,302 ID 內）：v30 本體 restored
   **27,491/30,579＝89.90%**、**desync 0**、表單 152、
   控制項 2,245、parse_error 3、unknown 92、family 28。
   VB1 占比高（17,655/30,579 敘述）拉低總率，分版
   VB1 84.26%／VB2 98.19%／VB3 97.22%。
2. **缺口已修**：VB3 具名屬性設定 SET_PROP_NAME_B
   （0x4D29，PLANNER "vcpText" 等 20 處）、Time()
   （0x5291 push 0 與 DATE_FN push 1 同 dispatch 本體，
   Format$ "h:mm" 語境 8 處）、陣列元素位址/String 元素
   local 形（0x04E3/0x0546）、EXPR_MARK_OP_B 三 operand
   word（0x499E）、LOAD_DESC_C kind 鏈入口
   （0x2CB2/2CB5/2CBB）、InputBox xpos/ypos 形
   （0x52C7）、Select 值清理（0x0D9B）、純 NEXT
   identity（0x3770）、Long Not（0x3AA0）、desc Single
   store（0x30FC）、0x0638 誤標 LOAD 更正 STORE
   （kind 0F00）；VB2 Hex$（0x67B2/67BA dispatch id184，
   HEXVIEW "000000"&Right$(Hex$(x),6) 語境 15 處）、
   Abs(Long)（0x3902）、Integer And（0x3878）、Variant
   分派表（0x106F）、Variant 元素 load/store local 形
   （0x05E6/0x0638）、Erl（0x19CF）、String$ Variant
   引數形（0x693A）、純 NEXT identity（0x38A1/0x0E6F）。
   修後 **27,595/30,579＝90.24%**（restored +104）、
   desync **0**、unknown **92→0**、family **28→0**。
   PLANNER 97.48→98.97%、HEXVIEW 97.51→99.73%、
   ENCRYP 99.38→99.85%、BASCODE 97.56→98.13%、
   ZBWIN 98.07→98.28%、BIGNUM 94.36→94.49%。
3. **quant 腳本已備**：`quant_v31.py <decoder> <out.json>`
   跑 311＋新 21＝**332 支**（plan 已驗 332，VB1 110／
   VB2 109／VB3 113），agg 含 all185/all206/all227/
   all248/all269/all290/all311/all332、blind25–31 及
   各版別與歷輪組，供整合後同口徑對照。本路未跑全語料
   （整合後跑；注意 all269_VB 原 v30 腳本漏排 v30blind，
   本版已修正排除口徑）。

## 1. 新盲測選樣與量化

選樣：archive.org `*_ZIP AND title:(windows)` 1992–1994
池 stride 1/2 兩批（v30 報告 §6.4 餘池，252 支）＋
`MEDLEY_SEC*` 未用全取（138 支）＋同池 1990–1991
（71 支，fresh VB 命中 0）＋1995–1996 stride 0 首批
（112 支），共試取 573 筆候選紀錄（`candidates_*.json`
5 檔、`fetch_*.log`；另搜 VBRUN100/300 全文與
description 池，未用多為雜誌 CD 合輯，本輪未取，
`search_*.json`）。NE import 驗版本（VBRUN100/200/300），
來源 URL／archive id／zip 與 exe bytes+SHA-256 全登記
`sources.json`（含排除 669 項：non-VB 613、basename
已見 23、hash 已在語料 21、installer 10、批次重複 2）。
選樣規則量測前定案（`make_sources.py`）：fresh hash、
basename 未見、distinct zip+basename 取最大 exe、
非 installer、競品工具與 runtime 包排除、exe≤2MB、
每版依 exe bytes 排序等距取 7 支（pool distinct
VB1 19／VB2 17／VB3 15）。

| 樣本 | 版 | v30 restored | 修後 restored | desync | 表單/控制項 | parse_err | 來源 |
|---|---|---|---|---|---|---|---|
| EXAMPLEB | VB1 | 235/295 79.66% | 同 | 0→0 | 1/7 | 0→0 | QUASRSQL_ZIP |
| FEERATE | VB1 | 181/217 83.41% | 同 | 0→0 | 1/16 | 0→0 | MEDLEY_SEC60013 |
| AREACODE | VB1 | 777/1010 76.93% | 同 | 0→0 | 4/46 | 1→1 | MEDLEY_SEC60004 |
| DFREEWS | VB1 | 418/537 77.84% | 同 | 0→0 | 3/55 | 0→0 | MEDLEY_SEC40021 |
| BULMAK | VB1 | 2782/3311 84.02% | 同 | 0→0 | 6/102 | 1→1 | MEDLEY_SEC20050 |
| Inter | VB1 | 5978/7050 84.79% | 同 | 0→0 | 28/357 | 0→0 | INT410_ZIP |
| SSBATLS | VB1 | 4505/5235 86.06% | 同 | 0→0 | 13/277 | 1→1 | SSBATLS_ZIP |
| RPMGAUGE | VB2 | 34/34 100.0% | 同 | 0→0 | 1/14 | 0→0 | RGAUGE10_ZIP |
| VB_GS2 | VB2 | 335/336 99.7% | 同 | 0→0 | 1/41 | 0→0 | GSWNGUI2_ZIP |
| CDLABEL | VB2 | 434/434 100.0% | 同 | 0→0 | 4/27 | 0→0 | CDLAB100_ZIP |
| DFALLW | VB2 | 229/244 93.85% | 同 | 0→0 | 1/17 | 0→0 | MEDLEY_SEC40020 |
| HEXVIEW | VB2 | 1095/1123 97.51% | 1120/1123 99.73% | 0→0 | 9/128 | 0→0 | MEDLEY_SEC80010 |
| ZBWIN | VB2 | 1829/1865 98.07% | 1833/1865 98.28% | 0→0 | 15/114 | 0→0 | ZBWIN110_ZIP |
| COOK | VB2 | 1152/1166 98.8% | 同 | 0→0 | 8/202 | 0→0 | MEDLEY_SEC30087 |
| FSTEST | VB3 | 197/197 100.0% | 同 | 0→0 | 2/55 | 0→0 | FSSOCK13_ZIP |
| BKUPMNDR | VB3 | 230/231 99.57% | 同 | 0→0 | 2/21 | 0→0 | BKUPMNDR_ZIP |
| ENCRYP | VB3 | 643/647 99.38% | 646/647 99.85% | 0→0 | 1/39 | 0→0 | MEDLEY_SEC50014 |
| BASCODE | VB3 | 679/696 97.56% | 683/696 98.13% | 0→0 | 6/106 | 0→0 | BASCDE12_ZIP |
| BIGNUM | VB3 | 1354/1435 94.36% | 1356/1435 94.49% | 0→0 | 2/78 | 0→0 | MEDLEY_SEC20018 |
| PLANNER | VB3 | 4338/4450 97.48% | 4404/4450 98.97% | 0→0 | 16/301 | 0→0 | 3DVCP22_ZIP |
| HERBS | VB3 | 66/66 100.0% | 同 | 0→0 | 28/242 | 0→0 | WINHERB_ZIP |
| **合計 21** | | **27,491/30,579＝89.90%** | **27,595/30,579＝90.24%** | **0→0** | **152/2,245** | **3→3** | |

分版修前→修後：VB1 14,876/17,655＝84.26%（不變，VB1
reasons 口徑未記錄、comment_only 2,744）、VB2
5,108/5,202＝98.19%→5,137/5,202＝**98.75%**、VB3
7,507/7,722＝97.22%→7,582/7,722＝**98.19%**。表單覆蓋：
152 表單、2,245 控制項。HERBS exe 710,606 B 但僅
66 敘述（28 表單多為資源/控制項），樣本本身敘述極少
明標；RPMGAUGE/CDLABEL/FSTEST 100% 已核 reasons 空。

樣本存放：`work_v31/e_blind/samples/<archive_id 正規化>/`
（zip 原檔＋`extracted/` 解出檔，573 目錄約 453MB，含
未選候選；比照 v30 慣例不放主目錄根層、不打包不上傳）。
選中 21 支 exe 路徑見 `sources.json` 的 `exe_path`。

## 2. 系統性錯誤分類（修前 reasons）

- **desync 0、parse_error 3**（AREACODE/BULMAK/SSBATLS
  VB1 各 1，本輪未動）。
- **unknown 92**（VB3 91／VB2 1）：PLANNER 82
  （0x4D29×20、0x499E×16、0x04E3×16、0x0546×16、
  0x5291×8、0x2CBB×6）、BASCODE 4（0x3770×3、
  0x3AA0×1）、ENCRYP 3（0x52C7×2、0x0D9B×1）、
  BIGNUM 2（0x30FC×2）、ZBWIN 1（VB2 0x693A）。
  修後 unknown **92→0**。
- **family 28**（VB2）：HEXVIEW 25（0x67BA×14、
  0x38A1×3、0x0E6F×3、0x3902×2、0x67B2/0x106F/
  0x3878 各 1）、ZBWIN 3（0x0638/0x05E6/0x19CF）。
  修後 family **28→0**。
- **誤標 store 為 load（非 unknown）**：VB3/VB2 0x0638
  kind 0F00 陣列 Variant store，VB3 原標
  LOAD_ARRAY_ELEM_VARIANT（v20 尾形推定），ZBWIN 語境
  （value+index 後 BOS）證實 store；VB3 同址一併更正，
  舊語料影響待整合 quant 逐支對照無退步。
- **既有長尾（本輪未修，非新系統性錯誤）**：
  call_indirect_unresolved 20、spurious_literal 15、
  underflow:array_idx 13、bare_residual_unconsumed 10、
  bare_array_fragment 8（reasons 口徑；BIGNUM partial
  79 主體為 ReDim 形 bare fragment
  `LOAD_OBJ_FLAG/PUSH bound/EXPR_MARK_OP/
  LOAD_ARRAY_ELEM_ADDR_B[2,desc]/MARK_ARRAY_DEREF`
  渲染 var(current_flag,bound)，屬 A 路已知長尾，
  本路不以推定灌分）、bare_var_ident 7、
  VARIANT_TABLE_OP_GUESS 6、VB1 未 restored 2,779
  （84.26%）。

## 3. 修法（handler 證據，副本驗證）

證據：VBRUN200/300 handler segment 靜態反組譯
（`probe_windows.py`、`probe_windows*.log`，objdump
i8086）、盲測敘述上下文與 pseudo
（`probe_ctx*.log`、`probe_pseudo*.log`、
`probe_unknown1.log`、`probe_family.log`）。

1. **VB3 0x4D29 SET_PROP_NAME_B**：lods dim/desc、
   resolve 物件、call 4EF4 建引數框、4C1F ax=0C
   SET_PROP dispatch（同 SET_PROP_DESC kind 0x12
   dispatch 0x0C）；堆疊 [value, name_string]，渲染
   `desc.name = value`（PLANNER var_seg6_0010.vcpText
   等 20 處，unknown 最大宗）。
2. **VB3 0x5291 TIME_FN**：push 0 後 jmp 528B，與
   DATE_FN 0x5289 push 1 同 dispatch 本體（data
   4A4201）；語境恆 Format$(Time(), "h:mm…")。渲染
   比照 DATE_FN push Time() 寬 3。
3. **VB3 0x04E3 LOAD_ARRAY_ELEM_ADDR_B／0x0546
   LOAD_ARRAY_STRING**：operand=[dim,desc] local 形
   （lods dim/desc、add bx,bp、jmp 04C9 push dx/bx
   元素位址／jmp 052C dispatch 字串 load），同 VB2
   同址既有定案、handler 位元組同形。
4. **VB3 0x499E EXPR_MARK_OP_B**（inc si 跳 3 operand
   word identity，ReDim 形中段）；**0x2CB2/2CB5/2CBB
   LOAD_DESC_C**（kind 0B10/0B1C/0B04 鏈入口收斂
   2CC4 push desc 兩 word 本體）；**0x52C7
   INPUTBOX_FN_XY**（xor ax push 0 入 52DD InputBox
   本體，短形 52D8 push -1×3；堆疊回傳槽/default/
   prompt/title/xpos/ypos）；**0x0D9B
   MARK_ARRAY_CLEANUP_C**（add sp,4×2 Select 值清理，
   同 VB2 同址定案）；**0x3770 MARK_NEXT_B**（純 NEXT
   kind 鏈尾 identity）；**0x3AA0 NOT_LONG**（not 堆疊
   頂兩 word，Currency And Not(mask) 語境）；
   **0x30FC STORE_DESC_SINGLE**（fstps [desc far ptr]）；
   **0x0638 STORE_ARRAY_ELEM_VARIANT_B** 更正誤標。
5. **VB2 0x67B2/0x67BA HEX_FN**：dispatch id184
   （mov ax,0B8 call 6BEE），語境 "000000"&
   Right$(Hex$(x),6) 與 "00"&Right$(Hex$(Asc(c)),2)
   證實；渲染 Hex$(arg) 寬 2。
6. **VB2 0x3902 ABS_LONG**（pop ax/dx、jns/neg 形，
   Abs(local long) 語境）；**0x3878 AND_INT**（pop ax
   and [sp]）；**0x106F VARIANT_DISPATCH**（mov
   di,101B jmp cs 型別表，同 1062）；**0x05E6
   LOAD_ARRAY_ELEM_VARIANT／0x0638
   STORE_ARRAY_ELEM_VARIANT_B**（kind 0E00/0F00 local
   形，operand=[dim,desc]）；**0x19CF LOAD_ERL**
   （push 0+push [DF2] Long，同 VB3 19E9 形，Err
   槽 DF0 鄰接）；**0x693A STRING_FN_VARIANT**（pop
   tag 檢查 ≤7 後 dispatch，STRING_FN_CODE/STR 入口
   前，String$(145, Chr$(11)) 語境）；**0x38A1/0x0E6F
   MARK_NEXT_B/C**（純 NEXT identity）。

## 4. quant 腳本（整合後跑）

`quant_v31.py <decoder_path> <out.json>`：v30 quant
plan311＋本路 `sources.json` 21 支＝332 支，Pool(4)
平行，agg 含 all185/all206/all227/all248/all269/
all290/all311/all332、blind25–31、各版別、main31 與
歷輪盲測組，每支含 restored/desync/forms/controls/
parse_error/reasons。plan 已驗證 332 支（VB1 110／
VB2 109／VB3 113，未跑全語料，待整合本體）。

## 5. 交付物與測試

- `patch_decoder.diff`（124 行）＋`vb1_decoder.py` 副本
  ＋`apply_patch.py`（基線重跑逐位相同）＋
  `apply_edits.py`（錨點編輯腳本，可重現副本）。
- `sources.json`（21 支來源/zip/exe bytes+SHA-256/NE
  import、排除 669 項）、`existing_inventory.json`
  （3,406 hash/2,302 ID）、`blind_before/after.json`＋
  `.log`、`candidates_*.json`、`search_*.json`、
  `fetch_*.log`、`probe_*.py/.log`、`quant_v31.py`、
  `measure_blind.py`、`make_sources.py`、`inventory.py`、
  `search_pools.py`、`fetch_extra.py`。
- 回歸：`test_decoder.py`（副本、路徑調整）**254 PASS、
  ALL PASS**（`test_decoder.log`，與 v30 整合同數）。
  GUI 未改；整合時 GUI 若有共用 token 表須同步本路
  VB3 14 token 與 VB2 11 token 語意及渲染分支
  （SET_PROP_NAME_B、INPUTBOX_FN_XY、TIME_FN、HEX_FN、
  NOT_LONG、STRING_FN_VARIANT）。

## 6. 未解

1. unknown/family 本輪盲測已清零；殘 partial 主體為
   既有長尾：BIGNUM ReDim 形 bare_array_fragment
   （partial 79，known token 渲染模型缺口，A 路範疇）、
   PLANNER partial 46（call_indirect、VARIANT_TABLE_OP
   guess、bare residual 等）、VB1 84.26% reasons 口徑
   未記錄、parse_error 3（VB1）未動。
2. 全語料 332 支量化待整合後以 `quant_v31.py` 跑；
   本路修法對既有 311 支的影響未量（0x0638 誤標修正
   與新 token 語意可能使舊 VB2/VB3 樣本 restored
   上升，整合 quant 須逐支對照無退步）。
3. 來源池：winsharezip 1992–1994 與 MEDLEY_SEC* 已
   全數試完、1990–1991 fresh 命中 0；1995–1996 池
   尚餘 stride 1/2 兩批（約 224 支）與 VBRUN100/300
   全文/description 池（未用 22/130 支，多為雜誌 CD
   合輯）可供後續盲測。
