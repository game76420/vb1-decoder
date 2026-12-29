# VB 解碼器第二十七輪 D 路：Tier B 長尾＋表單九維度

## 結論先行

- 敘述：Tier B 長尾 16 類定案（handler 靜態反組譯＋語境雙證據），
  目標 22 支 restored 105,017 → 105,790 / 108,453（+773）；
  全 227 支 389,440 → 390,524 / 416,701（93.46% → 93.72%，+1,084），
  逐支無退步、desync 全 0。
- 表單（92 支同分母：forms 760、instances 14,080、visual 11,412、
  menus 2,532、pictures 1,327）：新鏡像九維等權證實 71.84% → 82.74%
  （pooled 76.81% → 82.11%）；保守口徑（排除本輪新子帶）維持 71.84%，
  兩口徑並列不擇高。上升只來自 menu 下拉狀態子帶（+2,022）與
  z 祖先/後代子帶（+2,080），其餘七維不變，不灌分。
- 重疊對 2,057（修前/修後相同；v26 C 報告 2,062 為整合前 rows，
  整合基線漂移 -5，非本輪成果）、文字溢出 276/5,527 = 4.99%
  （同模型，修前/修後相同）。兩者主體為設計疊放/設計裁切，
  未找到可安全修的真幾何錯誤，未改口徑壓低。
- 樣本/runtime/VBX 全程只靜態分析，未執行原版 exe/dll/VBX；
  未打包、未上傳、未改主程式。截圖為 Xvfb，非 Windows 真機。

## 基線與 SHA

- 基線 pkg_before = 主程式 v26 整合版：decoder
  `3bd6c43ba32d565eaf399177eef02cd5ab7024f3ca417eef5ad23080036b3e46`、
  GUI `da145b41947384242c204642ddcddb541d2a3708e6654636cd07d7cc970bd6c8`。
- 修後 pkg_after：decoder
  `c601a0a16581c3c55c528417e0fd17d3a0a7068555b1f8fe35f9d34954e59a60`、
  GUI `36e98f4484825d9b9eef9e3f081cfa4a7955a8ff95894d1fd35cdb98d3b73e40`。
- 表單修前鏡像 71.84% 與 v26 C 的 71.82% 差 +0.02pp 為整合漂移
  （coord 11,345→11,353 等），本輪前後對照一律以 pkg_before
  同鏡像為準。

## Tier B 長尾定案（實質修正）

handler 證據以 `dis_handler.py` 靜態反組譯 runtime 取得，語境以
`harvest_v27.py` 採集 partial 敘述核對；無雙證據者維持 Tier B 明標。

