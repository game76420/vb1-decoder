# VB 解碼器第二十輪 A：全 92 支 unknown/family 長尾逐類攻

日期：2026-12-29。樣本/runtime 只靜態分析、絕不執行；樣本不打包；
本地交付，未上傳 GitHub；**主程式 `vb1_decoder.py` 未修改**，實作在副本
`vb1_decoder_v20a.py`，可整合 patch 為 `patch_v20a.diff`
（SHA-256 `9db53cf3…b17b94`，副本 SHA-256 `8e2f71b8…50b9`），
產生器 `patch_v20a.py`（讀主程式＋`proposals.json`，錨點 assert 恰一次）。

## 結論先行

- 全 92 支 restored **149,522/169,802 = 88.06% → 162,895/178,219 = 91.40%**
  （+13,373 敘述；分母 +8,417 見下「分母揭露」）。
- 主 31 支 **92.80% → 92.85%**（VB2 96.51%→96.85%、VB3 98.85% 不變、
  VB1 85.43% 不變），desync 維持 0，逐樣本 restored 無一退步。
- partial reason：`family` **7,037 → 221**、`unknown` **6,263 → 178**；
  desync 全 92 支 **30 → 9**（無一樣本變差）。
- 副本跑 `test_decoder.py`（改 import 指向副本）：**252 PASS / 0 FAIL**。

## 盤點與分類（census_v19.json / signed.json）

全 92 支 bad token 共 **610 distinct / 16,034 occ**（含 BOS family
2,734 occ/18 distinct，已是敘述邊界不造成 partial；有效 partial 造成者
592 distinct，正是 family 7,037＋unknown 6,263）。family 全為 VB2；
unknown 為 VB3 5,864＋VB2 399。集中於 v15/v16 新樣本。

逐 token 提案（`proposals.json`，產生器 `proposals.py`）分四級：

| 級別 | occ | distinct | 意義 |
|---|---:|---:|---|
| Tier A | 12,494 | 302 | handler/thunk/kind 入口/尾形證據足，計 restored |
| Tier B | 2,503 | 157 | `*_GUESS` 推定明標，step explicit，**不計 restored** |
| F | 831 | 53 | operand 假 token（前 token operand 長度不足），修長度後消失，不標籤 |
| U | 206 | 102 | 未解，維持 unknown/family |

Tier A 依證據類：手動定案 4,974 occ、kind 入口收斂本體 2,976、
陣列元素尾形 2,309、desc/field 尾形 1,209、跨版同 token（head 相似）
1,004、索引屬性形 207、模板尾形 152、dispatch 字串指派 81
（BOS 精確標籤含在手動/body 內，只改善分類不增 restored）。

## 攻下的類別與證據（Tier A）

1. **operand 長度錯誤（根因最大宗）**：VB3 `4EA9/4EC0` 索引屬性
   dx=1 入口，helper 讀 `es:[si+2]`＋lods，operand=[dim,desc] 長度 4
   （原 0，產生 `0001/8007/800A…` 假 token）；VB3 間接呼叫 kind 入口
   `6298/62A1/629B` 收斂 `62A7`，inc si×2＋lods，operand=[nargs,slot]
   長度 4（原 2）；VB2 `2950` TextWidth、`28E3` TextHeight 尾 inc si×2
   跳旗標字長度 2（原 0/3，產生 `4000/0000` 假 token）；VB2 已知 token
   更正：`64D4`（call 63F4/63F9 陣列解析 lods dim+desc，舊標
   LOAD_DESC_DWORD_B 長度 0→4，改 LOAD_ARRAY_ELEM_DWORD）、`659F`
   （call 63F9 後 pop [bx]，舊 STORE_DESC_WORD_C 長度 2→4，改
   STORE_ARRAY_ELEM_INT）、`6587`（push ds,bx 元素位址，長度 2→4）；
   VB2 `6838` Variant 轉 Long 表分派，operand 型別字長度 2。
   間接呼叫 step 改以助記符 `CALL_PROC_C` 判定，連帶修好既有
   `55B1/55BA` 入口（舊 explicit 17 次）。
