# VB 解碼器第三十八輪 A 路（敘述長尾 unknown70/family250）

工作目錄 `work_v38/a_tail/`。主解碼器未直接修改；交付 patch 供整合。
樣本/runtime 只靜態分析（handler 反組譯讀 VBRUN200/300.DLL），絕不執行、不打包樣本。
證據分級：Tier A 計 restored；Tier B `*_GUESS` 明標 explicit，不計 restored。

## 交付物

- `vb1_decoder.py`：本路修改後解碼器副本（SHA-256 `f774f7db…96f5`）
- `backup_v37_decoder.py`：v37 基線備份（SHA-256 `e9c7d2b1…a706`，與主解碼器一致）
- `patch_decoder.diff`：對 v37 基線的 unified diff；於 `vb1_decoder/` 根目錄
  `patch -p1 < work_v38/a_tail/patch_decoder.diff` 套用（patch_verify 實套驗證見下）
- `quant_v38a.json` / `quant_v38a.log`：全 458 支量化（同 v37 quant plan/one() 口徑）
- `census_v37.json/.log`（v37 普查）、`census_v38a.json`（修改後）、
  `dis1.log`–`dis7.log`（handler 反組譯證據）

## 結論

unknown 70 與 family 250 主因查明為同一通用形：**kind 入口未標**。
VB2 handler 多以 `mov ax,kind` 開頭再落入既有標籤本體，或連續
`mov ax,kind` 逐級落入（kind 鏈）；編譯器發出的 token 指向鏈首/
kind 入口時，舊表無標籤 → unknown（鏈首在 family 區段外）或
family（區段內）。WALLPIX（UDT 定長字串欄位）與 T&C40（Double
變數）正好大量使用這批入口；T&C40 的 underflow 群（binop 85、
dateserial 20、date_part 19、call_arg 14 等）是 Double load/
farref 未建模的連帶下溢，非獨立缺口。補齊 15 個 VB2 kind/鏈首
入口標籤（皆收斂既有本體 mnemonic）+ 1 個 VB3 Tier B 標籤後：
WALLPIX 911→988/995、T&C40 5,616→5,775（分母 5,787→5,788，
見下）、SEEKER unknown 1→explicit Tier B 1（不計 restored）。

## 量化（全 458 支逐支對照 v37，quant_v38a）

| 範圍 | v37 | v38A | 差 |
|---|---|---|---|
| 全 458 | 680,283 / 719,128 = 94.60% | 680,519 / 719,129 = **94.63%** | restored +236、分母 +1（見下） |
| 全 437（v37 前語料） | 657,482 / 695,093 = 94.59% | 同左 | 0（逐支全同，零退步） |
| blind37 21 | 22,801 / 24,035 = 94.87% | 23,037 / 24,036 = **95.84%** | +236 |
| WALLPIX VB2 | 911 / 995 = 91.56% | **988 / 995 = 99.30%** | +77 |
| T&C40 VB2 | 5,616 / 5,787 = 97.05% | **5,775 / 5,788 = 99.78%** | +159、分母 +1 |
| SEEKER VB3 | 719 / 723 | 同左 | unknown→explicit Tier B |
| VB2（全 458） | 243,902 / 244,627 = 99.70% | 244,138 / 244,628 = **99.80%** | +236 |
| VB1 / VB3（全 458） | 81.37% / 99.83% | 同左 | 0 |
| unknown / family | 70 / 250 | **0 / 0** | 全消除 |
| desync / errors | 0 / 0 | 0 / 0 | 0 |

逐支：改善 2 支（WALLPIX +77、T&C40 +159）、退步 0 支、
分母變化 1 支（T&C40 +1，見下）。

分母變化說明：T&C40 敘述 5,787→5,788（+1）。VB2 `0x1ACE`
FOR_DOUBLE_STEP_SETUP operand=[frame,跳出目標] 共 4 bytes，舊
模擬 oplen 誤吃下一 BOS 字為第三 operand，合併兩敘述；override
oplen=4 後 BOS 還原、敘述 +1。此為分母誠實變化，非灌分；
同分母對照以 restored 差與逐支表為準。

reason 變化（全 458）：unknown 70→0、family 250→0、underflow:binop 114→29、
dateserial 20→0、date_part 19→0、call_arg 14→0、str_fn 6→0、
fbinop 5→1、store 7→4、format 3→1、prop_set_val 2→0、
variant_op 1→0；誠實增加 explicit:DISPATCH_93_GUESS 1→2
（SEEKER Tier B 明標）。其餘 reason 全不變。

## 實質修正（Tier A，handler + 上下文證據）

### WALLPIX unknown 69 / family 30（VB2 UDT 定長字串欄位）

- `0x6396` LOAD_FIELD_STRING：ax=0x11 入 0x6399 本體（lods desc、
  pop base offset、add [desc+6]、push addr/[desc-2]、call 6BEE
  dispatch id18 字串複製）。語境 LTrim$/RTrim$ 後比較/串接，
  渲染 `global_004e.field_string_0014` 等。
- `0x63AF` STORE_FIELD_STRING：ax=0x12 入 0x63B2（call 6C07
  dispatch id20 補空白存入）。語境 `" "` 存入欄位。
- `0x626B` LOAD_FIELD_DWORD：ax=0x11 入 0x626E（pop base far、
  cx=[bx] 非零 push [bx+2]/cx、零則 call 62F9 建空字串）。
  Mid$ 指派目標形，渲染 `global_0036.field_006c`。
