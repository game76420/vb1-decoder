# 第二十九輪 A 路：敘述率長尾 Tier B 定案報告

日期：2026-12-30。範圍：VB2/VB3 Tier B GUESS token 長尾（LODS_OP 優先）。
方法：全語料 269 支未 restored 普查（`harvest_before.json`，前一棒採集，
29,436 句 partial 記錄、errors 0）+ runtime handler 靜態反組譯
（`dis_handler.py`，只靜態分析、未執行任何樣本/runtime/VBX）+
語境聚類（`cluster2_v29.py`）。不改主程式，只產 patch 供整合者套用。

## 結論先行

- 定案 14 類 token（VB2 8 個、VB3 19 個入口，含同族跨版）。
  LODS_OP_GUESS 246 次出現中定案 243 次，殘餘 3 次（VB3 0x4B28）。
- 修後量化：269 支 restored 439,172→439,557（+385）、
  93.73%→93.81%、desync 0、逐支無退步（見「量化」節）。
- 與競品 VB Source Code Recovery 宣稱 98.1% 的口徑差異見「口徑」節：
  **不宣稱超越**，因競品分母定義未知、我方 restored 含 identity 身分名。

## 全語料未 restored 分類（修前，269 支）

總 unrestored 29,357 句（restored 439,172 / 468,529 = 93.73%，desync 0）：

| 版別 | 樣本 | restored / statements | 率 | unrestored |
|---|---|---|---|---|
| VB1 | 89 | 90,812 / 113,197 | 80.22% | 22,385 |
| VB2 | 88 | 163,131 / 165,746 | 98.42% | 2,615 |
| VB3 | 92 | 185,229 / 189,586 | 97.70% | 4,357 |

VB1 unrestored 主體是 comment-only 標記 22,194 句（計入分母但不計
restored）；VB2/VB3 分母只計 meaningful 敘述。故 headline 93.73%
是混合口徑（見「口徑」）。

VB2+VB3 reasons（quant_v28.json，合計 5,902 次 reason 計數，
一句可多 reason）：expr_operand_lost 1,226、call_indirect_unresolved
905、underflow:call_arg 760、unknown 481、family 266、
explicit:LODS_OP_GUESS 246、bare_residual_unconsumed 227、
digit_method_receiver_lost 224、underflow:prop_idx 190、
spurious_literal 161、underflow:store 155、placeholder_operand 139、
underflow:array_idx 92、explicit:VARIANT_COERCE_GUESS 66、
bare_array_fragment 66、underflow:binop 63、comment_only 60、
explicit:VARIANT_OP_GUESS 56、bare_var_ident 54、exit_ambiguous 46、
explicit:TABLE_DISPATCH_GUESS 38、explicit:FAR_STUB_GUESS 31、
explicit:DISPATCH_74_GUESS 29、explicit:LOAD_ARRAY_STRING_GUESS 29、
explicit:DISPATCH_75_GUESS 25、explicit:FPU_CMP_GUESS 17、
explicit:DESC_OP_GUESS 17、explicit:GRAPHICS_FRAME_NO_OBJ 13、
explicit:DISPATCH_42_GUESS 12、explicit:GRAPHICS_FRAME_GUESS 11、
explicit:STORE_LOCAL_VARIANT_BRANCH_GUESS 11、explicit:DISPATCH_33_GUESS 9、
explicit:DISPATCH_8_GUESS 8，其餘 ≤6。

本輪只定案 Tier B token 身分（explicit:* 類）；結構類
（expr_operand_lost、call_indirect、underflow、unknown、family、
digit_method 等）非本路範圍，只分類揭露、不硬修。

註：前一棒 `census_v28harvest.log` 為舊基線（248 支口徑，
LODS=237），真 v28/269 基線 LODS_OP_GUESS=246，以 quant_v28.json
與 harvest_before.json 為準。

## 定案類別與證據

證據等級：**證實**＝handler 本體反組譯直接讀出語意且語境全吻合；
**推定**＝handler 本體 + 語境形狀推論，方向/身分有殘餘不確定，
渲染明標（stmt note / 身分名）。

