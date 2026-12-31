# VB 解碼器第三十九輪 C 路（敘述長尾）報告

日期：2026-12-31。工作目錄 `work_v39/c_tail/`。主目錄原檔未改；
交付 patch 供整合。樣本/runtime 只靜態分析、絕不執行
（handler 證據皆 objdump i8086 靜態反組譯，見 dis*.log）。
證據分級不灌分：Tier B `*_GUESS` 維持 explicit、不計 restored；
本輪僅定案 handler＋語境證據閉合者，證據不足者明列未解。
通用規則，不做樣本模板。分母口徑變化兩口徑並列（見量化）。

## 結論

- WFORMAT desync 根因修復：全 479 desync **1 → 0**。
- unknown **20 → 0**、family **29 → 0**（全 479；同 458 亦 0/0）。
- 全 479 restored 699,670/739,874＝94.57% →
  **699,939/739,927＝94.60%**（restored +269、分母 +53）。
- 同 458 restored 680,519/719,129＝94.63% →
  **680,699/719,134＝94.66%**（restored +180、分母 +5）。
- 逐支：改善 62 支、**退步 0 支**、分母變化 3 支（皆 VB1
  Case Currency 重同步誠實切分，見下）、desync 變化 1 支
  （WFORMAT 1→0）。errors 0。
- Tier B 定案一批：explicit GUESS reason 合計減少 213
  （FAR_STUB 50、DISPATCH_126 28、GRAPHICS_FRAME 27、
  DISPATCH_84 18、DISPATCH_52 16、DISPATCH_8 16、
  PRINT_ITEM 14、DISPATCH_26 11、RECORD_COPY 7、
  DISPATCH_138 6、RUNTIME_STMT_AL6D 5、DATE_SET 4、
  GRAPHICS_COORD 4、CASE_TEST_VARIANT_EQ 1、OCT_FN 1）；
  另 unknown/family 清零 49、underflow 等連帶減少，
  expr_operand_lost +1（WFORMAT 重同步後新敘述，誠實計）。

## 量化（同口徑，quant_v39.py / quant_v39.json）

語料列法同 v38（`work_v38/quant_v38.py` plan，實際 479 支；
新盲測來源 `work_v38/e_blind/sources.json`）。量化腳本
`quant_v39.py`（Pool 8、checkpoint `quant_v39.json.jsonl`），
逐支對照 `compare_quant.py` → `quant_diff.log`。

| 組 | v38 | v39C |
|---|---|---|
| 全 479 | 699,670/739,874＝94.57%，desync 1 | **699,939/739,927＝94.60%**（+269／分母 +53），desync **0** |
| 同 458 | 680,519/719,129＝94.63%，desync 0 | **680,699/719,134＝94.66%**（+180／分母 +5），desync 0 |
| v38 新盲測 21 | 19,151/20,745＝92.32%，desync 1 | **19,240/20,793＝92.53%**（+89／分母 +48），desync 0 |
| 全 479 VB1 | 168,907/208,083＝81.17%，desync 1 | 168,961/208,136＝81.18%（+54／分母 +53），desync 0 |
| 全 479 VB2 | 255,218/255,764＝99.79% | 255,381/255,764＝**99.85%**（+163） |
| 全 479 VB3 | 275,545/276,027＝99.83% | 275,597/276,027＝**99.84%**（+52） |
| unknown/family（全 479） | 20 / 29 | **0 / 0** |

分母變化 3 支（兩口徑並列，不灌分）：

- WFORMAT（VB1，新盲測）：425/542、desync 1 →
  **471/590、desync 0**（restored +46、分母 +48）。
  分母增加為 desync 尾段重同步後敘述誠實還原/切分，
  非灌分；百分比仍上升。
- ACCIS（VB1）：4,086/5,025 → 4,089/5,028（+3／分母 +3）。
- AREACODE（VB1）：777/1,010 → 780/1,012（+3／分母 +2）。
  兩支同為 Case Currency 通用規則連帶還原。

目標五支（census_v39b.log）：WFORMAT 471/590 desync 0、
WINTRAIL 626/628、WCUTIL 1,355/1,360、WCANVAS 2,382/2,383、
GD11 5,513/5,517；unknown/family/guess token 皆 0
（僅剩 exit_ambiguous、comment_only、underflow:method_obj、
bare_var_ident 既有長尾）。

