# 第三十四輪 A 路報告 — 敘述長尾與 unknown/family/call_indirect 殘項

日期：2026-12-31。工作目錄 `work_v34/a_statement/`。主程式未直接修改；
交付 patch 供主流程整合。樣本/runtime 只靜態分析，未執行。

## 交付

- `patch_decoder.diff`：unified diff，基線主程式 SHA-256
  `0e23540f063eb4c4cd78f9079a9e6e6dc159e2ff8d5298364cd99ca3a717b985`
  （v33）。套用後 SHA-256
  `c235530acd113f0c48d3fdcaffd3098fca7c48d2e1e88121c12d2b6a8e4b4527`。
  已在 `patch_test/` 以 `patch --dry-run -p1` 及實際套用驗證，
  結果與本路副本逐位元相同，語法檢查通過。
  套用方式：在 `vb1_decoder/` 目錄執行
  `patch -p1 < work_v34/a_statement/patch_decoder.diff`。
- `quant_v34a.json`：全 374 支同口徑量化（`quant374.py`，pool 4）。
- 本路副本 `vb1_decoder.py`、基線備份 `backup_v33_decoder.py`。

## 量化對照（同語料 374 支，`work_v33/quant_v33.json` 對照）

| 口徑 | v33 | v34A | 變化 |
|---|---|---|---|
| 全 374 | 588191/623274 = 94.37% | 588593/623278 = 94.44% | restored +402 |
| 全 353 | 571981/605620 = 94.45% | 572350/605624 = 94.51% | +369 |
| VB1（124 支） | 144890/177473 = 81.64% | 145057/177473 = 81.73% | +167 |
| VB2（123 支） | 209126/210421 = 99.38% | 209231/210425 = 99.43% | +105 |
| VB3（127 支） | 234175/235380 = 99.49% | 234305/235380 = 99.54% | +130 |
| 主 31 VB3 | 99.94% | 99.97% | +6 |
| desync | 0 | 0 | — |
| errors | 0 | 0 | — |

- 逐支退步：**0 支**（restored 下降或 desync 增加者皆無）。
- 改善 71 支，合計 +402。前列：DAEDALUS +38、JREHomeInventory +34、
  DIGITIZE +31、CDPROW +29、TicTacDrop +22、Parsec +18、Empire15 +18、
  Einstein +12、WealthPartner +10、ROUTE1 +10、LottoWin/CripForWindows
  +8、Quick10/BLACKOUT/CRIBBAGE/ACCIS +7、3DXWD.EXE 等 +6。
- 分母變化僅 1 支：Parsec statements 2078 → 2082（+4）。根因是
  operand 長度修正（見下）：舊版把第二 operand（field desc）誤解為
  token，敘述邊界錯位吞併；修正後多切出 4 句真敘述，restored
  同步 +18，非灌分（分母變大、分子增幅更大）。
- reasons 變化（374 支口徑）：
  - `call_indirect_unresolved` 93 → **0**
  - `partial_unrestored`（VB1）235 → 88
  - `family` 105 → 37
  - `expr_operand_lost` 115 → 48
  - `unknown` 81 → 30
  - `comment_only` 32446 → 32426（VB1 未還原註解轉為可還原敘述）
  - `underflow:binop` 28 → 22、`underflow:mid` 37 → 33、
    `underflow:array_idx` 32 → 28、其餘 underflow 小項歸零多項
  - `explicit:DATE_SET_GUESS` 0 → 4、`explicit:DISPATCH_84_GUESS`
    16 → 17（Tier B 明標，不計 restored）

## 實質修正（皆有靜態 handler/上下文證據）

1. **call_indirect 全解（93 → 0）**：`_vb23_id2_indirect_map` 的
   `known` 漏收 `desc_owner`（模組表/chain 定錨的程序描述子）。
   `proc_recs` 判準要求 w7 低 byte == 0x34，漏收 0x74/0xb4 型
   （DIGITIZE desc 824、DAEDALUS 小 slot 目標、Measures11 desc 2168）。
   窄修：`known |= desc_owner`，不放寬全域 proc 掃描判準。
   DIGITIZE 48、DAEDALUS 38、Measures11 4、S-pairs 2、Subliminal 1
   全數解析。
2. **VB2 陣列元素族 operand 誤解（Parsec family 29 根因）**：
   `call 0x63f9` 的 handler 讀 2 個 operand `[dim, desc]`，模擬器
   call 掃描遇 `xchg` 中斷只計 1 個，desc 被誤解為下一 token 連鎖
   錯位。對 9 個 handler 以 `VB2_OVERRIDE` 訂正 oplen=4 並命名：
   0x64A3 LOAD_ARRAY_ELEM_TYPED、0x64E7 LOAD_ARRAY_ELEM_STRING_B、
   0x6594 STORE_ARRAY_ELEM_VARIANT_C、0x65C2 STORE_ARRAY_ELEM_CURRENCY、
   0x65EC STORE_ARRAY_ELEM_DOUBLE、0x666B STORE_ARRAY_ELEM_STRING_B、
   0x669B LOAD_ARRAY_ELEM_ADDR_C、0x66B3/0x66C2 fixed-string 欄位
   load/store（專屬 step 分支，渲染 `base(idx).field_string_xxxx`，
   欄位真名不在 exe，以 desc 身分名呈現）。