| token | 次數 | 定案名 | 等級 | 證據摘要 |
|---|---|---|---|---|
| VB2/VB3 0x0CBD | 46+28 | DUP_SELECT_C | 證實 | handler lods 空目標、pop cx 判空、依 tag 表複製堆疊 Variant（5/3/1 字+tag，Single fld st(0)）、mov si,es:[si] 取 continuation；operand=[空目標,continuation]。VB3 缺 override，continuation 字被誤解為下一 token（unknown 23），補 VB3_OVERRIDE 0x0CBD:4。語境恆 Case 測試。 |
| VB3 0x7535 | 66 | INSTR_FN_3ARG | 證實 | 0x7535 為 SS prefix byte，落入已定案 0x7536 InStr 三引數本體（dispatch id13）。語境：start/string/" " 三引數形，修前誤渲染 local=" "。 |
| VB3 0x4A3A / VB2 0x488C | 43+24 | GET_PROP_INT | 證實 | 兩版 handler 位元組相同：lods prop、pop far obj、and ah,1、1 字結果槽、vtable 分派 call。模型 pop obj、push obj.prop_{operand&0x1FF}。語境恆 LOAD_DESC 後接 IF_FALSE（Boolean 屬性）。 |
| VB3 0x4D7D | 24 | LOAD_ARRAY_ELEM_VARIANT_B | 推定 | lods dim、push、lods desc、解析 desc 物件、jmp GET_PROP Variant（vtable+8）再落入型別轉換。operand=[1,desc] 恆定、索引在堆疊，形同索引屬性/控制項陣列 Variant 值。模型同 LOAD_ARRAY_ELEM_VARIANT（彈索引、push desc(idx) 寬3）。 |
| VB3 0x4CC1 | 8 | LOAD_ARRAY_ELEM_OBJECT | 推定 | 同上形但 call 解析後 push cx,bx far 結果；後恆接 GET_PROP_DESC_B。模型同既有 LOAD_ARRAY_ELEM_OBJECT（寬2）。 |
| VB2/VB3 0x0DDC | 8+14 | ARG_FRAME_PUSH_B | 證實 | 與已知 ARG_FRAME_PUSH 0x0DEA 僅差清零初始化跳轉；lods ax、sub sp,ax、mov di,sp 配置引數框。ARG_FRAME_ 前綴 identity。 |
| VB3 0x0E66 | 10 | EXPR_MARK_B | 證實 | mov ax,0x18AB 鏈 fallthrough 至 EXPR_MARK NEXT，無堆疊效果，編譯器標記 identity。 |
| VB2 0x35DB | 10 | TYPE_DESC_64 | 證實 | mov ax,0x64 鏈至 NEXT，同 TYPE_DESC_65/69/78/86 家族 identity。語境恆 ON_ERROR_GOTO 前。 |
| VB3 0x1D08 | 16 | NEXT_LONG_B | 證實 | lods frame、pop far var、步進 Long、界限比較、分支取 continuation/跳過。operand=[frame,目標]，補 override 4（修前目標字誤解 unknown 16）。模型同 NEXT_LONG。 |
| VB3 0x1AAE / VB2 0x1A94 | 5+7 | FOR_VARIANT_CODE | 證實 | lods frame、pop Variant 四字入 frame、pop cx/dx/bx/ds、mov si,es:[si]、jmp Next 比較尾。堆疊形 [var,start,limit,step] 同既有 FOR_VARIANT_CODE。VB3 補 override 4；VB2 補 override 4（模擬多讀 BOS 字為第三 operand）。 |
| VB3 0x1AA6 | 11 | FOR_VARIANT | 證實 | 入口 push 0/1/0x3F（Step=1 Variant）落入 0x1AAE 本體；堆疊形 [var,start,limit] 同既有 FOR_VARIANT。原名 STORE_LOCAL_VARIANT_BRANCH_GUESS 更正。 |
| VB3 0x4BC0 | 38 | VARIANT_TYPED_COERCE | 推定 | GET_PROP Variant 本體落入處：pop tag、mov ax,0x6A、jmp 表依 tag 轉 typed 值。v28D 曾判 identity 假說未達門檻；本輪證據為 handler 本體+落入關係+語境（LOAD_PICTURE_FN 後恆接此 token），模型 identity（運算式身分維持堆疊頂，同 COERCE 慣例）。等級標推定，不宣稱證實。 |
| VB3 0x1168/0x1170/0x1189、VB2 0x117A | 24+2+1+2 | COERCE_VARIANT_INT_C / LONG_C / DOUBLE_C | 證實 | 入口 push 型別碼 2/3/5（VB Variant 型別 Integer/Long/Double）+ dispatch helper。COERCE_VARIANT 前綴 identity+寬度調整。語境 Mid$ 後存 Variant。 |
| VB3 0x73EF | 29 | LOAD_ARRAY_STRING_B | 證實 | 與已定案 0x73FE STORE_ARRAY_STRING 成對；call 解析陣列元素位址（operand=[dim,desc]）、字串複製。模型沿用原 GUESS 分支（彈 dim 索引、push desc(idx)）。 |
| VB3 0x3BE8 | 15 | SGN_FN_B | 證實 | fldz、fcompp、fstsw、sahf、mov ax,1、jb push1、je push0、dec dec push-1，即 Sgn(float)。 |
| VB3 0x3496 | 2 | IF_ZERO_FPU | 證實 | fldz、fcompp、je 取 operand 目標、否則跳過目標字 fallthrough。operand=[目標]，補 override 2。渲染 If (x = 0) Then GoTo @目標。 |
| VB3 0x43F9/0x43E8、VB2 0x425F/0x424E | 28+28、46+46 | CASE_RANGE_VARIANT_LO/HI | 推定 | handler ax=0x2C/0x2B、cx 表、dx=-1、peek tag 表分派，兩版同構（VB2 原名 MARK_VARIANT_TEST_D/B）。語境恆 Case lo To hi：lo 後 DUP_SELECT_C、hi 後 IF_BRANCH2（QDialer Case 65 To 90、GroceryManager 位置 3 To 5 後接 Case 6）。方向 lo<=x<=hi 依 operand 順序與值域推定，渲染用 select_expr 身分名並加 stmt note 明標。 |

