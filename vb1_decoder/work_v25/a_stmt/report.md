# VB 解碼器第二十五輪 A 路報告（敘述長尾／Tier B／完整簽名）

## 結論先行

- 只改 `work_v25/a_stmt/vb1_decoder.py` 副本，未改主程式；patch 為
  `vb_decoder_v25_a.patch`（diff 對 `work_v25/backup_v24_decoder.py`）。
- 最大根因不是新 token，而是既有模型 bug：`CALL_FRAME` 用 `pop()`
  取呼叫表達式，但 `pop_expr()` 會剝除 `call:` 前綴，導致後續
  `startswith("call:")` 永遠不成立，Call 敘述被渲染成
  `' frame cleanup`（comment_only 最大池）。修後先看堆疊頂再彈。
- 另修兩個同類不可達／誤彈模型：`LOAD/STORE_FIELD_STRING` 被通用
  field 分支先攔截而誤彈 base；`LOAD_ARRAY_ELEM_ADDR_B`
  operand 首字 `0x8000` 為整陣列參照（Erase/UBound 語境）卻被當
  dim=1 誤彈索引。
- Tier B／family／unknown 逐 token 以 runtime handler 靜態反組譯
  ＋呼叫上下文定案（下節）；證據不足者維持 GUESS/family/unknown
  明標，不灌分。
- 完整簽名：新普查未找到可證實非事件參數型別/ByVal 的新證據
  來源，維持 80.3% 明標（下節量化）。

## 量化（同口徑）

口徑 main_blind（主31+盲21=52 支，quant_v25a.py，
quant_after2_mainblind.json；修前為 v24
work_v24/a_stmt/quant_main_blind_after.json）。errors 0、
desync 0（修前修後皆然）。

| 範圍 | v24 | v25A | restored Δ | 分母 Δ |
|---|---|---|---|---|
| main_blind 52 | 95,357/103,519=92.12% | 96,251/103,514=92.98% | +894 | -5 |
| 主31 | 42,169/46,461=90.76% | 42,244/46,461=90.92% | +75 | 0 |
| 盲21 | 53,188/57,058=93.22% | 54,007/57,053=94.66% | +819 | -5 |
| 主31 VB2 | 6,743/6,836=98.64% | 6,774/6,836=99.09% | +31 | 0 |
| 主31 VB3 | 19,740/19,852=99.44% | 19,784/19,852=99.66% | +44 | 0 |
| main_blind VB2/VB3 34 | 74,164/76,976=96.35% | 75,058/76,971=97.51% | +894 | -5 |

分母 -5 全在盲21 VB2（GroceryManager202 敘述切分變化），
restored 增益與分母變化分開計如上。逐 reason（main_blind）：
family 453→25（-428）、comment_only 174→5（-169）、
unknown 256→133（-123）、underflow:for 91→0、
underflow:array_idx 86→10、STR_REGISTER_GUESS 54→0、
DISPATCH_48 50→0、CSTR 36→0、field_base 27→2、
INT_BINOP 25→3、DISPATCH_86 20→0、VARIANT_UNARY 18→0、
DISPATCH_47 16→0、VARIANT_OP 13→0。名義退步：
expr_operand_lost 96→119（+23）、bare_residual_unconsumed
11→21（+10），為原 partial 敘述改走守衛 reason；逐樣本
僅 BCRYP.EXE restored -1，其餘不退。all185 量化因多路
並行 CPU 限流未在時限內完成（已中止），整合時請以
quant_v25a.py all185 補跑；main_blind 為同口徑對照。

## 定案證據（證實／推定分開）

### 模型 bug（證實）

1. CALL_FRAME `call:` 前綴被 `pop_expr()` 剝除（程式碼直讀）。
   comment_only 形狀以 `... CALL_PROC, CALL_FRAME` 為主。
2. `LOAD/STORE_FIELD_STRING` 通用 field 分支先於專屬分支，
   誤彈不存在的 base（underflow:field_base）。
3. `LOAD_ARRAY_ELEM_ADDR_B` operand `[0x8000, desc]` 整陣列
   參照誤彈索引（underflow:array_idx；Erase/UBound 上下文）。

### Dispatch id 族（handler 編碼證實，名稱推定強度逐項）

- Str$ 型別變體：id45 Str$(Integer) 已證實，鄰接 id46（arg
  dword）/47（fstp Double）/48（fstp Single）序列定案為
  Str$(Long/Double/Single)。VB2 68C6/68CC/68E4、VB3
  7610/7616/762E。原 CSTR_GUESS 改 Str$ 屬推定邊界：證據是
  id45 家族＋arg 寬度序列，非 thunk 本體直讀。
- Dir$ id86 裸入口：VB2 50D1／VB3 53CC（50CC 為 push0/ax 前綴
  形同本體）定案 DIR_FN。
- STR_REGISTER id31：VB2 2E4F/311A、VB3 2E68 為 desc 字串
  指派（push desc far＋dispatch id31，消費來源字串），定案
  STORE_DESC_STRING(_B)；VB2 666B 為 [val, idx, base] 元素
  字串指派 STORE_ELEM_STRING_B。VB3 301A/1ED2 入口異常，
  維持 GUESS。

### Handler 直讀（證實）

