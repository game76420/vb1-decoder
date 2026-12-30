# VB 解碼器第三十輪 E 路：新盲測／回歸量化

日期：2026-12-30。工作目錄 `work_v30/e_blind/`，只改副本
`vb1_decoder.py`（SHA-256 `4feafb8c…825b`），根目錄 v29 本體
未改（SHA-256 `910026a8…64a`，與 `backup_v29_decoder.py`
相同）。修法以 `vb_decoder_v30_e.patch`（159 行，
`apply_patch.py` 套回 v29 基線逐位相同已驗 PATCH_REPRO_OK）
交付。樣本/runtime 只靜態分析、絕不執行、不打包、不上傳
公開包；來源全登記 `sources.json`。競品只學公開宣稱，未拆
核心、未找破解（VBDIS 樣本主動排除，見下）。

## 結論先行

1. **新盲測 21 支**（VB1 7／VB2 7／VB3 7，exe SHA-256 不在
   既有 2,677 hash 盤點內、exe basename 不在既有語料、
   archive ID 不在歷輪已用 1,475 ID 內）：v29 本體 restored
   **41,681/44,763＝93.11%**、**desync 0**、表單 138、
   控制項 2,342、parse_error 10、unknown 286、family 235。
2. **缺口已修**：VB3/VB2 0x064A（VB2 另 0x065B）kind0F00
   Variant 陣列元素 store 誤標 LOAD（TCC100S bare fragment
   384，32.07→95.56%）；VB3 陣列 Dword load/store
   （0x013D/0x01FD）、Currency desc load/store 入口
   （0x2CD4/0x2C2A/0x2B7A/0x2AB4、0x2F5B/0x2EF3/0x2D89）、
   CURRENCY_MUL_B（0x3D1D）、LOAD_LOCAL_ADDR_C 鏈入口
   （0x31F1）、CURRENCY_ARG_FRAME_B（0x6A95）、INT_XOR_B
   （0x39FE）、PUSH_CURRENCY_CONST（0x384C）、
   IF_FALSE_LONG_B operand 2（0x34E5）；VB2 dispatch
   id137/155 指派形 ASSIGN_STRING/VARIANT_REF
   （0x6984/0x6A0F，PGTW unknown 129）、base 形陣列
   Variant load/Single store＋operand 4（0x6545/0x65DB）、
   GRAPHICS_COORD_SINGLE_B/C（0x2320/0x2342）、family
   定案 14 入口（字串/元素 load/store、base 形元素 load、
   LOAD_DESC_REF_B、BOS_LABEL_B/C、STORE_DESC_DWORD_B、
   IF_ZERO_FPU、LOAD_LOCAL_ADDR_B）。Tier B guess 明標
   不計 restored：GRAPHICS_ARC_FRAME_GUESS（0x2814/0x2875）、
   VARIANT_COMPARE_GUESS（0x6B00）、PRINT_ITEM_GUESS
   （0x535E/0x5364）。修後 **42,428/44,765＝94.78%**
   （restored +747）、desync **0**、unknown **286→3**、
   family **235→8**。PGTW 92.62→96.98%、WIN$EASY
   98.62→98.90%、chqbook 95.67→99.09%、TAROPRO
   99.23→99.91%、DPMCSORD 98.46→99.23%。
3. **quant 腳本已備**：`quant_v30.py <decoder> <out.json>`
   跑 290＋新 21＝**311 支**（plan 已驗 311，VB1 103／
   VB2 102／VB3 106），agg 含 all185/all206/all227/all248/
   all269/all290/all311、blind25–30 及各版別與歷輪組，
   供整合後同口徑對照。本路未跑全語料（整合後跑）。

## 1. 新盲測選樣與量化

