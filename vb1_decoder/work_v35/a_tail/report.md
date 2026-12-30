# VB 解碼器第三十五輪 A 路（敘述長尾 unknown/family）

工作目錄 `work_v35/a_tail/`。主解碼器未直接修改；交付 patch 供整合。
樣本/runtime/VBX 只靜態分析（handler 反組譯讀 VBRUN200/300.DLL），絕不執行。
證據分級：Tier A 計 restored；Tier B `*_GUESS` 明標 explicit，不計 restored。

## 交付物

- `vb1_decoder.py`：本路修改後解碼器副本
- `backup_v34_decoder.py`：v34 基線備份（SHA-256 `1239653eb984ec8d165f443ebb5573ec6e59f173df321b12e23c07c8013a51c2`，與主解碼器及 `work_v34/quant_v34.json` meta 一致）
- `patch_decoder.diff`：對 v34 基線的 unified diff；於 `vb1_decoder/` 根目錄 `patch -p1 < work_v35/a_tail/patch_decoder.diff` 套用。已在 `patch_verify/` dry-run + 實套，結果與 `vb1_decoder.py` byte-for-byte 一致（SHA-256 `e09daa181ec12b439bfeee63c71b4436f170328ae7d1c12d6dcbceb156e0a419`）
- `quant_v35a.json`：全 395 支量化（同 v34 plan/one() 口徑；整包跑逾時改 8 chunk x50 Pool 4 分段彙總，`quant_chunks/`、`aggregate_quant.py`）
- `census_vb23.json` / `census_vb1.json` / `census_summary.log`：v34 非 comment_only 敘述普查
- `subset_v35a.json`、`test_decoder.log`、`test_samples.log`

## 量化（全 395 支逐支對照 v34，分母不變）

| 範圍 | v34 | v35A | 差 |
|---|---|---|---|
| 全 395 | 619,356 / 655,763 = 94.45% | 619,483 / 655,763 = 94.47% | restored +127 |
| 全 374 | 588,632 / 623,279 = 94.44% | 588,671 / 623,279 = 94.45% | restored +39 |
| blind34 21 | 30,724 / 32,484 = 94.58% | 30,812 / 32,484 = 94.85% | restored +88（ESUNITS +78、POVCAD +6、GTG +2、invoice +1、WCPD +1） |
| unknown | 130 | 0 | -130（全消除） |
| family | 38 | 0 | -38（全消除） |
| desync | 0 | 0 | 0 |

## 實質修正（Tier A，handler + 上下文證據）

### VB3

- `0x786F` STRCOMP_FN（ESUNITS ×52）：pop compare mode、兩字串 coerce、dispatch id42、sahf 符號轉 -1/0/1；同 VB2 `0x6B1E` 定案。`0x7851` / VB2 `0x6B03` 二引數入口（Option Compare mode 後落入本體），新增 STRCOMP_FN_2ARG step（語料 0 出現，完整性補齊）。
- `0x7805` LIKE_OP（×2）：compare mode + 兩字串 coerce + dispatch id35，同 VB2 `0x6ABB`。
- `0x740A` / VB2 `0x66CE` ARRAY_DESC_MATERIALIZE（×32）：operand frame temp、pop 陣列 far ptr、dispatch id14 終端，恆在 LBound/UBound 前；step 彈 base farref、保留陣列運算式身分（初版 identity 殘留 base 致 16 支 For 敘述 expr_operand_lost，修正後 ESUNITS 78 支 unknown 敘述全 restored）。
- `0x7223` / `0x73D7` LOAD_ARRAY_ELEM_ADDR_C（call 7135 解析後 push 元素 far 位址）；`0x73A7` STORE_ARRAY_ELEM_STRING_C（call 7135 後 dispatch id31 字串指派）；`0x7336` LOAD_ARRAY_ELEM_RECORD_C（call 7135 後 jmp 6DBC rep movsw，元素記錄複製至區域記錄，新增 step）。
- `0x386B` PUSH_DATE_CONST（TiffMaker12）：fldl inline Double + push tag7，值為 VB Date 序號 35278，Variant 寬 3，附 note 明標。
- `0x0E69` MARK_KIND_AB identity（mov ax,14AB/08AB/04AB 後 NEXT，無堆疊效果）。
- `0x70D2` LOAD_FIELD_STRING 前綴（mov ax,11 落入 70D5，dispatch id18）；`0x32DB` / `0x329E` fixed-string desc store/load 前綴（ax 0C/0B，dispatch id20/id18）。
- `0x4D15` GET_PROP_IDX_D descriptor-obj 形（lods dim/desc、desc 物件解析，只彈索引；WEBMANIA 敘述仍因其他殘值未 restored，unknown 消除但不灌分）。
- `0x3AAF` NEG_LONG（pop ax/dx jmp 3A8E neg/not/adc；Notebook23 -1 引數、CRO_2 語境）。
- `0x0F28` STR_LONG_FN 本體（dispatch id70，同 0F25 入口）；VB2 同址同名。
- `0x1AE2` FOR_DOUBLE_SETUP / `0x1DA9` NEXT_DOUBLE（GradeBook302）：operand=[frame,目標]，override oplen 4，原目標字誤讀 unknown `0x0DCA` / `0x0D66` 一併消除；fld1 step、fstpl limit/start、fldl step faddl + limit fcompp。
- `0x01D1` STORE_ARRAY_ELEM_LONG（kind0F、lods dim/desc、jmp 0206 pop dword 存元素）。

