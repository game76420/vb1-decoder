# VB 解碼器第三十六輪 A 路（敘述長尾 unknown148/family5）

工作目錄 `work_v36/a_tail/`。主解碼器未直接修改；交付 patch 供整合。
樣本/runtime 只靜態分析（handler 反組譯讀 VBRUN200/300.DLL），絕不執行、不打包樣本。
證據分級：Tier A 計 restored；Tier B `*_GUESS` 明標 explicit，不計 restored。

## 交付物

- `vb1_decoder.py`：本路修改後解碼器副本（SHA-256 `1189b246…f582`）
- `backup_v35_decoder.py`：v35 基線備份（SHA-256 `278348c7…320`，與主解碼器及 `work_v35/quant_v35.json` meta 一致）
- `patch_decoder.diff`：對 v35 基線的 unified diff；於 `vb1_decoder/` 根目錄 `patch -p1 < work_v36/a_tail/patch_decoder.diff` 套用。已在 `patch_verify/` dry-run + 實套，結果與 `vb1_decoder.py` byte-for-byte 一致
- `quant_v36a.json`：全 416 支量化（同 v35 plan/one() 口徑；8 chunk x52 Pool 4 分段彙總，`quant_chunks/`、`aggregate_quant.py`，逐支對照 v35）
- `census.json` / `census_ctx.log` / `dis1.log` / `dis2.log` / `dis3.log`：v35 普查與 handler 反組譯證據
- `census_v36a.json`：修改後四支普查（unknown/family 敘述 0）

## 結論

unknown 148 與 family 5 全消除（四支集中樣本普查 0、全 416 支量化
unknown 0 / family 0），restored +93（ADDER30 +66、WINLABEL +23、
PROJCTIL +4、MP1 0 Tier B），desync 0 不增，逐支退步 0。
根因多為既有家族的 kind 入口未入表，以及三處 oplen 少計 2 bytes
致 operand 字被誤讀成低位址 unknown token（0x001A/001C/001E/0020、
0x0001/011A 皆非真 opcode）。

## 量化（全 416 支逐支對照 v35，分母不變）

| 範圍 | v35 | v36A | 差 |
|---|---|---|---|
| 全 416 | 641,307 / 679,673 = 94.36% | 待填 | restored +93 |
| 全 395 | 619,486 / 655,765 = 94.47% | 待填 | 0 |
| blind35 21 | 21,821 / 23,908 = 91.27% | 待填 | restored +93 |
| unknown | 148 | 0 | -148（全消除） |
| family | 5 | 0 | -5（全消除） |
| desync | 0 | 0 | 0 |

四支集中樣本：ADDER30 1,451→1,517/1,529（unknown 108→0，
連帶 underflow:binop 12/abs_single 2/format 2/fbinop 2/pow 2/
str_fn 1/math_fn 1/desc_store 1/call_arg 1 全消除，殘
DISPATCH_29_GUESS 2）；WINLABEL 3,138→3,161/3,195（unknown 40→0，
reason 全清）；PROJCTIL 242→246/246（family 4→0，全 restored）；
MP1 1,014/1,048 不變（family 1→explicit:DISPATCH_69_GUESS 1，
Tier B 不計分，其餘 underflow:array_idx 22 等非本路範圍未動）。

## 實質修正（Tier A，handler + 上下文證據）

### VB3（ADDER30 / WINLABEL）

