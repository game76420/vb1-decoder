# 第二十四輪 A 路（敘述長尾＋簽名）報告

## 結論先行

- 主 31：42,068/46,538（90.39%）→ **42,169/46,461（90.76%）**，desync 0。
  restored 真增益 **+101**，分母 **−77**（標記敘述排除，見下，兩者分開計）。
  - VB2 主 9：6,711/6,883（97.50%）→ 6,743/6,836（**98.64%**），restored +32、分母 −47。
  - VB3 主 11：19,671/19,882（98.94%）→ 19,740/19,852（**99.44%**），restored +69、分母 −30。
  - VB1 主 11：未改，15,686/19,773（79.33%）。
- 主 31＋v22 盲測 21（52 支）：93,821/103,774（90.41%）→ **95,357/103,519（92.12%）**，
  restored +1,536、分母 −255、desync 0。VB2/VB3 合計 74,164/76,976（96.35%）。
- 全 166：280,841/308,441＝**91.05%**，desync 0（修前 277,091/309,162＝89.63%；restored +3,750、分母 −721）。
- 完整簽名：**維持 3,397/4,228＝80.3%**，本輪探索後無證據可升級（見簽名節），不灌分。
- 兩支樣本 restored 名義退步（ACCORD −2、KINGCORN −1）經查為誠實去重：
  BREAK_CHECK 標記敘述原把上一句 Call 的堆疊殘留重複渲染成第二句 Call 並計 restored，
  排除標記後重複句消失（ACCORD @0x612 實證）。非語意退步。

## 改了什麼（證據）

全部修正以 runtime interpreter segment 靜態反組譯（objdump i8086，只靜態分析、未執行）
＋敘述上下文定案；token 即 interpreter segment offset。

1. **VB2 0x6A6E `MARK_VARIANT_TAGCHECK` → `VARIANT_CONCAT`**：handler 與 VB3
   `VARIANT_CONCAT 0x77B8` 同形（pop tag、查型別大小表、比對另一 tag、dispatch di=8）。
   原 identity 模型吞掉串接兩運算元，是 `expr_operand_lost` 最大宗
   （GroceryManager202 287 句形狀）。
2. **Variant binop 型別標籤剝除（保守 heuristic）**：`PUSH_8` handler 只 `push 8`，
   在 Variant 運算中是 String 型別標籤（VARIANT_CONCAT handler 先 pop tag）。
   僅剝 `[A, tag, B, tag]` 雙標籤形（tag 為字面 "2"–"8"）與
   `[A, B($字串), "8"]` 右標籤形；QBColor(8) 等真字面情境不動。
   CardsMore25 `Chr$(13),8,Chr$(10),8,VARIANT_CONCAT` 118 句由此修復。
   風險：heuristic 非 handler 定案，已以回歸＋逐 reason 增減驗證（spurious_literal −42，
   無 reason 異常上升，僅 underflow:mid +6）。
3. **Tier B GUESS 定案改名＋堆疊模型**：
   - `OBJECT_ASSIGN_GUESS`（VB3 0x4F69/VB2 0x4D4C）→ `OBJECT_ASSIGN`：
     vtable 0x10 Release 舊物件、0x14 AddRef 新物件、pop 入目標；渲染 `Set dst = src`。
   - `GET_PROP_FIELD_GUESS 0x079D` → `LOAD_OBJ_FLAG`：取目前物件描述子 push
     `desc[0x16] & 1`（0x67C0 變體 `desc[0x18] & 3`）；flag 本身可作陣列第一索引，
     原 identity 造成 bare/underflow。模型 push `current_flag`（身分名，非原變數名）。
   - `FORMAT_VARIANT_GUESS`（VB3 0x775F/VB2 0x6A15）→ `COERCE_VARIANT_STRING_C`：
     push 0,0、ax=0x0106（型別碼 6=String）、pop tag、依 tag 4/5/7 轉數值後 dispatch；
     identity 模型、寬度 2。
   - `FILE_FINALIZE_GUESS`（dispatch id114）→ `FILE_INPUT_END`：上下文恆為
     Input 敘述尾（prev 幾乎全 FILE_INPUT_VAR_B/VAR），identity。
   - `DISPATCH_94_GUESS`（dispatch id94）→ `LOF_FN_B`：thunk 為檔案結構長度、
     引數檔案號、回傳 Long；FileLen 需檔名字串與上下文不符。模型 pop 檔案號 push `LOF(n)`。
   - `TABLE_DISPATCH_GUESS` 四入口逐 token → `VARIANT_NEG_B`（型別表 Neg，
     Single/Double 路徑 fchs）／`VARIANT_ABS_B`（fabs）／`VARIANT_INT_B`／`VARIANT_FIX_B`。
     **證據強度揭露**：Neg/Abs 有 FPU 指令實證；Int/Fix 依 dispatch id 鄰近既有
     INT id148／FIX id146 推定，較弱，整合者可選擇只收 Neg/Abs。
     0x4BC0 未查證，保留 GUESS。
   - `FSUB_SINGLE_B 0x39F1`：`fsubrp st, st(1)`，模型 `_b,_a=pop,pop; push (_b-_a)`。
     **方向揭露**：依 DBLMATCH 上下文 `7#, Fix(x/2#), FSUB, 1#, FSUB` 得
     `8-Fix(...)` 語意合理推導，非獨立定案。