| 類別 | 定案 | 證據要點 |
|---|---|---|
| ON_ERROR_GUESS（VB2 0x1FC6/VB3 0x1FE2） | ERR_HANDLER_POP | handler cmp sp 錯誤鏈、pop 鏈、pop si；語境全在有 ON_ERROR_GOTO 程序的處理標籤前/程序尾清理 |
| LOAD_DESC_OBJECT_GUESS（VB3 0x4DEA） | LOAD_ARRAY_ELEM_OBJECT | operand=[dim,desc]，handler call 元素位址後 push far 物件；舊版不 push 致接收者錯位 |
| AL6F（VB2 0x5466/VB3 0x614D） | PRINT_ITEM_COMMA | al=0x6f，Print 多項目非末項逗號形 |
| VB2 0x53F7（al=0x70） | PRINT_ITEM_VARIANT_B | 同 VB3 0x60DE |
| VB2 0x1055 PRINT_DISPATCH_GUESS | COERCE_VARIANT_CURRENCY | handler pop tag 跳表；語境 Variant 元素 load 後存 Currency |
| VARIANT_LOAD_7570（VB3 0x7570） | LOAD_RECORD_VARIANT | handler pop far 位址、operand=記錄大小、push 0/size/tag3 |
| LODS_OP VB3 0x4FA6 | LOCAL_RELEASE | operand=bp 偏移、清槽、ax=0x14 dispatch 釋放；程序尾清理串 |
| Print frame 保留 | PRINT_ITEM_VARIANT*/SINGLE/DOUBLE 不清 gfx，PRINT_NEWLINE 才清 | 根因：`Print #1,"a";x;"b"` 中段清 frame 致 `?.Print`（GRAPHICS_FRAME_NO_OBJ 主因） |
| CASE_RANGE 運算式界限 | 界限皆 simple 且 Select 值非字面時建模 | Spades 形如 Case x+10 To x+11 舊版判 UNMODELLED；不合條件維持明標 |
| LOAD_ARRAY_STRING_GUESS（VB2 0x0523/0x0543、VB3 0x050E/0x051E/0x0520/0x0523） | LOAD_ARRAY_STRING | handler 元素位址＋字串 dispatch；VB3 0x73EF 維持 GUESS |
| DISPATCH_150（VB2 0x3A0C/VB3 0x3B92、VB3 0x4255） | FPOW_SINGLE / VARIANT_POW | fxch＋dispatch id150 冪運算，語境 x^2+y^2 |
| DISPATCH_13（VB2 0x6807） | INSTR_FN_4ARG | InStr(start,string1,string2,compare)，BioBase 47 例 |
| GRAPHICS_COORD_GUESS VB2 0x22F8 | GRAPHICS_COORD_32_H | di=0x32 座標對槽，同 0x22CD 族 |
| VARIANT_OP VB3 0x3B4E | CASE_TEST_VARIANT_EQ | ax=0xa6 Variant 比較 je push -1/0，Select Case 測試；0x43E8/0x43F9 維持 GUESS |
| FPU_CMP VB3 0x5170 | ARG_FRAME_STORE_B | call 0x5204 tag 表分派引數框存入 |
| AL75 VB3 0x6045 | PRINT_ITEM_INT_SEMI | al=0x75 分號路徑，MultiLabel 26 例 |

誠實轉換揭露（不灌分）：

- ERR_HANDLER_POP/LOCAL_RELEASE 單 token 清理敘述依既有 guard
  多轉 comment_only/spurious_literal/bare_var_ident（如 GradeBook
  ON_ERROR 39→0 但 spurious_literal 9→39），restored 增益小，
  不宣稱該類全數 restored。
- LOAD_ARRAY_ELEM_OBJECT 索引含 ? 時轉 placeholder_operand
  （WordsearchMania 17→34），誠實降級。
- GRAPHICS_COORD_32_H 在 Hurri101 使 explicit guess 41→0 但
  expr_operand_lost 18→58（巢狀陣列 load 殘差既有問題），
  restored 僅 +1；GroceryMgr200 expr_operand_lost 32→33。
- CalendarMaster/FONTMAN/IconRmbr/CtDiskCopy 目標支 restored 不變
  （定案敘述仍有其他 partial 原因），逐支無退步。

## 敘述量化

- 目標 22 支（`quant_target.py`，對照 `quant_before.json` =
  v26 全量基線同 SHA）：105,017 → 105,790 / 108,453（+773），
  desync 全 0，逐支 restored 無退步。明細見
  `quant_target_after2.json`。
- 全 227 支（`quant_v27.py`，Pool 2，`quant_after.json`）：
  all227 389,440 → 390,524 / 416,701（93.46% → 93.72%，+1,084）；
  all206 368,076 → 369,118 / 394,011（93.42% → 93.68%，+1,042）；
  main31 42,263 → 42,275 / 46,461（90.96% → 90.99%）；
  v26 新盲 21 支 21,364 → 21,406 / 22,690（94.16% → 94.34%）；
  desync 全 0、逐支 restored 無退步（227 支逐支比對）。