### VB2

- `0x343B` IF_TRUE_VARIANT（×3，override oplen 2）：pop Variant tag 表分派、真跳 operand 目標、假跳 skip 2；原 operand 誤讀 family `0x40C6` / `0x038E` / `0x063C` 一併消除（family -6 含此）。
- `0x0AE4` / `0x0AE9` LBOUND_FN / LBOUND_FN_DIM（Cloner ×2，同 VB3 定案、與 UBound 成對）。
- `0x013A` / `0x00FE` LOAD_ARRAY_ELEM_LONG（Zanti12b ×4、WindowsMailManager ×3）：kind0E、lods dim/desc、元素解析後 push dword。
- `0x3356` IF_FALSE_LONG_B kind 入口（mov ax,36 落入 335F pop/or，override oplen 2）；`0x3951` LONG_XOR（pop ax/dx xor 堆疊 dword，新增 binop 寬 2）；`0x3AB4` FCMP_GT kind 入口（mov ax,DF 落入 3AB7）。
- `0x119B` COERCE_VARIANT_DOUBLE_C（push 型別碼 5 + dispatch id74、fldl；INDASHCD ×2）。
- `0x1A04` DATE_CONVERT_ID52（push 1 + dispatch id52，同 VB3 1A18；Time$ 轉 Date Variant 比較語境）；`0x19F8` TIMESERIAL_FN（dispatch id53，同 VB3 1A12；Hour/Minute/Second 三引數語境）WinFin25/28 各 ×2。
- `0x6993` / `0x69E4` Mid$ 指派入口前綴（mov ax,8A/8B 落入 6996/69E7 本體）。
- `0x312D` RECORD_COPY_DESC（POVCAD ×5）：lods desc、push desc far、jmp 6099 rep movsw，來源為堆疊 far 位址，渲染 `desc = src`，新增 step。
- `0x497C` LOAD_DESC_OBJECT_REF（lods desc 解析物件參照至暫存 far ptr）；`0x485A` PUSH_NULL_OBJECT（push 0/push 0）；FontMonster31 兩支 Set 敘述 restored、underflow:object_assign -2。
- `0x3148` LOAD_DESC_FARREF kind 入口（ax 0C0B 落入 3151；WCPD Input # 目標，underflow:file_input_var -1）。
- `0x67A5` HEX_FN Variant 入口（tag 表分派落入 67BA Hex$ 本體，DPROTECT "&H" 語境）。
- `0x608A` RECORD_COPY_FIELD 更正（lods desc、pop di 目標偏移、jmp 6099 rep movsw；原誤標 OBJECT_ASSIGN，語料 census 0 出現，堆疊 pop 數不變）。

### OBJECT_ASSIGN 方向更正（文字修正，計數不變）