3. **BLACKOUT 本機物件預設屬性**：0x4A20/0x4A89 GET/SET_PROP_DESC_LOCAL
   （lods desc、本機 frame 物件解析、dispatch ax=8/12），專屬 step。
4. **WealthPartner**：0x027F/0x03F9 陣列元素 load 本體命名；
   Currency 比較族 0x3B2A/0x3B3E/0x3B51/0x3B63/0x3B76/0x3B87 的
   transform（neg/cmc/sbb、neg/sbb、dec/sar、sar/not、sar、neg/sar）
   與 VB3 已定案 CURRENCY_EQ/NE/LE/GE/LT/GT_CMP 逐一相同，據此命名
   （非猜方向）；0x5093 dispatch id63 標 DATE_SET_GUESS Tier B。
5. **expr_operand_lost 大宗**：
   - VB3 0x7551 = INSTR_FN_4ARG（0x7535 InStr 三引數入口落入本體，
     cx=4；CDPROW 29、CripForWindows 8、WQB200 2 全解）。
   - VB3 0x3B92 誤名 LOG_FN 更正 FPOW_SINGLE（fxch + dispatch id150
     冪運算；3DXWD 距離公式、CRIBBAGE/SECURE 2^16 形全解）。
6. **VB2 小宗**：0x35DE TYPE_DESC_65、0x391A NOT_LONG、
   0x40F6 VARIANT_XOR、0x4251 CASE_TEST_VARIANT_EQ、0x4FC7 TIME_FN、
   0x6ABB LIKE_OP（Like 運算子，`"*]*"`/`"*.LDF"` 語境）。
7. **VB3 小宗**：0x00FE/0x003C/0x01BD 陣列元素 load/store 本體、
   0x2A69 POINT_FN + 0x4000 MARK_POINT_B、0x43FC CASE_TEST_VARIANT_EQ、
   0x538D DISPATCH_84_GUESS（Tier B，step 補彈引數）、
   0x5393 DATE_SET_GUESS（Tier B）。
8. **VB1 partial（235 → 88）**：
   - DOUBLE_SMALL 補 7/9/10（vbrun100 seg2 常數表 2,3,…,10；
     handler fild cs:[0x2B97/0x2B9B/0x2B9D]）。
   - 0x2348 全域 Long 載入、0x28A0 字串變數載入加入 LOAD_EXTRA。
   - NOW_DOUBLE 0x16C3 push `Now`；日期部件 0x1699–0x16BC 以中性名
     `date_part_<ax>(...)` 渲染（部件名順序未定案，不猜名）。
   - 0x2C65 inline Single 字面（flds es:[si]）。

## 驗證

- 子集 20 支受影響樣本改前/改後對照（`subset.py`）：全數改善或持平，
  desync 0。
- 全 374 量化如上，逐支退步 0。
- `test_decoder.py`（副本路徑調整版 `test_decoder_v34a.py`）：
  **254 PASS / 0 FAIL**（ALL PASS）。
- `test_samples.py`（副本路徑調整版 `test_samples_v34a.py`）：
  **215 PASS / 0 FAIL**（ALL PASS）。
- GUI 未改、未測（本路只動 decoder，慣例）。

## 計數誠實拆分

- 實質修正：上述 8 類，restored +402（71 支）。
- Tier B 推定（不計 restored）：DATE_SET_GUESS 4 處
  （WealthPartner 3、SuperClock13 1）、DISPATCH_84_GUESS 新增 1 處。
  dispatch id63 = Date 指派、id84 身分皆未證，僅明標。
- 跳過待證據：見未解清單，未以推定充數。

## 未解（維持明標，不灌分）

- family 殘 37、unknown 殘 30、expr_operand_lost 殘 48
  （WinFin25/28、WealthPartner Variant 多項式/年金形殘留模型未定案；
  FS.EXE far base array elem 渲染、Ultima21 GET_PROP_IDX_D operand）。
- VB1 partial 殘 88：REDIM_ARRAY_DESC/DESC_ACCESS、
  DECL_CALL_CLEANUP IsError 形、LOAD_ADDR_FAMILY 未還原註解形等。
- bare_var_ident 72、bare_residual_unconsumed 122、
  bare_array_fragment 58、spurious_literal 36、exit_ambiguous 52：
  清理敘述/邊界模型，跨 BOS 延續與遺失難區分，未動。
- underflow:mid 殘 33、underflow:array_idx 殘 28（PGTW 前敘述索引形）、
  GroceryManager Select 左值 FCMP 形。
- dispatch id63/65/84 身分、VB3 0x539F/0x53A6/0x540D/0x52A3/0x7759/
  0x32DB/0x70D2 等單次 unknown、VB2 0x5352（Print 項目疑）、0x27CC。
- VB3 fixed-string desc 對應形、VB2 0x6529/0x6560（call 0x63F4
  未命名 handler）未查。
- 既有未解不變：IDE 實開、完整簽名、Declare Alias、WinLite、
  z-order、VB2/VB3 真名不在 exe、Windows 真機 GUI 未測。