- all227 reason 增減：LOAD_DESC_OBJECT_GUESS 224→0、
  ON_ERROR_GUESS 178→0、CASE_RANGE_UNMODELLED 169→1、
  AL6F 120→0、VARIANT_LOAD_7570 110→0、DISPATCH_150 82→0、
  GRAPHICS_COORD 78→0、DISPATCH_13 61→0、AL75 30→0、
  GRAPHICS_FRAME_NO_OBJ 214→31、PRINT_DISPATCH 123→32、
  LODS_OP 305→215、VARIANT_OP 80→26、
  LOAD_ARRAY_STRING 75→29（餘 VB3 0x73EF 維持 GUESS）、
  FPU_CMP 55→16；轉換增加 spurious_literal 46→160、
  comment_only 9→51、bare_var_ident 5→52、
  placeholder_operand 114→131、expr_operand_lost 1,064→1,106
  （清理敘述 guard 與巢狀陣列殘差，見上誠實揭露）。

## 表單九維度（92 支同分母）

| 維度 | 分母 | 修前證實 | 修後證實（新鏡像） | 保守口徑 |
|---|---:|---:|---:|---:|
| coord/size | 11,412 | 11,353（99.48%） | 同左 | 同左 |
| caption | 7,497 | 7,496（99.99%） | 同左 | 同左 |
| color | 12,172 | 10,619（87.24%） | 同左 | 同左 |
| font | 9,116 | 2,225（24.41%） | 同左 | 同左 |
| border | 10,572 | 10,330（97.71%） | 同左 | 同左 |
| zorder | 11,412 | 4,625（40.53%） | 6,705（58.75%） | 4,625（40.53%） |
| picture | 1,327 | 1,085（81.76%） | 同左 | 同左 |
| menu | 2,532 | 405（16.00%） | 2,427（95.85%） | 405（16.00%） |
| composite 等權 | — | 71.84% | 82.74% | 71.84% |
| composite pooled | 77,452 | 59,491（76.81%） | 63,593（82.11%） | 59,491（76.81%） |

新子帶（證據欄 `basis_band` 明列，量測鏡像 `MIRROR=v26conservative`
可排除重現保守口徑）：

- `menu_dropdown_state_proven` +2,022：level>=1、caption 已存
  （menu-ff03/menu-array-03，或 menu-stream 非分隔非缺席）、
  Visible/Enabled/Checked/Shortcut confidence 皆證實/預設證實，
  GUI 下拉繪製實際使用（勾選/快捷鍵/分隔線/子選單箭頭/停用灰字/
  mnemonic 底線/Visible=False 不繪）。與 v26 level0
  `menu_bar_level0_state_proven` 同名 state_proven 口徑；
  Win3.1 chrome 度量與字型仍近似，屬 font/color 維推定，不重複計。
  剩餘推定 105（caption 缺席/分隔推定/confidence 推定）。
- `ancestor_descendant_z_proven` +2,080：與 clean 繪製集重疊對象
  全為祖先/後代者，子視窗恆在父面之上，疊放由容器樹深度優先
  序列化決定，記錄序不影響繪製結果。含同層/跨樹重疊 4,697
  維持記錄序推定（無顯式 z 欄，不灌分）。

實質繪製修正（不計證實率）：控制項 caption mnemonic 底線
（CommandButton/Frame/CheckBox/OptionButton，&X 底線、&& 字面 &；
舊版一律刪 & 不畫底線，選單 v26 C 已修正、控制項漏修）。

未動維度誠實維持：font 缺存推定 6,890（缺存字族/大小預設未定案）、
CommandButton BackColor 缺存 1,382（預設值 COLOR_WINDOW 證實但
按鈕面塗色語意未解，GUI 填 #c0c0c0 近似）、border 推定 232、
picture 推定 241（form icon fit 213＋dragicon 12＋ssribbon 16）。

## 重疊與溢出