2. **dispatch id thunk 定案**：id40 UBound（thunk 回 lower+count-1；
   `0AEF` push 維度形與 `0AF4` 維度在堆疊形分開建模）、id17 LCase$
   （xor dx 走 AnsiLower，與 id41 UCase 對照）、id102 Kill（DOS AH=41
   ＋AH=4F 萬用字元迴圈）、id106 Name As（DOS AH=56，lret 8）、
   id78 ChDrive（取首字元 DOS AH=0E）、id4 Erase、id107 Open Len 形
   （`35BA` lods push 記錄長，無 push -1）、id10 Mid$ 省略長度形
   （`686A` push -1）、id20/31 lods desc 字串指派。
3. **陣列元素尾形**（2,309 occ）：以 handler 尾指令分型——fld/fstp
   dword/qword（Single/Double load/store）、push [bx+6..]/pop dword
   （Currency）、push/pop [bx+2],[bx]（Long/dword）、push/pop [bx]
   （Integer）、push dx,bx（元素位址）、rep movsb（記錄元素存入）、
   型別表分派依 kind 0E/0F 分 Variant load／typed store、dispatch
   id31/id20 字串元素存入。注意模板原提案一律 LOAD_ARRAY_ELEM_ADDR_B
   是錯的（如 VB3 `0366` 尾為 pop dword 存入），已逐尾更正。
   step 陣列寬度補 Single/Double/Currency/Long/String/DWORD=2。
4. **desc/field 尾形**（1,209 occ）：fld/fstp/fistp [bx]/[bp+di]、
   push/pop desc dword、Currency desc push 四字、field dword/double、
   field 位址計算 identity 等，沿用既有 LOAD_/STORE_ step 模型。
5. **kind 入口收斂本體**（2,976 occ）：入口鏈 ax kind 收斂至已定案
   本體者繼承助記符（含 VB3 `4A12` LOAD_FAR_OBJECT_THIS 341 occ、
   BOS 變體、陣列/清理入口）。guess 本體維持 Tier B。
6. **跨版同 token**（1,004 occ）：另一版已定案且 handler head 相似
   （容許全域位址 immediate 差異）才採用；head 不相似者不採。
7. **手動 handler 定案**：`19B4` LOAD_ERR（push ss:[0DF0]）、`4137`
   VARIANT_NOT（dword not）、`3AB7/3ACA/3ADD/3AF0` FCMP_GT/GE/LE/LT
   （jcc 方向；`3AF0` 舊 DISPATCH_155_GUESS 更正）、`3C4C/3C67`
   STR_GE/LE_CMP、`5DC5/6AC5` ARG_FRAME_STORE、`6834`
   DOUBLE_ARG_FRAME、`53BD/539E/6012` PRINT_ITEM_VARIANT（pop tag
   Print 分派表）、`609D/53C7/53B6/5382` Print Single/Double 項目、
   `0DFA` LOAD_PICTURE_FN、`4841` VARIANT_BOOL、`3B51` LONG_TO_BOOL、
   `10D7` COERCE_VARIANT_INT、`37B8/379E/3924` LONG_MUL/DIV
   （farcall 目標＋上下文）、`1FAA` ON_ERROR_GOTO（lods 標籤＋錯誤鏈）、
   `6826` LOAD_VARIANT_DESC（push 0/desc/型別3）、`5C9D`
   ARG_FRAME_STORE、`1A8C` FOR_LONG_SETUP、`0F52` PRECISION_ROUND
   identity、`0F8D` SINGLE_TO_LONG_FRAME、`0EFD/1139`
   Currency↔Double identity、`67A2/5AA2/3761` EXPR_MARK（純 NEXT）、
   `4705` 等 BOS_OP（dec 事件計數，敘述邊界）、`0813/0808/07E0`
   MARK_ARRAY_DEREF。

## Tier B（推定明標，不計 restored）

Print al62（`613F/5458`，Tab/Spc 推定）＋push 0,0 al78
（`60FD/5416`）共 607 occ、Currency farcall 族（`0E9D/3CB0/3CC4/
3D0D/3CFC` 方向未定）269 occ、Variant 一元 far stub `40DC` 143、
Format Variant `6A15` 124、dispatch id94/47/87/13/64/150 等身分未證
570 occ、物件 release/assign、表分派、引數框變體等。step 僅給堆疊
模型供後續渲染，explicit reason 明標。**這些敘述仍為 partial，
restored 增益不含它們。**