選樣：archive.org `win3_*` 未用 unique 442 全數試取
（sorted 每 13 取 1、offset 0–12 十三批，win3 池本輪
試完）＋`win31_festival_*`（未用 0，已枯竭）＋VB2 不足
補抓 `"VBRUN200.DLL"` 全文池、`title:("visual basic")`
1991–1996 池、`"Visual Basic 2.0"` 池與
`*_ZIP AND title:(windows) AND date:[1992 TO 1994]` 池
（stride 3 首批 189 支），共試取 916 筆候選紀錄
（含跨池重複，`candidates_*.json` 19 檔、`fetch*.log`；
VBRUN*_ZIP 單品池 unused_ZIP 0，`search_*.json`）。
NE import 驗版本（VBRUN100/200/300），來源 URL／archive
id／zip 與 exe bytes+SHA-256 全登記 `sources.json`
（含排除 864 項：non-VB 757、hash 已在語料 47、basename
已見 24、競品工具 VBDIS 11、批次重複 11、installer 6、
exe>2MB 5、runtime 包 3）。選樣規則量測前定案
（`make_sources.py`）：fresh hash、basename 未見、
distinct zip+basename 取最大 exe、非 installer、競品工具
與 runtime 包排除、exe≤2MB、每版依 exe bytes 排序等距
取 7 支（pool distinct VB1 29／VB2 11／VB3 18）。

| 樣本 | 版 | v29 restored | 修後 restored | desync | 表單/控制項 | parse_err | 來源 |
|---|---|---|---|---|---|---|---|
| WINPAD | VB1 | 24/74 32.43% | 同 | 0→0 | 1/26 | 0→0 | WINPAD_ZIP |
| WINMATH | VB1 | 140/191 73.30% | 同 | 0→0 | 4/52 | 0→0 | win3_WINMATH |
| meter | VB1 | 312/356 87.64% | 同 | 0→0 | 2/11 | 0→0 | win3_meter |
| CWCLIP | VB1 | 795/996 79.82% | 同 | 0→0 | 5/57 | 0→0 | win3_XWORDCLP |
| solarv10 | VB1 | 359/423 84.87% | 同 | 0→0 | 3/10 | 0→0 | win3_solarv10 |
| ARCHIVER | VB1 | 2824/3328 84.86% | 同 | 0→0 | 11/228 | 5→5 | AWIN21_ZIP |
| ACCIS | VB1 | 4039/5025 80.38% | 同 | 0→0 | 18/275 | 5→5 | ACCIS11_ZIP |
| INDASHCD | VB2 | 167/174 95.98% | 同 | 0→0 | 1/16 | 0→0 | INDASHCD_ZIP |
| LOADER | VB2 | 476/479 99.37% | 同 | 0→0 | 5/54 | 0→0 | LOADER13_ZIP |
| NEWSREAD | VB2 | 1052/1070 98.32% | 同 | 0→0 | 9/107 | 0→0 | NEWSRD20_ZIP |
| KMIJ | VB2 | 1930/1934 99.79% | 同 | 0→0 | 10/242 | 0→0 | KMIJ3_11_ZIP |
| PGTW | VB2 | 4653/5024 92.62% | 4874/5026 96.98% | 0→0 | 18/612 | 0→0 | win3_PGT |
| CUSTSUP | VB2 | 404/404 100.0% | 同 | 0→0 | 2/15 | 0→0 | gw2k-onlineguide |
| WIN$EASY | VB2 | 17026/17264 98.62% | 17074/17264 98.90% | 0→0 | 9/189 | 0→0 | win3_win_easy |
| TABLE | VB3 | 1/1 100.0% | 同 | 0→0 | 1/0 | 0→0 | YAPTABLE_ZIP |
| TCC100S | VB3 | 195/608 32.07% | 581/608 95.56% | 0→0 | 3/39 | 0→0 | TCC100S_ZIP |
| S-pairs | VB3 | 448/450 99.56% | 同 | 0→0 | 8/69 | 0→0 | win3_S-PAIRS |
| DPMCSORD | VB3 | 384/390 98.46% | 387/390 99.23% | 0→0 | 5/79 | 0→0 | vbtipstricks-1995-04-01 |
| chqbook | VB3 | 1679/1755 95.67% | 1739/1755 99.09% | 0→0 | 10/177 | 0→0 | win3_chqboo |
| TURBOED | VB3 | 527/538 97.96% | 同 | 0→0 | 7/73 | 0→0 | WINTED_ZIP |
| TAROPRO | VB3 | 4246/4279 99.23% | 4275/4279 99.91% | 0→0 | 6/11 | 0→0 | win3_TARO521S |
| **合計 21** | | **41,681/44,763＝93.11%** | **42,428/44,765＝94.78%** | **0→0** | **138/2,342** | **10→10** | |

