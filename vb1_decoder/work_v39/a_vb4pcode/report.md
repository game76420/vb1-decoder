# VB 解碼器第三十九輪 A 路：VB4 16-bit p-code 核心

日期：2026-12-31。工作區：`work_v39/a_vb4pcode/`。樣本、runtime 只靜態分析，未執行；公開交付不含樣本/runtime。

## 結論

- VB4 p-code 已由骨架進到實解：11 支真樣本共 604 個 proc thunk，589 個 resolved 程序（97.5%），15 個 unresolved thunk，resolved 程序 desync 0。
- resolved 程序內 token 46,752，proven-oplen 46,734（99.96%），inferred-oplen 18。**此為 token 對齊率，不是敘述還原率。**
- 語意分級（resolved 程序內 token）：證實 36,086（77.2%）、推定 10,106（21.6%）、未知 560（1.2%）。推定與未知不計入 restored。
- 偽 Basic restored 129/1,041（12.4%）。口徑：以 BOS `0x0f92` 切分敘述段（首段 prologue 亦計），段內非 BOS token 必須全 proven-oplen 且語意證實、渲染無 stack underflow/未知 flush 才計 restored。此口徑偏嚴：BOS 稀疏的程序整段只算 1 敘述，任一推定 token 即整段不計；不可與 VB1–VB3 敘述嚴格口徑直接比較。
- 無 runtime 時以 embedded oplen 表解碼，11 支合計與 runtime-live 完全相同（見 `quantify_vb4.json` 的 `embedded_check_totals`）。

## 量化表（正式 API `analyze`，runtime-live）

| 樣本 | thunk | resolved 程序 | unresolved | desync 程序 | token | proven-oplen | 語意證實 | 語意推定 | 語意未知 | restored/敘述 | 完成度估計 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| QUOTEDAY | 16 | 16 | 0 | 0 | 591 | 591 | 461 | 129 | 1 | 2/16 | 65.1% |
| WORDADAY | 31 | 31 | 0 | 0 | 1,144 | 1,144 | 883 | 260 | 1 | 11/31 | 68.4% |
| APHVB423 | 37 | 37 | 0 | 0 | 3,656 | 3,656 | 2,733 | 885 | 38 | 39/230 | 65.3% |
| RUMMY516 | 191 | 188 | 3 | 0 | 15,099 | 15,097 | 11,905 | 3,065 | 129 | 13/239 | 63.9% |
| GINRUM16 | 209 | 203 | 6 | 0 | 17,003 | 17,001 | 13,464 | 3,385 | 154 | 16/254 | 63.9% |
| TDEMO40 | 19 | 19 | 0 | 0 | 1,807 | 1,807 | 1,450 | 353 | 4 | 0/19 | 63.5% |
| T1VB416 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0 | 16.5% |
| T2VB416 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0 | 16.5% |
| fishoot | 3 | 3 | 0 | 0 | 1,670 | 1,656 | 836 | 740 | 94 | 0/3 | 58.8% |
| ctltk16 | 36 | 35 | 1 | 0 | 1,840 | 1,840 | 1,419 | 372 | 49 | 36/145 | 66.4% |
| SETUP1 | 58 | 57 | 1 | 0 | 3,942 | 3,942 | 2,935 | 917 | 90 | 12/104 | 64.1% |
| **合計** | **604** | **589** | **15** | **0** | **46,752** | **46,734** | **36,086** | **10,106** | **560** | **129/1,041** | — |

口徑注意：token/敘述分母僅 resolved 程序；unresolved thunk 不計入分母。表單 56、控制項 1,260 與 v38 一致。

完成度估計組件（每支樣本）：程序切分（resolved/thunk，權重 0.15）、token 對齊（proven-oplen/token，0.20）、token 語意命名（證實語意/token，0.15）、型別/BOS 分類 0.5（0.10，BOS 已分類、型別系統未全解）、描述子/符號對應 0.5（0.15，descriptor 已定位、名稱/事件綁定未解）、呼叫/Declare 0.4（0.10，call 已解、目標身分未解）、偽 Basic 還原（restored/敘述，0.15）。v38 的 15.5% 為容器/表單口徑，本輪百分比口徑已變，不可直接視為同一指標的增幅。

## 證據

