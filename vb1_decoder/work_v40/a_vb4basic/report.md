# VB 解碼器第四十輪 A 路報告：VB4 偽 Basic restored＋結構化 If/For（與 B 合併）

工作區 `work_v40/a_vb4basic/`。原 A 路代理中斷，本路接手盤點其副本、
量化、並以 `work_v40/stage_test/`（C/D/E/F/B 已套）為基底手動合併。
**合併結果：`merged/vb1_decoder.py`＋`merged/vb1_gui.py`（gui＝stage 版，
A 未改 gui），整合者可直接以 merged 兩檔取代 stage_test 同名檔。**
主程式未動、未打包、未改版號；樣本/runtime 只靜態分析、未執行。

## 1. A 中斷成果盤點

- `vb1_decoder.py` 副本相對 `backup_v39_decoder.py`：7 hunks、+820 行
  （35,381→36,201 行），即 `patch_decoder_raw.diff`（＝本路
  `patch_a_only.diff`）。`vb1_gui.py` 與 v39 逐位元相同（未改）。
- `render_v40.py.txt`（805 行：`_vb4_structure`/`_vb4_try_select`/
  新 `_vb4_render_proc`）與 `semantics_v40.py.txt`（251 行：
  `_VB4_SEMANTICS.update`＋param_prep/set_obj/variant_assign/
  runtime_call/binop/convert 形狀表）**均已完整整合進 A 副本**
  （逐字包含驗證），不是半成品。
- 證據檔：`handlers_*.txt` 共 4,203 行 VB40016 seg4 handler 靜態
  反組譯（proven_stack/inferred/unknown 分檔）、`probe1_blockers.py`
  （BOS 段阻擋 token 統計）、`probe2/3_reloc*.py`（runtime reloc/
  export 探針）、`disasm_*.py`。原 A 無 report/量化，本路補齊。
- A 內容：語意表 202→284 token（證實 69→250、推定 133→34）；
  修正 v39 誤標（0x3956/3968 非 store local、0x4025 peek 非 pop、
  0x4006 Set global 非 load、0x46c2 為 `<>` 非 `=`、0x161e 無結果
  push 等）；render 改 stack 項目帶 byte 尺寸、call 以 arg_bytes
  消費、子敘述口徑（stack 清空切分）與 BOS 嚴口徑並列；
  結構化只轉可證等價的 forward If/Else、Do While（head 出口＋尾
  GoTo 回跳）、For/Next 配對（frame 相同）、Select Case（同運算式
  `=`/範圍鏈），其餘保留 GoTo/Label 並計 retained。

## 2. 合併方式與衝突裁決（`merge_build.py` 可重現）

基底 stage_test，套入 A 語意 update＋結構化 render，並把 B 功能
移植進 A render：簽名 header/footer（Sub/Function＋回傳型別）、
參數名（`lname`，bp+10/14…）、`call_stats`、call_far 身分
（import/wrapper/native/unresolved，未解 mark_bad）、vtable/call_this
IID、call_method。analyze_vb4 agg/totals 加 A 結構化/子敘述計數，
wrapper 程序另列 `wrapper_structured_*` 等，不混入 thunk 口徑。

衝突裁決（證據較強者）：
- 0x1670：B 證實 `call_method`（current-object method），A 未改
  v39 `call` → 用 B，render 兩 kind 同分支。
- 0x161e call_this：A handler 證據無結果 push（di=0x1623 直接
  `add si,6` 跳下一 token），B render 有 push → 用 A（不 push），
  IID 計數保留。
- param_prep：A 逐 token dest/src 形狀（Set local/stack dest、
  pop/peek），B 簡化 push ByRef → 用 A。
- 0x464f：A `obj_obtain_local` 形狀＋B 精確措辭「Set local =
  current object 經 runtime helper」。
- 0x3deb/0x436c/0x3956 等：A kind（variant_copy_push/
  variant_assign/float_to_single）覆蓋 B kind，行為等價、A 形狀表
  較完整；B exit token（0x1032/103f/104a）、簽名/描述子/事件命名
  全保留（A update 不覆蓋）。
- **arg_bytes 對齊（本路修正）**：A 原版把 arg_bytes 精確對齊失敗
  計入 seg_bad 否決 restored，是 v39/B 口徑外的新增條件，且
  mismatch 分布 want−got=+4 佔多數（vtable/method arg_bytes 含
  隱含 this 指標 4 bytes，不在表達式 stack 上；如 Click handler
  want4/got0）。合併版：call 消費扣隱含 this 4 bytes；對齊失敗
  只計 `vb4_assembly_mismatches` 診斷（thunk 3,891→435），
  restored 回到 BOS 嚴口徑（段內全 proven-oplen＋語意證實＋渲染
  無 underflow/未解身分；推定不計）。A 單獨同口徑重算 841/1,041
  （原版含對齊否決 383/1,041，兩數字都列、不混算）。

## 3. 量化（舊 11 支四方對照；`quantify.py`→`quantify_v40a.json`）