分版修前→修後：VB1 8,493/10,393＝81.72%（不變，VB1
reasons 口徑未記錄）、VB2 25,708/26,349＝97.57%→
25,977/26,351＝**98.58%**、VB3 7,480/8,021＝93.26%→
7,958/8,021＝**99.21%**。表單覆蓋：138 表單、2,342
控制項。CUSTSUP/TABLE 100% 已核：statements 404/1、
reasons 空（名稱層不在 restored 口徑，明標）；TABLE
exe 6,150 B 僅 1 程序 1 敘述，樣本本身極小明標。

樣本存放：`work_v30/e_blind/samples/<archive_id 正規化>/`
（zip 原檔＋`extracted/` 解出檔，826 目錄約 877MB，含
未選候選；比照 v29 慣例不放主目錄根層、不打包不上傳）。
選中 21 支 exe 路徑見 `sources.json` 的 `exe_path`。

## 2. 系統性錯誤分類（修前 reasons）

- **desync 0、parse_error 10**（ARCHIVER/ACCIS VB1 各 5，
  本輪未動）。
- **unknown 286**（VB2 165／VB3 121）：PGTW 154
  （0x6984×79、0x6A0F×50、0x6545×18、0x65DB×4 等）、
  chqbook 74（Currency desc 入口與 0x3D1D）、TAROPRO 41
  （0x013D×28、0x01FD×12）、WIN$EASY 10、DPMCSORD 3
  （IF_FALSE_LONG_B operand 誤讀）、TURBOED 3、NEWSREAD 1。
  修後 unknown **286→3**（TURBOED 0x0000×2/0x0001×1，
  ARG_FRAME_CALL_C 後 operand 誤讀，同 v29 殘項）。
- **family 235**（VB2）：PGTW 173、WIN$EASY 57 等，
  多為 kind0E/0F 陣列入口與 BOS/LOAD-STORE 區段推定。
  修後 family **235→8**（單例長尾）。
- **誤標 store 為 load（非 unknown）**：TCC100S partial
  413 中 bare_array_fragment 384，根因 0x064A 誤標；
  同址 VB2 0x064A/0x065B 一併修正，舊語料影響待整合
  quant 對照（預期上升，逐支須驗無退步）。
- **既有長尾（本輪未修，非新系統性錯誤）**：
  underflow:array_idx 51→52、expr_operand_lost 33、
  digit_method_receiver_lost 32、call_indirect_unresolved
  30、spurious_literal 26、DISPATCH_84_GUESS 12、
  VB1 未 restored 1,900（81.72%，WINPAD comment_only
  50/74）。皆 A 路／Tier B 範疇，本路不以推定灌分。

## 3. 修法（handler 證據，副本驗證）

證據：VBRUN200/300 handler segment 靜態反組譯
（`probe_windows.py`、`probe_windows*.log`，objdump
i8086）、盲測敘述上下文（`probe_ctx*.log`、
`probe_unknown1.log`、`probe_family*.log`、
`probe_pseudo_tcc.log`）。

1. **VB3/VB2 0x064A STORE_ARRAY_ELEM_VARIANT_B**（VB2
   另 0x065B）：kind 0F00 入口，lods [dim,desc]、元素
   位址後 jmp 2E2F Variant 存入（0x05F8 kind0E00 load
   同族）；原誤標 LOAD_ARRAY_ELEM_ADDR_B 使值與裸片段
   殘留。通用 STORE_ARRAY 渲染。TCC100S +386。