Handler（VB2 4D4C / VB3 4F69）堆疊為 [src_far, dst_ptr_far]：AddRef src、pop dst ptr、Release 舊 dst、pop src 存入。舊 step pop 順序相反，`Set` 方向顛倒；本路翻正（FontMonster31 `Set var = Nothing` 形驗證）。堆疊效果不變，不影響 restored；整合時請注意既有輸出文字方向改變。

## Tier B（明標 explicit，不計 restored）

- VB3 `0x7759` DISPATCH_29_GUESS（指派形）、`0x540D` DISPATCH_125_GUESS ×2、`0x539F`/`0x53A6` DISPATCH_76_GUESS（Variant 終端消費）、`0x52A3` DISPATCH_7_GUESS、`0x43F2` CASE_TEST_VARIANT_EQ_GUESS（比較表 3C79 運算子未證）、`0x2891` GRAPHICS_FRAME_GUESS。
- VB2 `0x3499` DISPATCH_93_GUESS、`0x0EC2` LONG_CHECK_GUESS、`0x689F` OCT_FN_GUESS（dispatch id67、octal 語境推定）、`0x27CC` GRAPHICS_FRAME_GUESS、`0x2364`/`0x22E4` GRAPHICS_COORD_GUESS。
- 以上 unknown/family 轉 explicit，敘述維持 partial；不宣稱身分證實。

## 誠實降級 vs 退步

- 逐支對照：25 支改善、370 支 restored 不變、0 支退步（restored 下降或 desync 上升皆無）；敘述分母逐支不變，errors 0。
- 改善：ESUNITS +78、POVCAD +6、Zanti12b +4、WindowsMailManager/WinFin25/WinFin28/Cloner/FontMonster31/GTG/INDASHCD/HebrewCalendar +2~3 等（全清單見 quant 對照，25 支合計 +127）。
- 誠實降級（不計 restored）：Tier B explicit +16（DISPATCH_76_GUESS 3、GRAPHICS_FRAME_GUESS 3、DISPATCH_125_GUESS 2、GRAPHICS_COORD_GUESS 2、其餘各 1），敘述維持 partial。
- 連帶消除 underflow：object_assign -2、file_input_var -1、binop -1。
- VB2 219,027/220,279=99.43% -> 219,061=99.45%（+34）；VB3 249,107/250,455=99.46% -> 249,200=99.50%（+93）；VB1 不變 81.73%；main31 不變。
- OBJECT_ASSIGN 方向翻正與 608A 更名為文字/身分更正，計數不變，不列入 +127。

## 測試

- test_decoder（路徑調整副本）：254 PASS / 0 FAIL。
- test_samples（路徑調整副本，python -u）：215 PASS / 0 FAIL（首跑逾時不計，重跑完成）。
- GUI 未測（本路只改解碼器副本，依 v34A 慣例）；新 mnemonic 供整合者同步 GUI 表：ARRAY_DESC_MATERIALIZE、STRCOMP_FN_2ARG、PUSH_DATE_CONST、FOR_DOUBLE_SETUP、NEXT_DOUBLE、LOAD_ARRAY_ELEM_RECORD_C、STORE_ARRAY_ELEM_STRING_C、RECORD_COPY_DESC、RECORD_COPY_FIELD、LOAD_DESC_OBJECT_REF、IF_TRUE_VARIANT、LONG_XOR 及 Tier B 猜測名。
- Windows 真機 GUI 未測。

## 未解

- Tier B 清單身分未證（dispatch id7/29/76/93/125、Oct$ id67、圖形 frame/coord、Select 比較表 3C79、Long check 0EC2）。
- WEBMANIA `0x4D15` 敘述仍 partial（其他殘值，bare_residual 類），非 unknown。
- VB1 partial 94、comment_only、bare_*、expr_operand_lost 等長尾不在本路 unknown/family 範圍，未動。
- STRCOMP_FN_2ARG / VB2 ARRAY_DESC_MATERIALIZE / RECORD_COPY_FIELD 語料 0 出現，僅 handler 證據補齊，未經語料驗證。