改善最大：WFORMAT +46、WCUTIL +21、C-LINE +17、NEWSREAD +15、
WCANVAS +11、IconWorks +10、unarjsw +10、WINTRAIL +9、
WMORTPRO +9、BLINC +8、SotCalc20 +7、GTG +6、WINSTIME +6、
WIN$EASY +5（完整 62 支見 quant_diff.log）。退步 0 支。

## 實質修正（證據）

### 1. VB1 WFORMAT desync：Select Case Currency 分支族缺標

根因：WFORMAT `FormatButton_Click` 為 Select Case Currency。
Case 雙標籤分支族入口以描述字 `6c00` 間隔成組，operand 恆
`[下一 Case 標籤, 本體標籤]` 共 4 bytes。舊表缺 Currency/
Long 入口 override，模擬器 oplen=0，operand 字被誤讀為
token；其中 `0160` 模擬 oplen 3 為奇數，整段錯位至 desync
（證據 wformat_words.log、dis_vb1*.log）。

通用修正（非樣本模板）：

- `0B09 CASE_BRANCH_CURRENCY`：pop cx 型別標記、jcxz dup、
  add sp,8 丟 Currency、跳過雙 operand。
- `0B29 CASE_BRANCH_LONG`：add sp,4 形。
- `0AC2 CASE_DUP_CURRENCY`：描述字 `5600`，dup 8B 後分支，
  operand=首 Case 標籤 2 bytes（同 Double dup 形）。
- `24C7 LOAD_LOCAL_CURRENCY`（kind0B，push 8B）、
  `266D STORE_LOCAL_CURRENCY`（kind0C，pop 8B）。
- `0B64 END_SELECT_CURRENCY`（kind25，add sp,8）。
- 同步 OPLEN_OVERRIDE（0B09/0B29=4、0AC2=2）、
  CASE_BRANCH/CASE_DUP/LOAD_EXTRA/STORE_EXTRA/
  END_SELECT 集合。

修正後 pseudo 親看（wformat_pseudo.log）Select Case 正確
渲染（Case 360/1.2/720/1.44 → FormatType 1–4）。
同規則連帶修 ACCIS/AREACODE/WINSTOCK（VB1 +8，見量化）。

### 2. VB2 unknown/family：kind 入口長尾補標

主因同 v38 A 路：kind 入口 `mov ax,kind` 落入既有本體未標
（證據 dis1–dis4.log＋普查語境，census_v38/v39a.log）。

- 陣列族：`0126 LOAD_ARRAY_ELEM_LONG`（全域 Long 元素 load，
  同 VB3 0126）、`01E6 STORE_ARRAY_ELEM`（同 VB3 01E6）、
  `0706/076E LOAD_ARRAY_ELEM_ADDR_B`（元素 far 位址，
  Input #/ReDim 語境）、`02EF LOAD_ARRAY_ELEM_DOUBLE_B`
  （區域 Double 元素 fldl；本體 `02F2` 舊標 STORE 與 fldl
  不符，本輪更正為 LOAD）、`03AC STORE_ARRAY_ELEM_DOUBLE_B`
  （fstpl）。
- `5FDA STORE_FIELD`（kind12 欄位 word store，本體 5FDD）、
  `30E0 STORE_LOCAL_SINGLE_C`（kind0C fstps 經 desc，
  本體 30E3）、`37F7 CMP_NE_INT`（cmp/je 跳過 dec，
  本體 37FA；對照 CMP_EQ jne 形）、
  `4247 CASE_TEST_VARIANT_EQ`（cx=3AA7 續段 je dec、
  dx=-1 型別表，同 4251 族，Case -1 語境）。
- `4ED3 OBJECT_VARIANT_ARG_FRAME`（WCUTIL unknown 20 全此）：
  call 5E35 lods frame 偏移、`[bx]=9`（Variant Object 型別）、
  pop far 物件入框、push ss/bx、jmp AddRef 登記；語境恆
  GET_PROP_IDX 物件後作呼叫引數，堆疊 identity。

結果：WCUTIL +21（unknown 20 清零＋5C42 定案 1）、
WCANVAS +11、WINTRAIL +9、GD11 +2，family/unknown 全清。

### 3. Tier B 猜測身分定案一批