2. **VB3 0x013D/0x01FD LOAD/STORE_ARRAY_ELEM_DWORD_B**：
   kind 0E08 push [bx+2]/[bx]、0F08 pop [bx]/[bx+2]
   （TAROPRO unknown 28+12）。
3. **VB3 Currency desc 入口**：0x2CD4/0x2C2A/0x2B7A/
   0x2AB4 kind0B14 LOAD_DESC_CURRENCY_B（push 四字，
   渲染寬度 4）、0x2F5B/0x2EF3/0x2D89 kind0C14
   STORE_DESC_CURRENCY_B（pop 四字；chqbook unknown
   53）。0x3D1D CURRENCY_MUL_B：fild/fild/fmul/fistp
   64-bit 定點乘（unknown 12）。
4. **VB3 0x31F1 LOAD_LOCAL_ADDR_C**（ax=100B 鏈收斂
   3200 本體，同 31EE/31F7/31FA）；**0x6A95
   CURRENCY_ARG_FRAME_B**（kind6B00 call 6B35、pop
   Currency 入框 push far，SINGLE/DOUBLE_ARG_FRAME_B
   同族，identity 前綴同步）；**0x39FE INT_XOR_B**
   （pop ax xor ss:[sp]，語境 Asc(...) Xor 255 後 Chr$）；
   **0x384C PUSH_CURRENCY_CONST**（kind0701 lods 四字，
   語境 Format$(0@,...)）；**0x34E5 IF_FALSE_LONG_B
   override 2**（pop ax/dx or jne、假跳標籤字，模擬
   誤計 0）。
5. **VB2 0x6984 ASSIGN_STRING_REF／0x6A0F
   ASSIGN_VARIANT_REF**：dispatch stub 本體（ax=89
   id137／ax=9B id155，push 0 call 6C07，後者 tag
   分派存入），語境恆 [value,target_ref] 後接 BOS；
   渲染 `target = value`。PGTW unknown 129。
6. **VB2 0x6545 LOAD_ARRAY_ELEM_VARIANT_BASE＋override
   4／0x65DB STORE_ARRAY_ELEM_SINGLE_BASE＋override
   4**：kind1300 call 63F4／kind1400 call 63F9 fstps，
   base farref 在堆疊頂、索引其下（同 LONG_B 分支
   渲染）；模擬 operand 誤計 0/2 致 ARRAY_FAMILY 誤讀
   鏈。PGTW unknown 22＋誤讀族。
7. **VB2 0x2320/0x2342 GRAPHICS_COORD_SINGLE_B/C**：
   fstps [bp+3A/3E] Circle 參數槽（VB3 0x233C/0x235E
   同形同槽），既有 gfx extra 渲染分支。WIN$EASY +8。
8. **VB2 family 定案**：0x0546/0x04F8 kind0E1C
   LOAD_ARRAY_ELEM_STRING_B/C、0x015B kind0E0C
   LOAD_ARRAY_ELEM_DEREF_B、0x0187 kind0E0C
   LOAD_ARRAY_ELEM_SINGLE_C、0x05BE kind0F1C
   STORE_ARRAY_ELEM_STRING_DEREF_B（通用陣列渲染）；
   0x01A2 LOAD_ARRAY_ELEM_STRING_BASE／0x02A4
   LOAD_ARRAY_ELEM_CURRENCY_BASE（堆疊 [idx,base,
   fixed_desc]、operand 0，新渲染分支）；0x3248
   kind0B1C LOAD_DESC_REF_B；0x47F4/0x47F9 BOS_LABEL_B/C
   （ax=15/16 BOS 鏈入口 inc si 跳 operand，identity）；
   0x021B/0x0247 kind0F0C STORE_ARRAY_ELEM_DEREF_B/C；
   0x2C9F LOAD_LOCAL_ADDR_B（ax 鏈收斂）；0x30A3
   kind0C08 STORE_DESC_DWORD_B；0x3310 IF_ZERO_FPU
   （fldz/fcompp je，VB3 0x3496 同形）。