## 量化（同口徑 collect.py，修前主程式 vs 修後副本）

| 組別 | 修前 | 修後 | desync |
|---|---|---|---|
| 全 92 | 149,522/169,802 = 88.06% | 162,895/178,219 = 91.40% | 30 → 9 |
| 主 31 | 43,179/46,528 = 92.80% | 43,206/46,532 = 92.85% | 0 → 0 |
| 主31 VB2 | 6,634/6,874 = 96.51% | 6,661/6,878 = 96.85% | 0 |
| 主31 VB3 | 19,653/19,881 = 98.85% | 同左 | 0 |
| blind 8 | 14,482/15,284 = 94.75% | 15,203/15,724 = 96.69% | 2 → 1 |
| new 53 | 91,861/107,990 = 85.06% | 104,486/115,963 = 90.10% | 28 → 8 |
| 全 VB2 | 48,860/56,650 = 86.25% | 59,981/64,590 = 92.86% | 19 → 1 |
| 全 VB3 | 55,098/60,048 = 91.76% | 57,350/60,525 = 94.75% | 11 → 8 |

**分母揭露**：分母 +8,417 不是灌水——operand 長度修正使 desync
30→9，原本解碼中斷/跳過的程序段落重新同步，露出原本未計入的敘述
（最大宗 GradeBook desync 13→0，分母 +6,275、restored +6,819；
GroceryManager +442、VirtualElectronicScorebook +775、QDialer +471、
PrintEnvelope +442）。即增益 = 語意定案＋desync 恢復露出敘述兩部分，
百分比已同時承受分母變大。逐樣本 restored 無退步、desync 無變差。

渲染抽查：`Kill "ShopList.*"`、`LCase$(...)`、`TextWidth("x")`、
Print Tab 序列（Tier B 明標 partial）皆合理；UBound/Erase 的引數
運算式沿用既有陣列位址表達，偶有巢狀不美觀（如
`UBound(var_seg4_00cc(1))`），屬既有表達限制，未冒充原名。

## 仍未解

- Tier U 206 occ/102 distinct（單 token 最高 9 occ）：Currency FPU
  序列、Variant 運算表入口、錯誤鏈、物件清理 kind 入口等長尾。
- Tier B 2,503 occ：Print Tab/Spc 精確語意、Currency 比較方向、
  dispatch id47/87/94/134/64/74/86/96/51/88/125/129 身分、
  Variant 一元/Format 轉換身分，需 thunk 深挖或更多上下文。
- 修後 family 221（GradeBook 135、GroceryManager 44 為主）、
  unknown 178（FontMonster 35、InvestorsToolkit 27 為主），多為
  desync 恢復後新露出的 token，下一輪 census 可再攻。
- desync 仍 9（VB3 8、VB2 1），FontMonster 3、PrintLabel 2 等。

## 產出檔案（work_v20/a_longtail/）

- `patch_v20a.diff`：可整合 patch（標籤表 236 VB2＋223 VB3、
  operand override 7＋9、step 新分支、間接呼叫助記符判定、
  陣列寬度、Print Single/Double、Long 乘除/字串比較 binop）。
- `vb1_decoder_v20a.py`：套用後副本（量化與測試對象）。
- `patch_v20a.py` / `proposals.py` / `proposals.json`：產生器與逐
  token 提案（證據類、Tier、operand override）。
- `census.py`/`census_v19.json`、`classify_v20.py`/`classified.json`、
  `signature.py`/`signed.json`、`consensus.py`/`consensus.log`：盤點。
- `before_v19.json/.log`、`after_v20a.json/.log`：同口徑量化。
- `test_decoder_v20a.py/.log`：副本測試 252 PASS。

整合方式：`git apply patch_v20a.diff`（或重跑 `patch_v20a.py` 後以
副本覆蓋），再跑 collect 與 test_decoder 驗證；注意與其他路若同時
改標籤表/step，錨點（`VB2_BOS_RANGE` 行、`INSTR_FN` 分支、
`tier_b_guess` 統計行）可能衝突，需人工合併。