- `0x62A0` STORE_FIELD_STRING：ax=0x12 入 0x62A3（dispatch id31
  存入欄位）。語境 `Space$(128)`/`LCase$(LTrim$(…))` 存入，
  渲染 `global_0036.field_string_006c = Space$(128)`。
- `0x5EEB` LOAD_FIELD_DWORD（family 20）：ax=0x0811/0x0011 鏈入
  0x5EF1（push [bx+2]/[bx]）。語境 LTrim$/Len/InStr。
- `0x35EA` EXPR_MARK（family 10）：純 NEXT（lods/jmp [ax]，
  ax 由前置 kind 設定；同址為 35E1/35E4/35E7 type 入口落入點）。
  語境恆敘述首 PUSH_0B 前，identity。

### T&C40 family 220 + underflow 群（VB2 Double/farref）

- `0x2C49` LOAD_LOCAL_DOUBLE_B（141）：ax=0x0B 入 0x2C4C
  （di=[desc]、bx=[bp+di]、ds=[bp+di+2]、fldl [bx]）。
  Str$/Format$/Variant 運算語境；連帶消除 str_fn/binop 下溢。
- `0x2B84` LOAD_DESC_DOUBLE（41）：ax=0x0B 入 0x2B87（fldl [desc]）。
  Format$(日期,"mmmm yyyy")/date_part 語境；連帶消除
  dateserial/date_part 下溢（日期值原未入堆疊）。
- `0x2EFF` STORE_DESC_DOUBLE（15）：ax=0x0C 入 0x2F02（fstpl [desc]）。
  DateSerial 結果存入形。
- `0x3100` STORE_LOCAL_DOUBLE_DESC（2）：fstpl far [bp+di] 經
  local desc（2C49 load 對偶）。`5.5#` 存入形。
- `0x3145` LOAD_DESC_FARREF（8）：kind 鏈 080B/0C0B/040B/000B 入
  0x3151（push 全域 seg/[desc]）。呼叫引數 farref 形，
  連帶消除 call_arg 下溢。
- `0x319A` LOAD_DESC_ADDR（7）：kind 鏈入 0x31A6（push ds/desc）。
- `0x2C99` LOAD_LOCAL_FAR_DWORD（3）：kind 鏈入 0x2CA8
  （push [bp+di+2]/[bp+di]）。呼叫引數形。
- `0x0E66` EXPR_MARK（2）：kind 鏈 ax=18AB/14AB/08AB/04AB 落入
  0x0E72 NEXT，identity（Declare 引數前標記形）。
- `0x1ACE` FOR_DOUBLE_STEP_SETUP（1）：lods frame、fstpl
  limit/start（[bp+di]/[bp+di+8]）、mov si,es:[si] 跳出目標、
  pop var far、jmp 1D9A（fstl/fldl/fcompp 比較）；同 0x1AC8
  fld1 step=1 形，本入口 step 在 FPU 頂。引擎 For 處理併入
  step pop；override oplen=4（分母 +1 見上）。

### SEEKER unknown 1（VB3，Tier B 維持）

- `0x361F` DISPATCH_93_GUESS：call 793F dispatch id93
  （id byte 0x5C+1，helper ret push_dword；鄰 id91 EOF、
  id92 Input$、id94 LOF、id95 FreeFile、id96 Loc）。語境
  PUSH_1 後 *128 存 Variant，疑 Seek(1) 檔案位置；VB2 對應
  入口 0x3499 已標 DISPATCH_93_GUESS，單一語境證據未達定案，
  維持 Tier B 明標 explicit，不計 restored。unknown→explicit。

## 誠實降級 vs 退步

逐支退步 0 支、全 437 支逐支與 v37 完全相同（restored/
分母/reason 皆同），無誠實降級新增。唯一分母變化 T&C40
+1 為 BOS 還原（見量化說明），該敘述本身 restored。

## 測試

- test_samples（副本路徑）：215 PASS、ALL PASS。
- test_decoder（副本路徑）：254 PASS、ALL PASS（無期望更新）。
- patch 實套：`patch_verify/` 以 v37 基線套 patch_decoder.diff，
  結果與 `vb1_decoder.py` byte-for-byte 一致。

- GUI 未測（本路只改解碼器副本）；新 mnemonic 供整合者同步 GUI 表：
  FOR_DOUBLE_STEP_SETUP（其餘為既有 mnemonic）。
- Windows 真機 GUI 未測。

## 未解

- dispatch id93 身分（疑 Seek 函式）未定案，Tier B 維持；
  VB3 0x362B SEEK_FN（id96）與 VB2 id96 LOC_FN 標籤衝突未查，
  本輪未動。
- WALLPIX expr_operand_lost 4 + bare_residual 3：SET_PROP_IDX/
  GET_PROP_IDX 控制項陣列接收者遺失（method/property 引數模型
  長尾），未動。
- T&C40 exit_ambiguous 10（EXIT_BRANCH kind3c 目標身分）、
  GRAPHICS_ARC_FRAME_GUESS 3，未動。
- COOK4 bare_residual_unconsumed 16、C-LINE GRAPHICS_FRAME_GUESS
  14/FAR_STUB_GUESS 10、PHCODE DISPATCH_52_GUESS 4：本輪未攻
  （handler 已反組譯存 dis7.log，皆 dispatch/frame 身分未證）。
- 全語料其餘長尾（bare_residual 256、partial_unrestored 158、
  expr_operand_lost 80、bare_var_ident 74 等，v37 口徑）未動。