step 建模：DUP_SELECT_C 比照 DUP_SELECT dup 堆疊頂並加入三處
守衛豁免清單；GET_PROP_INT、CASE_RANGE_LO/HI、VARIANT_TYPED_COERCE、
IF_ZERO_FPU 新增分支；SGN_FN_B/NEXT_LONG_B/LOAD_ARRAY_STRING_B
併入既有同族分支；LOAD_ARRAY_ELEM_VARIANT_B 走通用陣列 load 分支；
FOR_VARIANT/FOR_VARIANT_CODE 沿用既有分支。

另補 VB23 totals exec 口徑欄位（pseudo_comment_only、
pseudo_statements_exec、pseudo_restored_exec），與 VB1 對齊：
分母扣除 comment_only 敘述。不改 restored 定義。

## 量化（修前 → 修後）

全語料 quant（`quant_v29.py pkg_after_decoder.py quant_after.json`，
269 支、errors 0、desync 全 0；修前以 quant_v28.json 為準，
其 decoder sha256 與 pkg_before 一致）：

| 範圍 | 修前 | 修後 | Δrestored | Δstatements |
|---|---|---|---|---|
| all269 | 439,172/468,529=93.73% | 439,557/468,541=93.81% | +385 | +12 |
| all248 | 411,615/439,011=93.76% | 411,984/439,023=93.84% | +369 | +12 |
| VB1 (89) | 90,812/113,197=80.22% | 同左 | 0 | 0 |
| VB2 (88) | 163,131/165,746=98.42% | 163,235/165,753=98.48% | +104 | +7 |
| VB3 (92) | 185,229/189,586=97.70% | 185,510/189,591=97.85% | +281 | +5 |
| main31 VB2 | 99.65% | 99.65% | 0 | 0 |
| main31 VB3 | 99.71% | 99.73% | +4 | 0 |
| blind28 (21) | 93.36% | 93.41% | +16 | 0 |

逐支無退步檢查：269 支 restored 無一下降。statements 分母變化
6 支（SimpleLauncher +2、GradeBook +2、GradeBook302 +1、
FontMonster31 +3、MatchIt +1、CRIBBAGE +3），皆 oplen 修正
（continuation/目標/BOS 字不再被誤讀為 token 或 operand）
造成的切分修正，該 6 支 restored 亦皆上升。