- `VB40016.DLL` seg4（54,482 bytes）為 interpreter handler 段；`PROCCALLENGINE` ordinal 186 在 seg4:0xe4d、`METHCALLENGINE` ordinal 199 在 seg4:0xe40。入口以 `ax`=descriptor offset、`dx`=segment selector（載入 patch）、`si=ax-WORD[ax+4]`、`cx=WORD[ax+2]` 做 frame 檢查，最後 `add si,2; jmp [si-2]`。故 p-code stream 為 `[ax-WORD[ax+4], ax)`，token 是 seg4 handler near offset（direct-threaded），NEXT 樣式 `add si,N; jmp WORD PTR [si-2]`（`ff 64 fe`）在 seg4 共 433 處。
- proc thunk stride 0x16：`b9 cx 3d33c9 b8 ax ba dx ea ptr 00*5`。descriptor 驗證：`WORD[ax-2]=0x1069`（ExitProc）、`WORD[ax]` ∈ {4,8,…,28}、`WORD[ax+6]` ∈ {22,26,…,50}、`0<WORD[ax+4]<=ax`，且跨 movable segment 候選唯一才 resolved；不唯一/無候選明標 unresolved，不猜 segment。
- operand 長度由 handler 符號模擬 SI 推進 `(const, coeff)` 推導（advance = const + coeff×operand_word0，oplen = advance−2）；有 runtime 時 live simulation，否則用由 VB40016.DLL 靜態模擬產生的 embedded 表（313 個已觀察 proven token）。branch token `0x1474/0x147c/0x148b/0x3d79` operand 為 signed branch offset，線性 oplen=2。DP tiling 由 proc end 往回最大化 proven token；只有無 proven candidate 時才允許 inferred oplen。
- 語意表逐項分證實/推定：證實為 handler 反組譯直接支持的行為（load/store/call/branch/字面值/清理/算術比較等）；推定為精確 Basic 語意或身分未定案者（如 `0x4110` 參數準備、`0x158b` runtime far call 函式身分、Variant 轉換家族）。未知 token 逐行 `partial` 註解並 flush stack。
- 字串字面值 `0x32c8`：operand 為 `[total, len, 0, string...]`；Variant String `0x3308`：`[total, frame_off, len, 0, string...]`，多例對照證實，偽 Basic 直接還原字串內容。

## GUI / 匯出

- VB4 程序以 `VB4_pcode_segN` 模組、`proc_segN_xxxx` 程序節點呈現，`pseudo_basic` 鍵與程序名一致，偽 Basic 分頁點選即顯示實解敘述（已以 `pseudo_for_proc` 驗證 QUOTEDAY 最大程序 330 token 的實解內容，含字串字面值、If/GoTo 標籤、local 身分名）。
- GUI 總覽新增 VB4 p-code 行：thunk/resolved/unresolved/desync、proven-oplen、語意證實/推定/未知（resolved 程序內口徑）。
- 專案匯出新增 `VB4_pcode.bas`：實解偽 Basic 以註解附上，明標程序名/簽名/member 名未解、不可直接編譯；IDE 實開未測。

## 回歸

- 以工作區副本跑 `test_decoder.py` 全套（路徑調整版 `regression_test_decoder.py`）：254 PASS / 0 FAIL，ALL PASS（含 VB1 rodent、VB2/VB3 樣本）。
- `test_gui.py` 邏輯測試（`regression_test_gui.py`）：72 PASS / 0 FAIL；UI 測試因無顯示環境 SKIP（明標，未宣稱通過）。
- VB4 改動未碰共用 `insn_len`（VB4 模擬器內部 fallback），降低 VB1–VB3 回歸風險。

## 未解

- unresolved thunk 15：T1VB416/T2VB416 各 2（descriptor 變體，stream 結尾 word 為 `0x14a7` 而非 `0x1069`，`[ax+6]` 亦不合常規，不硬解）；RUMMY516 3、GINRUM16 6、ctltk16 1、SETUP1 1（descriptor 候選不唯一或無候選）。
- inferred-oplen 18 token：RUMMY516 2、GINRUM16 2、fishoot 14（含 `0x25ea` 等 dispatch continuation handler 模擬未達 NEXT）。
- 語意推定 10,106 token、未知 560 token（166 distinct 左右）：最大推定項為 `0x4110` 參數準備（2,142）、`0x158b` runtime far call（972，函式身分待對照 relocation/ordinal）、`0x1869` CSng、`0x3956` fstp Single、`0x491c` runtime helper。
- 程序名、簽名、事件綁定、local/global/member 真名、call 目標身分、descriptor 欄位完整語意（`[ax]`、`[ax+2]`、`[ax+6]` 與參數/frame 的精確對應）未解；偽 Basic 以身分名（`local_xxxx`、`global_xxxx`、`member_xxxx`、`vtable_xxxx`）標示，非原名。
- 敘述切分僅靠 BOS `0x0f92`，BOS 稀疏程序的 restored 口徑偏嚴；結構化 If/For、Select Case 等高階結構未還原（目前為 If…GoTo/Label 形）。
- Windows 真機 GUI、VB4 IDE 實開匯出專案未測。

## 交付檔案

- `patch_decoder.diff`、`patch_gui.diff`（相對 v38 主程式，`git diff --no-index` 產生）
- `quantify_vb4.py`、`quantify_vb4.json`（量化腳本與結果，含 embedded 對照）
- `report.md`（本檔）
- 研究腳本：`probe_procs.py`、`handler_sim.py`、`probe_decode.py`、`collect_tokens.py`、`disasm_tokens.py`、`token_freq.json`、`oplen_table.json`、`unknown_tokens.json`
- 回歸：`regression_test_decoder.py`、`regression_test_gui.py`、`regression_decoder.log`、`regression_gui.log`