證據：handler 靜態反組譯（dis_guess1–6.log、dis_curdir.log）
＋全語料 context harvest（harvest_v38.json/guess_ctx.log，
v38 基線 225 rows）。dispatch id 由 inline byte+1 讀出，
與既有定案 id 序列互證。

VB2：

- `3524 FILE_INPUT_VAR_F`（id126，恆 FILE_INPUT_SETUP..END
  間消費 farref/陣列元素，同 id123/124/127/134 族）−28。
- `19E1 RND_FN_ARG`（id26，fstps 引數、fld Single 回傳，
  Int(Rnd*n) 語境，同 VB3 19FB）−11。
- `4FDF ENVIRON_FN`（id8，字串字面值→String/Variant，
  同 VB3 52A9 已定案）−16。
- `4FEB SHELL_FN`（push 2、ax=121、lcall ffff:030a；
  舊標中段 4FF0，編譯器 emit 前段；堆疊 [style,cmd]，
  同步修正引擎 pop 順序，舊版渲染 Shell(0,"str") 顛倒）。
- `535E PRINT_ITEM_INT_SEMI`（al=75，同 VB3 6045 分號形）、
  `5364 PRINT_ITEM_INT_C`（al=76，Print 整數項目證實，
  分隔符形未定案、比照 al6c 渲染不加分隔符明標）−14。
- `5093 DATE_SET`（id63，Date = 值語境）、
  `689F OCT_FN`（id67，OctMenu/"in octal notation"）−5。
- `508D CURDIR_FN_ARG`（id84，緊鄰 id83 CURDIR_FN 無引數形；
  恆一字串引數（"c"/Drive Path）回路徑，Dir$/Kill/Path
  比較語境，定案 CurDir$(drive) 帶引數形）−18（含 VB3）。
- `5C42 ARG_FRAME_CLEANUP_D`（cx=8 call 5E35 取 frame、
  jmp 5C0B 框欄位 call 1EC4；恆 CALL_PROC_C 後、
  STORE_LOCAL_VARIANT 前，operand 與 ARG_FRAME_CALL_B
  配對，非圖形，identity）−27（GRAPHICS_FRAME_GUESS
  30→3，剩 27CC/2891 真圖形 frame 形維持 Tier B）。
- `22E4 GRAPHICS_COORD_10_H`（di=10 座標對槽，同
  22CD/22DA/22EE 族）、`2364 GRAPHICS_COORD_SINGLE_E`
  （fld1/fcomp/fstps [bp+42] Circle Single 參數槽）−4。

VB3：

- `36B0 FILE_INPUT_VAR_G`（id138，Input # 陣列元素）−6。
- `1A1E DATE_CONVERT_ID52`（id52，同 VB2 1A04）−16。
- `43F2 CASE_TEST_VARIANT_EQ`（cx=3C79 比較表，
  同 43FC 族）−1。
- `5393 DATE_SET`（id63）、`538D CURDIR_FN_ARG`（id84，
  同 VB2 對應入口）。
- `52B5 SHELL_FN`（kind121 本體入口，舊標中段 52BA）。
  FAR_STUB_GUESS 50→0（VB2 28＋VB3 Shell 9＋Point 13）。
- `2A36 POINT_FN`（di=10 座標轉換、test [bp+2a],4、
  lcall 圖形、push dx/ax Long，同 2A69 族；
  GFX frame+x/y→顏色語境）。
- `76AF RECORD_COPY`（pop cx/di/es、pop si/ds、
  rep movsw/movsb 本體證實，堆疊 [src,dst,size]，
  UDT 賦值）−7。
- `6039 PRINT_ITEM_LONG_B`（al=6D Print Long 項目；
  舊標曾被 RUNTIME_STMT_AL6D_GUESS 覆寫，本輪回復，
  分隔符形未定案明標）−5。

引擎同步：Shell pop 順序、RECORD_COPY/DATE_SET/OCT_FN
專門分支、FILE_INPUT_VAR_F/G 入專門分支、CURDIR_FN_ARG
分支、PRINT_ITEM_INT_C 入 Print 清單、
GRAPHICS_COORD_10_H 入座標對集合、
GRAPHICS_COORD_SINGLE_E 入 Circle 參數槽分支。

## 誠實降級／未解（維持 Tier B，不計 restored）

全 479 剩餘 explicit GUESS（quant_v39.json）：