- Long 邏輯：VB2 392F dword and=AND_LONG、3940 or=LONG_OR。
- Long/字串比較 jcc 方向（同 helper 校準）：VB2 39A4
  LONG_LE_CMP（新增 binop）；VB3 3B1E LT、3B42 GT、3B51 EQ、
  3B61 NE、3DDB STR_GT、3DE4 STR_LT。
- VB3 3A88 ABS_LONG（dword Abs＋溢位檢查）。
- Variant 整除/餘：VB2 40DC 同 VB3 4276 形（首 farcall）
  =VARIANT_IDIV_LONG；4117 同 VB3 42B1 形（次 farcall）
  =VARIANT_MOD_LONG。原 VARIANT_UNARY_GUESS 實為雙運算元。
- VB3 3C4D SGN_LONG（jae push-1/inc 形）；233C/235E/2380
  Circle 參數槽 Single 存入（fstps frame 槽＋旗標），
  CIRCLE_CLOSER 呈現 extra 參數。
- Print Spc：VB2 5451 al=61（al62=Tab 已證實前一碼）＋
  PUSH_n 上下文，定案 PRINT_SPC（推定強度：al 序列＋上下文，
  非 thunk 直讀）。

### Family/unknown 逐 token（handler＋上下文）

- 跨版同 token 位元組全同或僅段全域位址/call rel 差者沿用
  已定案名：VB2 046C STORE_ARRAY_STRING、0E78 INT_TO_LONG、
  0410/02BF/00C9/037A 陣列族；VB3 03F6/01D4/0E72/0745/
  0111/0452/0771/0AF4。
- VB2：40BB Variant→Double、5B45/5BFF 與 5B95/5B6D/5B77/
  5C26/5C2D 引數框、545F Print frame、2CBB LOAD_LOCAL_
  VARIANT、031B/03D8/03AF/02F2 陣列 Double、0067 陣列
  word、0EFD Currency←Double、2C4C/2F42/32C2/31DE/5F10
  load/store 族、424E/4258/425F/4269/4262 Variant 測試
  標記、38DD/3A62/3AC7/3A2D 型別標記、1168 PUSH_TYPE_
  8006、114B Currency→Double、10E9 Variant coerce 標記、
  3285/2B61/2B75/2EDA/3B97/31D8 等。
- VB3：4DEA 物件陣列元素、4C35 desc 物件指派、6942/6895
  等引數框、2DC9 STORE_DESC_DOUBLE、6BCF field word、
  03F9/0455 陣列尾、53E9 Dir$ 無引數形、362B Open 框、
  110E/0EED Currency 轉換、50F0/6CE3 引數框、30BF desc
  Long 指派等。
- MARK_* identity 類：handler 為標記/正規化/清理且上下文
  證實堆疊不變者才給名；語意名稱為中性標記，不冒充原
  敘述名。

### 維持未解（明標）

- ON_ERROR_GUESS（錯誤鏈卸除形，On Error GoTo 0 與程序尾
  清理不可區分）、DISPATCH_87、PRINT_DISPATCH/AL6F/AL61/
  AL6C 等 Print al 族（除 Spc 外）、CURRENCY_OP/CMP、
  CASE_RANGE 未建模、call_unresolved（Spades27/GradeBook302，
  link 有誤配反例）、call_indirect_unresolved、token 0/1/2
  （疑 operand 誤切）、VB3 3654/76A8/09CB/6CFD 等。

## 完整簽名

- 口徑：主31+盲21 中 VB2/VB3 34 支，4,228 程序，完整
  3,397/4,228=80.35%（kind 4,139、nparam 4,120、types
  3,409）。本輪未改簽名邏輯。
- 新普查（sig_census.py／sig_census2.py，quant_after_
  mainblind.json）：事件 nparam>0 共 600 程序作 ground
  truth，描述子 28 words 無任一 word 可預測參數型別 tuple
  或 ByVal tuple；w8 恆 0、w15-17/22-24 近恆 -1，其餘為
  位址/計數類。參數槽存取：600 事件中多數無可對應槽
  （Integer 376、Single 187 參數 NO_SLOT），槽位與 locals
  混雜，型別不可由存取 mnemonic 反推（同 mnemonic 對應
  多型別）。
- 結論：描述子、參數存取兩來源均無新證據；呼叫端 coercion
  未做全量 census（需逐呼叫點對齊目標程序，現有採集僅
  partial 敘述），列為後續。維持明標不灌分。

## 回歸

- test_decoder_v25a.py（v24 版複製，路徑修正＋slot 分母
  306→309 斷言更新：新 LOAD/STORE 標籤入分母）：
  253 PASS／1 FAIL。唯一 FAIL 為「第十二/十三輪 E
  MARK-only 虛構字面值降 partial」，v24 log 同樣 FAIL
  （253 PASS／1 FAIL），非本輪退步。
- patch 驗證：對 backup_v24_decoder.py 套用
  vb_decoder_v25_a.patch 後與副本逐位元相同。
  副本 SHA-256 6c4d4f422aee314ff608af946f4da2b7695b35bc38
  2245c45cb7e7b243593f07；patch SHA-256
  089f744cf7590432d4611182237fa0f0d624a7d21dd9401a8faadac
  6034f2aab（252 行）。
- test_samples／test_gui 未跑（整合者統一）；Windows
  真機未測。

## 產出

- `vb1_decoder.py`（副本）、`vb_decoder_v25_a.patch`、
  `report.md`、量化 json/log、sig_census*.txt、
  test_decoder_v25a.py/log、harvest/clusters/dis_* 證據檔。