9. **Tier B guess（明標不計 restored）**：0x2814/0x2875
   GRAPHICS_ARC_FRAME_GUESS（kind A000/A100 圖形 frame
   槽運算，WIN$EASY unknown 2→explicit）、0x6B00
   VARIANT_COMPARE_GUESS（Variant 字串比較 dispatch，
   語境 <>0 測試，NEWSREAD 1）、0x535E/0x5364
   PRINT_ITEM_GUESS（mov al,75/76 Print 項目分派，
   family 14→explicit）。

## 4. quant 腳本（整合後跑）

`quant_v30.py <decoder_path> <out.json>`：v29 quant
plan290＋本路 `sources.json` 21 支＝311 支，Pool(4)
平行，agg 含 all185/all206/all227/all248/all269/
all290/all311、blind25–30、各版別、main31 與歷輪盲測
組，每支含 restored/desync/forms/controls/parse_error/
reasons。plan 已驗證 311 支（VB1 103／VB2 102／VB3
106，未跑全語料，待整合本體）。

## 5. 交付物與測試

- `vb_decoder_v30_e.patch`（159 行）＋`vb1_decoder.py`
  副本＋`apply_patch.py`（基線重跑逐位相同）＋
  `apply_edits.py`（錨點編輯腳本，可重現副本）。
- `sources.json`（21 支來源/zip/exe bytes+SHA-256/NE
  import、排除 864 項）、`existing_inventory.json`
  （2,677 hash/1,475 ID）、`blind_before/after.json`＋
  `.log`、`candidates_*.json`、`search_*.json`、
  `fetch*.log`、`probe_*.py/.log`、`quant_v30.py`、
  `measure_blind.py`、`make_sources.py`、`inventory.py`、
  `search_sources.py`、`search_pools*.py`、
  `fetch_candidates.py`、`fetch_extra.py`。
- 回歸：`test_decoder.py`（副本、路徑調整）**255 PASS、
  ALL PASS**（`test_decoder.log`，與 v29 整合同數）。
  GUI 未改；整合時 GUI 若有共用 token 表須同步本路
  VB3 15 token 與 VB2 28 token 語意及渲染分支
  （ASSIGN_STRING/VARIANT_REF、LOAD/STORE_ARRAY_ELEM_
  *_BASE、LOAD_ARRAY_ELEM_STRING/CURRENCY_BASE、
  PUSH_CURRENCY_CONST、INT_XOR_B binop、
  LOAD_DESC_CURRENCY_B 寬度 4、CURRENCY_ARG_FRAME
  identity 前綴、GRAPHICS_COORD_SINGLE_B/C、
  BOS_LABEL_B/C、PRINT_ITEM/GRAPHICS_ARC_FRAME/
  VARIANT_COMPARE guess 堆疊模型）。

## 6. 未解

1. unknown 殘 3：TURBOED 0x0000×2/0x0001×1
   （ARG_FRAME_CALL_C 後 operand 誤讀，同 v29 殘項），
   待 A 路證據。family 殘 8 為單例長尾。
2. Tier B guess 身分未定案：GRAPHICS_ARC_FRAME
   （2814/2875）、VARIANT_COMPARE（6B00）、PRINT_ITEM
   （535E/5364）；VB1 81.72% reasons 口徑未記錄，
   WINPAD comment_only 50/74 根因未分；parse_error 10
   （VB1）未動。
3. 全語料 311 支量化待整合後以 `quant_v30.py` 跑；
   本路修法對既有 290 支的影響未量（0x064A/0x065B
   誤標修正與新 token 語意可能使舊 VB2/VB3 樣本
   restored 上升，整合 quant 須逐支對照無退步）。
4. 來源池：win3_* 未用已全數試完（442）、festival
   未用 0、VBRUN*_ZIP 單品池已枯竭；`*_ZIP` windows
   1992–1994 池尚餘 stride 1/2 兩批（約 378 支）與
   MEDLEY_SEC* 池（140 支）可供後續盲測。