| 項目 | v39 | A 單獨 | B 單獨 | 合併（stage+A） |
|---|---|---|---|---|
| thunk resolved | 589/604 | 589/604 | 600/604 | **600/604** |
| token（thunk 程序） | 46,752 | 46,752 | 50,439 | 50,439 |
| proven-oplen / desync | 46,734 / 0 | 46,734 / 0 | 50,421 / 0 | 50,421 / 0 |
| 語意證實/推定/未知 | 36,086/10,106/560 | 46,087/515/150 | 45,839/3,878/722 | **49,611/601/227** |
| restored（BOS 嚴口徑） | 129/1,041（12.4%） | 841/1,041（80.8%）* | 587/1,232（47.6%） | **949/1,232（77.0%）** |
| 子敘述 restored | — | 4,905/5,479* | — | 5,542/6,253 |
| 結構化 If/Else/Do/For/Select | — | 717/127/4/5/21 | — | **770/130/4/5/22** |
| retained GoTo / If-GoTo | — | 303 / 249 | — | 346 / 294 |
| assembly mismatch（診斷） | — | 420* | — | 435 |

\* A 同合併口徑重算（見 §2）；A 原版含對齊否決 restored 383/1,041、
子敘述 3,983/5,614、mismatch 3,891。分母變化：B 多解 11 支 thunk，
statements 1,041→1,232、token 46,752→50,439，不直接比絕對增減。
stage 單獨（C/D/E/F/B）VB4 數字與 B 相同（props_named 6,151 為
E 路增益，合併保留）。

wrapper（B 新分母，合併後）：950 支、token 162,384、語意
157,344/1,752/3,288（B：139,847/16,767/5,770）、restored
1,566/2,294、子敘述 22,329/28,001、結構化 If/Else/Do/For/Select
3,598/688/2/54/54、retained GoTo 1,579。B 其餘增益全保留：
描述子證實 835/9/9、事件命名 446/0/0、簽名 1,550/1,554、
call_far 身分 1,537/5,447/897/0、method call 6,663、vtable IID 9,160。

VB4 新盲測 6 支（`f_blind/sources.json` vb_version=4：CTR-TEXT、
LONGDISS、MIDIIN1、ADDIN2、MCI、SAMS）：

| 項目 | stage（B） | 合併 |
|---|---|---|
| thunk resolved | 128/131 | 128/131 |
| token / proven-oplen / desync | 8,815 / 8,815 / 0 | 8,815 / 8,815 / 0 |
| 語意證實/推定/未知 | 8,015/513/287 | **8,474/160/181** |
| restored（BOS） | 78/179（43.6%） | **113/179（63.1%）** |
| 子敘述 restored | — | 616/913 |
| 結構化 If/Else/Do/For/Select | — | 115/24/0/0/4 |
| retained GoTo / If-GoTo | — | 31 / 17 |

## 4. 回歸

- `test_decoder_merged.py`（B 路測試副本，`sys.path` 改指 `merged/`，
  樣本路徑相對本目錄同 B 路）：**254 PASS / 0 FAIL**
  （`regression_decoder_merged.log`）。
- `test_gui_merged.py`（同法指 merged）：**72 PASS / 0 FAIL**，
  UI 測試無顯示環境 SKIP 明示。
- VB1–3 抽查主 31（`vb123_main31.py`，c_tail quant 口徑）：
  merged 與 stage 逐支相同 **42,401/46,496、desync 0、diff 0 支**
  （`vb123_main31.log/json`）；合併 diff 8 hunks 全在 VB4 區
  （stage 行 23134–25692），VB1–3 路徑未動。
- `patch_decoder.diff`（合併版相對 stage_test，8 hunks）套回
  stage 副本逐位元相同（`verify/patch_verify.log`）；
  `patch_a_only.diff`＝A 原版相對 v39（7 hunks）；
  `patch_gui.diff` 為空（merged gui＝stage gui）。

## 5. 未解（誠實列）

- 語意推定 601＋未知 227（thunk）、wrapper 推定 1,752＋未知 3,288，
  多為 inline data 與 helper 身分未解（runtime_call 只證實 stack
  效果、函式名未解，label 明標 runtime_xx）。
- arg_bytes size model 填充規則未定案：mismatch 435（thunk）
  另計診斷，不否決 restored；參數分組仍可能差 ±2/±6 bytes。
- 結構化 retained GoTo 346＋If-GoTo 294 未轉（不可證等價者保留）；
  Do While 只 4、For 只 5（Integer 型），Variant For/Do Until 等
  未證實不轉。
- T1/T2 變體 4 支 thunk、member 真名、native stub Declare 對應等
  B 路未解不變。
- Windows 真機 GUI、IDE 實開未測。

## 交付檔案

- `merged/vb1_decoder.py`、`merged/vb1_gui.py`（取代 stage_test 同名檔）
- `patch_decoder.diff`（相對 stage_test）、`patch_a_only.diff`
  （A 原版相對 v39）、`patch_gui.diff`（空）
- `quantify_v40a.json`＋各 `quant_*.json/log`、`quantify.py`、
  `merge_build.py`（合併可重現）、回歸 log、`sample_pseudo.txt`