- 重疊對（intersection >50% 較小者、排除直接父子，v25 analyze
  同口徑）：修前/修後皆 2,057，分類 A 祖先後代 1,209、B 容器包含
  328、E1 裝飾包含 150、E2 裝飾交疊 108、J 透明標籤 101、
  I Line/Shape 86、F 互動候選 60、C 同矩形 13、H 非視覺 2、
  G 其他 1。FontMonster 巢狀 SSPanel 為主體，屬設計包含；
  本輪 patch 不改幾何，未找到真幾何錯誤，不降數是誠實結果。
- 文字溢出（`overflow_v27.py` 同模型）：修前/修後皆
  276/5,527 = 4.99%（Label 150、CheckBox 82、OptionButton 16、
  SSCommand 10、CommandButton 10、SSPanel 4、SSCheck 3、SSOption 1；
  BioBase 81 集中）。GUI 已單行裁切/換行裁切不溢出框外；
  主體為設計裁切、窄控制項、字族替代度量差異，未縮字壓低。

## 截圖（Xvfb，逐張分開，非 Windows 真機）

- `screenshots/filer_form1_before_crop.png` /
  `screenshots/filer_form1_after_crop.png`：親看確認修後按鈕與
  CheckBox mnemonic 底線出現（Search Current Drive 的 C、
  Cancel 的 n、Exit 的 x、Directories Only 的 O 等），版面未移位。
- `screenshots/rodent_form1_after.png`（含裁切版）：Game 下拉展開，
  New Game F2 / Pause F3 / High Scores... / 分隔線 / Exit，
  mnemonic 底線與快捷鍵齊備。

## 驗證

- `py_compile`：pkg_after decoder/GUI 通過。
- 合成串流 `synthetic_v27.py`：16 PASS / 0 FAIL（menu 下拉/z 祖先/
  Tier B 定案表）。
- Apply 重現性：自 pkg_before 複製到 `apply_check/` 執行
  `apply_patch_v27d.py`，產出與 pkg_after 逐位元組相同。
- 共用段 AST：common 70、diff 7（與 pkg_before 相同，皆既有差異）；
  `_fp_menu_evidence`/`_fp_zorder_evidence` 兩檔同步。
- 回歸測試（副本模組預載，測試檔未改）：`test_decoder.py`
  254 PASS / ALL PASS；`test_gui.py`（Xvfb）86 PASS / 0 FAIL；
  `test_samples.py` 215 PASS / ALL PASS。
- 量測：`collect_v27.py` 92 支修前/修後（errors 0、forms 760、
  controls 16,540）；`measure_v27.py` 兩口徑；`overflow_v27.py`
  同模型；`analyze_v27.py` 重疊分類。

## 產出與未解

- Patch：`patch_decoder.diff`、`patch_gui.diff`（對 pkg_before）；
  套用腳本 `apply_patch_v27d.py`（batch1 12 edits＋override＋
  batch2 13 edits＋batch3 表單共用 4×2＋GUI mnemonic 4）。
- 量化：`quant_v27.py`、`quant_target.py`、`quant_before.json`、
  `quant_target_after2.json`、`quant_after.json`；
  表單 `collect_v27.py`、`measure_v27.py`、`overflow_v27.py`、
  `analyze_v27.py` 及各 log/json；探針 `dis_handler.py`、
  `harvest_v27.py`、`cluster_v27.py`、`form_census.py`、
  `form_probe2.py`、`form_probe3.py`。
- 未解（維持 Tier B/推定明標）：DISPATCH_87（疑 Name As 未證）、
  DISPATCH_128（疑 Reset 未證）、OBJECT_RELEASE 建模方式、
  LODS_OP 0x4A3A/0x0CBD/0x1D08/0x4D7D、AL61/6C/71/76/87、
  PRINT_MODE、MID_ASSIGN、STACK_CLEANUP、TABLE_DISPATCH、
  INT_BINOP、VARIANT_COERCE；font 缺存、CommandButton 塗色、
  menu chrome 度量、form icon fit、Windows 真機未測。