4. **Unknown token 定案新增**：VB3 0x2BA3/0x2AE6 `LOAD_DESC_DOUBLE_B`
   （fld qword [desc]/[[desc]]）、0x6C35 `LOAD_FIELD_SINGLE_B`、0x6D60
   `STORE_FIELD_SINGLE_B`、0x003F/0x00A1/0x0175/0x0235/0x015E/0x0751
   `LOAD_ARRAY_ELEM_ADDR_B`（array kind 入口，operand [dim,desc]）；
   VB2 0x2316 `GRAPHICS_COORD_32_G`（mov di,0x32 座標對入口，併入
   `_VB23_GRAPHICS_COORD`）、0x6018 `STORE_FIELD_VARIANT_B`（pop base 存 8B Variant 欄位）。
5. **CALL_FRAME 不再吞 Call**：彈掉 `call:...` 時渲染 `Call ...`，原只渲染
   `' frame cleanup`（comment_only 169 句形狀 DIM_LOCAL_C…CALL_PROC,CALL_FRAME）。
6. **Input #n 渲染**：`FILE_INPUT_SETUP` 記錄檔案號，後續 `PRINT_FRAME_B`
   有 input 狀態時渲染 `Input #n, target`（原 67 句只剩無運算式註解）。
7. **LOAD/STORE_FIELD_STRING 無堆疊 base**：handler 以 operand desc 自帶定址
   （[desc]/[desc-2]、dispatch id18），原模型 pop base 造成 underflow:field_base
   與 `?.field_001a`。改為不 pop base，渲染 `field_string_<operand>`（身分名）。
8. **bare 片段延後判定**：`bare_array_fragment`/`bare_var_ident` 先暫記 restored，
   下一敘述消費且出現在渲染才保留，未消費/未渲染回溯降 partial（reason 計數同步扣回）。
9. **標記敘述不入分母**：`meaningful()` 排除 `BREAK_CHECK`/`DO_MARK`/`ERR_HANDLER_MARK`
   單獨成句（編譯器標記非來源敘述）。**此為分母口徑變化，非語意 restored 增益**：
   主31 分母 −77、52 支分母 −255。

## 量化對照（同口徑）

修前來源 `work_v23/quant_v23.json`（collect166 同口徑）；修後 `quant_v24a.py`。
口徑注意：VB1 pseudo stats 無 `reason_*`，reason 總和少於 partial；
VB2/VB3 一敘述可多 reason，reason 總和可大於 partial。

| 範圍 | 修前 | 修後 | restored Δ | 分母 Δ |
|---|---|---|---|---|
| 主31 | 42,068/46,538 90.39% | 42,169/46,461 90.76% | +101 | −77 |
| 主31 VB2 | 6,711/6,883 97.50% | 6,743/6,836 98.64% | +32 | −47 |
| 主31 VB3 | 19,671/19,882 98.94% | 19,740/19,852 99.44% | +69 | −30 |
| 主31 VB1 | 15,686/19,773 79.33% | 同左 | 0 | 0 |
| 主31+盲21 | 93,821/103,774 90.41% | 95,357/103,519 92.12% | +1,536 | −255 |
| 全166 | 277,091/309,162 89.63% | 280,841/308,441 91.05% | +3,750 | −721 |
| 全166 VB2 | 98,283/104,907 93.69% | 100,238/104,496 95.93% | +1,955 | −411 |
| 全166 VB3 | 113,077/121,997 92.69% | 114,872/121,687 94.40% | +1,795 | −310 |
| 全166 VB1 | 65,731/82,258 79.91% | 同左 | 0 | 0 |

逐 reason 增減（主31+盲21，修前→修後）：unknown 829→256（−573）、
expr_operand_lost 629→96（−533）、GET_PROP_FIELD_GUESS 246→0、
underflow:call_arg 275→87（−188）、comment_only 341→174（−167）、
FORMAT_VARIANT_GUESS 145→0、FSUB_SINGLE_B 134→0、underflow:array_idx 215→86（−129）、
bare_array_fragment 126→9（−117）、OBJECT_ASSIGN_GUESS 100→0、
FILE_FINALIZE_GUESS 79→0、TABLE_DISPATCH_GUESS 76→0、bare_var_ident 72→0、
spurious_literal 47→5（−42）、DISPATCH_94_GUESS 35→0、underflow:field_base 34→27（−7）。
唯一上升：underflow:mid 0→6（待查，量小）。
全166 逐 reason：expr_operand_lost 1,648→616（−1,032）、GET_PROP_FIELD_GUESS 741→0、unknown 1,802→1,136（−666）、comment_only 1,530→950（−580）、FORMAT_VARIANT_GUESS 565→0、bare_array_fragment 596→36（−560）、FSUB_SINGLE_B 499→0、TABLE_DISPATCH_GUESS 529→37（−492，餘 0x4BC0 未查證）、underflow:array_idx 652→292（−360）、OBJECT_ASSIGN_GUESS 277→0、FILE_FINALIZE_GUESS 244→0、DISPATCH_94_GUESS 202→0、underflow:call_arg 746→557（−189）、spurious_literal 185→28（−157）、bare_var_ident 138→0、bare_residual_unconsumed 168→99（−69）。上升僅 underflow:mid 5→21（+16）、underflow:binop 311→317（+6）、underflow:file_input_var 10→11（+1），量小待查。名義退步 11 支（各 −1~−5）partial 皆持平或下降，屬標記敘述去重（見結論），非語意退步。