Reasons 變化（all269）：LODS_OP_GUESS 246→3、VARIANT_COERCE_GUESS
66→0、VARIANT_OP_GUESS 56→0、TABLE_DISPATCH_GUESS 38→0、
DISPATCH_74_GUESS 29→0、LOAD_ARRAY_STRING_GUESS 29→0、
FPU_CMP_GUESS 17→0、STORE_LOCAL_VARIANT_BRANCH_GUESS 11→0、
unknown 481→431、bare_var_ident 54→50；expr_operand_lost
1,226→1,263（+37：原 GUESS partial 敘述定案後，堆疊殘留守衛
改以 expr_operand_lost 誠實降級，未灌分）、digit_method +2、
underflow:for +1。淨 restored +385。

Targeted 驗證（修後 probe，受影響樣本 restored 皆上升、desync 0）：
Infothek 3658→3668、QDialer 1357→1367、NetChess 669→694、
TAMAGO 498→513、GroceryManager202 8353→8375、Scat101 1251→1271、
GradeBook302 15373→15392（statements 15718→15719，oplen 修正
切分變化）、FontMonster 8378→8392、Cloner 916→931、
SimpleLauncher 6693→6700（statements 6724→6726，BOS 字不再被
1A94 多讀）、PrintLabel 377→383、BLINC 2725→2733 等。
Synthetic step 測試 7/7 PASS（`synthetic_v29a.py`）。
test_decoder.py 以 pkg_after 預載跑：254 PASS / 0 FAIL。
test_samples.py / test_gui.py 未跑（與本路無關且慢，整合者請補跑）。

## 口徑與競品 98.1%

三口徑並列，不擇高：

1. 舊 headline（混合分母）：93.73%（修前）。
2. Exec 對齊口徑（VB1 分母扣除 comment-only 22,194、VB23 扣除
   comment_only 60）：修前 439,172/446,275=98.40%，
   修後 439,557/446,287=98.49%（VB1 99.79%、VB2 98.49%、
   VB3 97.87%）。注意 VB1 restored 含 identity 身分名、
   渲染較寬鬆，strict 率較低（下項）。
3. Strict exec：僅 VB1 有 strict 分類，81,255/91,003=89.29%；
   VB23 無對應口徑，不合併宣稱。

競品宣稱 98.1% 的分母定義（是否含 comment/marker 敘述、
identity 名是否計 restored、語料範圍）未知，且未實測競品，
故**不宣稱超越**。我方 exec 口徑數字高於 98.1% 僅為口徑對照，
不是超越證據。

## 仍未解（保留 GUESS，不灌分）

- LODS_OP 殘餘：VB3 0x4B28（3，lcall 解析 far ref，Set 語境身分未定）。
- DISPATCH_75（25，push1 call，疑 Now/Date 類未證）、
  DISPATCH_8/33/52/16/26/42/66/69/82/84/90/126/29/138 等
  dispatch id 身分未證。
- FAR_STUB（31，Declare far call fixup 身分未證）、
  DESC_OP 0x3021（17，desc Variant 交換/清理模型未定）、
  GRAPHICS_FRAME 0x5C42（11）/NO_OBJ（13）、
  ARG_FRAME_GUESS 0x5D02（17）、AL6D（5）、COERCE_TAG（1）、
  RECORD_ELEM_LOAD（2）、OPEN_FILE_B（9）。
- 結構類大宗（expr_operand_lost 1,226、call_indirect 905、
  underflow:call_arg 760、unknown 481、family 266 等）
  非 Tier B token 定案範圍，未動。

## Patch 與整合注意事項

- `apply_patch_v29a.py`：套用到 pkg_before 副本產出 pkg_after
  （edit pairs 斷言 count，錨點失效會 assert 停下）。
- `patch_decoder.diff`：pkg_before vs pkg_after diff。
- 主程式 vb1_decoder.py / vb1_gui.py 未改。
- 整合衝突點：定案標籤區塊插在 `def vb23_token_semantics` 前
  （與其他路同位置插入時注意順序，後插入者覆寫同 token）；
  DUP_SELECT 豁免清單三處；VB23 totals 新增 exec 欄位
  （quant 腳本已擴充記錄，舊 quant 不受影響）。
- oplen 變更：VB3 0x0CBD/0x1AAE/0x1D08 →4、0x3496 →2；
  VB2 0x1A94 →4。statements 分母可能微變（切分修正），
  逐支比對時須與 restored 變化分開看。