- GRAPHICS_ARC_FRAME_GUESS 11：GFX frame＋4 座標終端，
  handler 座標差/縮放後 jmp 圖形 frame 本體；Line vs
  Circle 與參數模型未分辨，維持 Tier B。
- DISPATCH_29_GUESS 5：堆疊 [value,target_ref] 終端指派，
  handler Variant 型別分派轉換形；身分未閉合。
- DISPATCH_66_GUESS 4：值轉字串（Str$/Hex$ 未定）。
- GRAPHICS_FRAME_GUESS 3：27CC（VB2，圖形 frame 欄位
  初始化）/2891（VB3）真圖形形，與 5C42 框清理不同，
  維持 Tier B。
- DISPATCH_82/125/76_GUESS 各 3、LODS_OP_GUESS 3：
  終端消費/物件 desc load 推定，證據不足。
  （id125 疑 MkDir/RmDir 但語境不合，不硬定。）
- DISPATCH_7_GUESS 2（疑 Space$）、COERCE_TAG_GUESS 2、
  DISPATCH_93_GUESS 2（疑 Seek 函式，v38 維持 Tier B
  前史；本輪證據仍未閉合，不硬定）、
  RECORD_ELEM_LOAD_GUESS 2、LONG_CHECK_GUESS 1、
  VARIANT_COMPARE_GUESS 1、DISPATCH_69_GUESS 1。
- GRAPHICS_FRAME_NO_OBJ 12：Print/圖形項目缺 frame 物件，
  既有降級明標，非本輪新增。
- Print al=76（PRINT_ITEM_INT_C）/al=6D
  （PRINT_ITEM_LONG_B）分隔符形未定案，渲染不加分隔符，
  與既有 al6c/6d 口徑一致明標。
- VB1 comment_only 39,016（全 479 VB1）為既有口徑長尾，
  非本輪範圍；expr_operand_lost +1 為 WFORMAT 重同步
  新敘述誠實計數。
- GUI 未改，test_gui 未測；Windows 真機未測。

## 計數誠實

- 實質修正：VB1 6 token＋集合/override、VB2 kind 入口
  12 token、Tier B 定案 VB2 12 token／VB3 9 token、
  引擎分支 7 處（含 Shell pop 順序文字更正）。
- 驗證：目標五支 census、全 479 量化逐支對照、
  patch 實套 byte-for-byte、test_decoder/test_samples。
- 部分完成：Tier B 剩餘 46 explicit GUESS（上列）維持
  Tier B；Print 分隔符形 2 類未定案明標。
- 跳過待證據：DISPATCH_93 Seek、GRAPHICS_ARC_FRAME
  Line/Circle、DISPATCH_29/66/76/82/125/7 身分。

## 測試

- test_decoder（副本路徑 test_decoder_v39c.py）：
  **254 PASS、ALL PASS**（test_decoder.log）。
- test_samples（副本路徑 test_samples_v39c.py）：
  **215 PASS、ALL PASS**（test_samples.log）。
- patch 實套：patch_verify/ 以 v38 基線套
  patch_decoder.diff，結果與 vb1_decoder.py
  byte-for-byte 一致（SHA-256
  178573f44d963d1dbb5ea441aaa490a641b7c0a9e6ceb8d5eef6c442dff529af）。
- GUI 未改未測；Windows 真機未測。

## 交付物

- `patch_decoder.diff`：相對 v38 基線 unified diff
  （10 hunks），於 vb1_decoder/ 根目錄
  `patch -p1 < work_v39/c_tail/patch_decoder.diff` 套用。
- `report.md`：本報告。
- `quant_v39.py`／`quant_v39.json`／`quant_v39.log`／
  `quant_v39.json.jsonl`（checkpoint）：量化腳本與結果。
- `compare_quant.py`／`quant_diff.log`：逐支對照。
- `vb1_decoder.py`（修改版）、`backup_v38_decoder.py`
  （v38 基線，SHA-256 ec398775…090a）、`apply1.py`／
  `apply2.py`（套用腳本）、`census.py`／census_*.json/log、
  `harvest_guess.py`／harvest_v38.json/log、guess_ctx.log、
  dis*.log（handler 靜態反組譯證據）、wformat_*.log、
  test_decoder_v39c.py／test_samples_v39c.py 與 logs、
  patch_verify/。