## 簽名探索（80.3% 未升級，證據不足）

口徑：主31+盲21 中 VB2/VB3 共 34 支、4,228 程序；完整＝kind＋參數數＋參數型別＋Function 回傳型別。
kind 證實 4,139/4,228（97.9%）、參數數 4,120（97.4%）、參數型別 3,409（80.6%）、
完整 3,397（80.3%），與 v23 相同。

本輪普查（`sig_census.py`／`sig_census.txt`，資料來自量化 proc_list）：
- 未完整主因：非事件且 nparam>0 共 **729 程序、1,592 參數**型別未證實；
  kind 未證實 89、參數數未證實 108。
- 描述子 words（w0–w27）與 nparam/事件型別普查：除既知 w6（kind/回傳型別）、
  w7（參數位元組）外，w3/w4/w5 等小值欄位與參數型別無對應關係
  （同一 w3=0 涵蓋 Integer、Integer+Integer、MouseDown 四參數等所有形狀），
  無參數型別/ByVal-ByRef 編碼證據。
- 「參數槽＋typed local access」假設以事件程序 ground truth 驗證失敗：
  事件 nparam>0 共 600 程序中 **272 程序（45%）完全無 local 存取**，
  單 Integer 事件 381 程序中 206 無存取；有存取者槽位與 locals 混雜
  （LOAD_LOCAL_FAR/STORE_LOCAL_WORD_C/LOAD_LOCAL_STRING_DEREF 皆出現於 Integer 參數），
  無法可靠辨識參數槽，更無法定型別/ByRef。
- 參數名：exe 內無證據來源（非事件程序名本身多為 segN_ProcN 身分名），
  維持 `argN`，不生成假真名。
結論：維持明標推定（`argN As Variant`、ByRef=None、proven=False），完整簽名不計增益。
若要再推，需 runtime 呼叫慣例靜態分析（參數 frame 佈局）或 Declare link 誤配先解，屬下一輪。

## 仍未解

- `STR_REGISTER_GUESS`：token 異質（VB2 0x2E4F 像 store desc variant、
  0x311A 像 load desc variant、0x666B 像 array elem addr），需逐 token 定案，未整族升級。
- unknown 未定案：VB3 0x3C4D（Sgn/sign dispatch 類）、0x76A8（record copy）、
  0x09CB（array deref）、0x6942（Variant 轉換）、0x7317（store array elem Single）；
  VB2 0x64E7/0x666B array elem far addr 堆疊模型未實作。
- `call_unresolved` 448 句（Spades27 286＋GradeBook302 162）：ext/Declare 名稱對應，
  link=w23 有誤配反例，未動。
- `VARIANT_UNARY_GUESS` VB2 0x40DC 語意未定。
- underflow:mid 新增 6 句待查。
- VB1 79.33% 未改（comment-only 最大宗為 END_MARK/RETURN+END_PROC/PROC_ENTRY_SUB
  分母口徑，屬 VB1 路）。
- Int/Fix、FSUB 方向、LOF、Variant tag strip 證據強度如上揭露。
- 簽名非事件參數型別/ByVal-ByRef/參數名如上，未解。

## 回歸

`test_decoder.py` 全跑（副本 `test_decoder_v24a.py`，僅調整相對路徑指向 a_stmt 副本解碼器；
log `test_decoder_v24a.log`）：**253 PASS、1 FAIL**。
唯一 FAIL「第十二/十三輪 E MARK-only 虛構字面值降 partial」為預期口徑變化：
合成案例第二句僅 BREAK_CHECK，v23 計 spurious_literal partial，v24A 標記敘述不入分母，
故 partial 數減少；整合者需更新該斷言（partial 2→1 或改驗標記排除）。
patch 已驗證可乾淨套用到 backup 且與副本逐位元相同（PATCH_OK）。

## 產出路徑（work_v24/a_stmt/）

- `vb_decoder_v24_a.patch`：diff 對 `../backup_v23_decoder.py`（主程式未改）。
- `vb1_decoder.py`：修改後副本；`apply_v24a.py`：可重現套用腳本。
- `quant_v24a.py`＋`quant_main_blind_after.json`＋`quant_all166_after.json`：量化腳本/結果。
- `harvest.py`/`harvest_main_blind.json`/`clusters.txt`：partial 採集與聚類。
- `dis_handler.py`：runtime handler 靜態反組譯工具。
- `sig_census.py`/`sig_census.txt`：簽名普查。
- `reasons_v23.txt`：v23 reason 明細。