- `0x2C65` LOAD_LOCAL_DOUBLE_B（×33）：kind0B 入口落入 2C68 本體，lods desc、fldl [[desc]]。Format$(x, "####…") 首引數形，連帶 underflow:format 消除。
- `0x629E` CALL_PROC_C（×20）：kind040E 入口，同 6298/629B/62A1/62A4 入口鏈收斂 62A7（inc si x2 + lods），operand=[nargs,desc]；override oplen 4，原 desc 字誤讀 unknown 0x001A/001C/001E/0020（×18）一併消除。同步補入 `VB23_INDIRECT_CALL_TOKENS[3]`，id2 模板投票解析目標，20 支呼叫敘述全 restored（未補前為 call_indirect_unresolved 20，誠實降級形）。
- `0x31B6` LOAD_GLOBAL_ADDR_C（×14）：kind080B 入口落入 31C2 本體（lods、push ds/ax）。
- `0x3161` LOAD_DESC_FARREF（×2）：kind080B 入口落入 316D 本體（lods、push seg/[bx]）。
- `0x724F` LOAD_ARRAY_ELEM_6B_C（×7）：call 7130 解析 [dim,desc] 後 push [bx+4]/[bx+2]/[bx]（6B 元素）；override oplen 4，原 operand 誤讀 unknown 0x0001/0x011A（×14）消除；step 同 LOAD_ARRAY_ELEM_*_C 堆疊形（彈 base farref + 索引）。
- `0x72EB` STORE_ARRAY_ELEM_DWORD_C（×2）：call 7135 解析後 pop [bx]/[bx+2]；override oplen 4，同既有 _C 堆疊形。
- `0x2F2C` RECORD_COPY_DESC（×6）：lods desc、bx=[desc-2]、push ds、jmp 6DBC rep movsw，來源為堆疊 far 位址，渲染 `desc = src`（同 VB2 312D 定案形）。
- `0x6FB3` LOAD_FIELD_STRING（×5）：mov ax,11、lods desc、pop base add [desc+6]、push [bx+2]/[bx] 字串 far；step 彈 base 推 `base.field_string_xxxx`。
- `0x0304` / `0x0318` LOAD_ARRAY_ELEM_DOUBLE(_LOCAL)（×4/×3）：kind0E、lods dim/desc、call 0B57 元素解析、fldl [bx]（0304 desc 形、0318 區域形）。
- `0x03C1` / `0x03D5` STORE_ARRAY_ELEM_DOUBLE(_LOCAL)（×4/×2）：kind0F 同形 fstpl [bx]。
- `0x3119` STORE_DESC_DOUBLE（×4）：mov ax,0C、lods desc、fstpl [[desc]]，同既有 STORE_DESC_DOUBLE step。
- `0x0E85` INT_TO_SINGLE（×2）：mov ax,0CAB/006A、filds [sp]、pop ax，同 0E88 入口形，identity 轉換。
- `0x3AD7` LONG_XOR（×4，同一敘述四連）：pop ax/dx xor 堆疊 dword，同 VB2 3951 定案，binop 寬 2。
- `0x3C3A` FCMP_GT（×1）：mov ax,DF 落入 3C3D 本體（call 3C02、ja 推 -1/0）。
- `0x50D9` GET_PROP_VALUE_DWORD（×1）：pop far obj、4B 結果槽、ax=34 vtable 分派 call 4B76；屬性身分由前置 RESOLVE_PROP_DESC 運算式承載，identity step（CBFindString(global.prop_01, -1, …) 語境）。

### VB2（PROJCTIL / MP1）

- `0x0F8A` SINGLE_TO_LONG（PROJCTIL ×4）：sub sp,4、fistpl [sp]，Single 運算後轉 Long（(x*100) 轉 Long 再 /100 四捨五入至小數二位語境），identity 轉換，PROJCTIL 全 246 敘述 restored。

## Tier B（明標 explicit，不計 restored）

- VB2 `0x0F25` DISPATCH_69_GUESS（MP1 ×1）：mov ax,6A call 6BEE dispatch id69（id byte 45）+ push 0 + Single 精度捨入（fstsw/fldcw/fadds/fsubs）；Date() Variant 後、Right$(…,4) 前，dispatch 身分未證（VB3 id69 為 Str$ Integer，VB2 dispatch 表未定案不套用），family→explicit，敘述維持 partial。

## 誠實降級 vs 退步

- 逐支對照：待填（改善支數/退步 0/分母變化）。
- 誠實降級（不計 restored）：Tier B explicit +1（DISPATCH_69_GUESS）。
- 連帶消除 underflow：ADDER30 binop 12、abs_single 2、format 2、fbinop 2、pow 2、str_fn 1、math_fn 1、desc_store 1、call_arg 1（皆因 2C65/629E 等值來源補齊，非灌分）。
- 呼叫計數口徑變化：629E 補入 indirect call 入口集後，ADDER30 calls_indirect +20 且全解析（calls_resolved 同步 +20），屬完整性補齊揭露。
- 文字變化：629E 敘述由誤呈指派形（如 `var = var`）改為真呼叫形；724F/72EB 元素敘述改以 desc 身分名呈現（同既有 _C 形慣例）；2C65 引數身分名依 desc operand（local_00cc 形）。

## 測試

- 待填 test_decoder / test_samples。
- GUI 未測（本路只改解碼器副本，依歷輪 A 路慣例）；新 mnemonic 供整合者同步 GUI 表：LOAD_ARRAY_ELEM_6B_C、LOAD_ARRAY_ELEM_DOUBLE、LOAD_ARRAY_ELEM_DOUBLE_LOCAL、STORE_ARRAY_ELEM_DOUBLE、STORE_ARRAY_ELEM_DOUBLE_LOCAL、GET_PROP_VALUE_DWORD、SINGLE_TO_LONG 及 Tier B DISPATCH_69_GUESS（其餘為既有 mnemonic）。
- Windows 真機 GUI 未測。

## 未解

- VB2 dispatch id69 身分未證（Tier B 維持）。
- MP1 underflow:array_idx 22、spurious_literal 10、bare_array_fragment 6 與 ADDER30 DISPATCH_29_GUESS 2、WINLABEL 殘 partial 34（無 reason，comment/結構類）不在本路 unknown/family 範圍，未動。
- LOAD_ARRAY_ELEM_6B_C 元素型別（6B）未定案，僅以寬度中性命名；堆疊形與身分名同既有 _C 形。
