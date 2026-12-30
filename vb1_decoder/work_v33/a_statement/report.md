# VB 解碼器第三十三輪 A 路（敘述率／VB1 口徑）報告

> 工作方式：未改主程式 `vb1_decoder.py`／`vb1_gui.py`／README；副本在
> `work_v33/a_statement/vb1_decoder.py`，patch 為 `patch_decoder.diff`
> （diff -u 對原主程式，SHA-256 `0361dcad…d16e` 基線）。
> 樣本／runtime／VBX 只靜態分析（objdump 反組譯 handler），絕不執行。

## 1. 雙口徑（嚴格不變＋可執行並列）

### comment_only 本質查證

VB1 子集 census（ACCIS＋LabStats，comment_only 1,695）顯示兩類：

- **編譯器標記**（render `restored=True`、無對應源碼敘述）：End If/Else
  標記 kind35（token 0x2a5f）576、PROCENTRY 參數描述子（0x3f82）434、
  程序尾清理 epilogue（0x3fd6/0x135e）433、Declare 記錄（0x3721）91、
  ENDPROC（0x135e）50、PROCINIT（0x3705）8、Select dispatch 清理、
  陣列描述子引用（Dim 宣告段）等。
- **真未還原敘述**（render `restored=False`，文字 `' 未還原: ...`）：
  如 `REDIM_ARRAY_DESC(32768,1180) DESC_ACCESS`，子集 3 例。

舊版 VB1 可執行分母把全部 comment_only 與 Return/Exit 歧義都排除，
連真未還原敘述也排除，exec 率偏高（灌分）。本輪修正：

- `comment_only` 拆 `marker_only`（標記）／`unrestored_comment`（真未還原）。
- **嚴格口徑** `restored/statements` 不變，為標題數字。
- **可執行口徑** `restored_exec/(statements-marker_only)`；未還原註解與
  Return/Exit 歧義仍計分母。`pseudo_statements_exec` 語意因此改變（誠實
  修正，exec 率會比舊定義低）。
- VB2/VB3 comment_only 經子集 census（25 例：24 例單 token
  ERR_HANDLER_POP 清理、1 例 frame cleanup）皆為編譯器清理標記，
  `marker_only=comment_only`、`unrestored_comment=0`（依建構分類明標）。
- `format_report` VB1/VB2/VB3 皆並列雙口徑＋標記數＋競品註記：
  「競品宣稱 98.1% 分母定義未知：含標記對照嚴格、排除標記對照可執行，
  不直接宣稱超越」。GUI 未改（本路不動 GUI，整合時需另套）。

### 量化（全 353 支）

基線＝`work_v32/quant_v32.json`（主程式 SHA 與本輪基線一致）；
本輪＝`quant_after2.json`（errors []、desync 0）。分母變化淨 +3,126
（STMT_ENTRY_VAR 邊界拆分增加、Dim 宣告併併減少，68 支分母有變，
逐支清單見下；非灌分，嚴格率仍升）。

| 範圍 | 嚴格 restored/statements 前→後 | 嚴格率 | 可執行 restored/(statements−marker) | 可執行率 | marker／unrestored_comment |
|---|---|---|---|---|---|
| 全 353 | 568,444/602,494 → 571,968/605,620 | 94.35% → 94.44% | 571,968/574,709 | 99.52% | 30,911／151 |
| 全 332 | 532,191/562,904 → 535,570/565,911 | 94.54% → 94.64% | 535,570/538,161 | 99.52% | 27,750／142 |
| VB1 117 | 139,244/170,529 → 139,333/170,529 | 81.65% → 81.71% | 139,333/139,714 | 99.73% | 30,815／151 |
| VB2 116 | 203,736/205,216 → 203,870/205,128 | 99.28% → 99.39% | 203,870/205,084 | 99.41% | 44／0 |
| VB3 120 | 225,464/226,749 → 228,765/229,963 | 99.43% → 99.48% | 228,765/229,911 | 99.50% | 52／0 |

競品 98.1% 對照：若其分母含編譯器標記，對照嚴格 94.44%（VB1 81.71%）；
若排除標記，對照可執行 99.52%（VB1 99.73%）。標記佔全分母 30,911/605,620
＝5.10%，VB1 佔 30,815/170,529＝18.07%，即 VB1 嚴格與可執行落差幾乎
全由標記分母造成。競品分母定義未知，不宣稱超越。Strict-A 可執行
（VB1）125,425/139,714＝89.77% 另列，不與上述混計。

reason 變化（全 353）：expr_operand_lost 277→113、
underflow:array_idx 181→32、VB1 partial_unrestored 319→230、
spurious_literal 97→36、unknown 108→86、bare_residual_unconsumed
139→120、bare_array_fragment 71→58、family 114→109、
call_indirect_unresolved 45→45（未動）、comment_only 31,079→31,062；
新增 underflow:graphics_coord 0→1、array_elem_base 2→3、
object_assign 3→4（誠實列）。

逐支退步清單（restored 減少，僅 4 支，皆 Dim 併併邊界修正，
partial 數持平或減少）：VirtualElectronicScorebook 4950→4949
（分母 4967→4965、partial 17→16）、qfcs 1903→1902（1908→1907、
partial 5→5）、WIN$EASY 17084→17083（17264→17259、partial
180→176）、COOK 1155→1153（1166→1161、partial 11→8）。
分母變化 68 支：減少最大 FontMonster31 −25、PGTW −15、GradeBook −10
（Dim 併併）；增加最大 InvestorsToolkit +653、HebrewCalendar +433、
ECNEUQES +251、Z-SHARE +211、DISKERS +182、TwoHandedSpades +179、
Spades27 +163、FontMonster +154、ViaPrint15 +122、DAEDALUS +119
（STMT_ENTRY_VAR 拆分，restored 同步增加）。完整逐支數在
`quant_after2.json` 對 `work_v32/quant_v32.json`。desync 全 353 支 0。

## 2. 長尾 handler 修正（皆靜態 handler 證據）

1. **VB1 UDT 欄位指派目標**（partial `?.field_xx = ?`）：token 族
   0x27d6/0x27d9/0x27dc/0x27df/0x27e2/0x27e5 handler `lods operand;
   push ds; push ax` 推 far 位址，STORE_UDT_FIELD pop target far 後
   pop value。舊版 simulate 不推目標。ACCIS partial 52→13、
   LabStats 26→5（子集實測）。
2. **GET_PROP_IDX_D 小 prop id**（DAEDALUS）：VB3 0x4ea9 handler
   call 0x4eea pop dx/bx/es＝obj far＋索引，operand [dim,15] 小 prop id
   形同樣彈 obj。舊版只在 operand≥0x8000 彈 obj，obj 誤作索引、真索引
   殘留。渲染 `obj.prop_0f(idx)`。例外 VB2 0x4b7a／VB3 0x4d51 為 descriptor-obj 形
   （lods desc 解析物件，只彈索引，GradeBook/MathWiz 形），token 專屬
   分流保留舊渲染（首輪全量化 underflow:prop_idx 391 定位後修正，
   MathWiz 2075→2080、MapDraw 2300→2302 子集驗證）。
3. **GET_PROP_IDX_B 小 prop id**（FontMonster31）：VB2 0x4cf0
   call 0x4836/0x4d13 pop dx/bx/es。舊版 generic 分支小 prop id 不彈
   obj。渲染 `obj.prop_08(obj.prop_07)` 形。
4. **陣列 far base load/store**（WEREWOLF/Hurri101）：LOAD_GLOBAL_ADDR_B
   推全域 far 位址、LOAD_ARRAY_ELEM_E（0x0729 call 0x0b57）推元素 far
   位址；陣列位址計算（VB2 call 0x63f4/0x63f9）index 在 base far 之下，
   恆彈 base＋索引（store 再彈 value）。以內部標記 `addr:`/`elemaddr:`
   區分，pop 時剝除不外洩；elemaddr 渲染 `base.var_desc(idx)` 保留
   base 與描述子身分（X/Y 不塌陷），不宣稱真源碼名。
   WEREWOLF expr_operand_lost 41→0、Hurri101 56→0（子集）。
5. **Dim 陣列宣告／0x47FC 非 BOS**（GradeBook/PGTW/Tyahoo/FontMonster31）：
   VB2 0x47fc handler inc si 跳 operand、無 dec 事件計數＝宣告標記非
   敘述邊界（真 BOS 0x4705/0x4714 有 dec）。舊版 BOS_OP 切分致 bound
   spurious_literal＋ADDR_B underflow:array_idx 兩 partial。改名
   MARK_DIM_ARRAY、is_bos 排除，宣告形渲染
   `Dim desc(bound) ' 陣列宣告（型別未定）`。型別未定、Dim/ReDim 精確
   語法未證，明標不宣稱。分母效應：兩 partial 併一敘述，分母減少
   （邊界修正，逐支列於退步/分母變化清單）。
6. **STMT_ENTRY_VAR 為敘述邊界**（DAEDALUS/ViaPrint15）：VB3 0x4958
   handler dec 事件計數＝敘述入口。舊版兩指派併一敘述。分母增加
   （DAEDALUS +119、ViaPrint15 +122，邊界修正非灌分，restored 同步增）。
7. **FOR_SINGLE_STEP_SETUP／NEXT_SINGLE**（ViaPrint15 unknown 14→0）：
   VB3 0x1ace handler fstps step/limit、pop var far、fsts start、比較後
   `mov si,es:[si]` 跳出；0x1d60 pop var far、flds limit/fadds step/
   fsts var、跳回。operand=[frame,跳轉目標] 共 4 bytes，舊版目標字
   誤解 unknown token。舊名 LOCAL_CLEANUP_B 更正。
8. **VARIANT_BOOL**（BLACKOUT unknown 2→0）：VB2 0x4697 pop tag、
   cmp 8、call 0x46b8 Variant→Bool，identity 堆疊模型。
9. **Currency 轉換 identity**（WealthPartner family 18→13）：
   0x1137/0x1120 fildll Currency/fdivs 10000、0x0eed fildl/fmuls 10000/
   fistpll Currency。

## 3. 子集實測（對 v32 quant 逐支）

| 樣本 | restored/statements 前→後 | desync | 主要 reason 變化 |
|---|---|---|---|
| DAEDALUS | 10478/10574 → 10623/10693 | 0 | expr_operand_lost 22→0、分母 +119 邊界修正 |
| ViaPrint15 | 4829/4856 → 4965/4978 | 0 | unknown 14→0、分母 +122 |
| Hurri101 | 2288/2345 → 2343/2345 | 0 | expr 56→0、underflow:graphics_coord +1 |
| WEREWOLF | 1741/1827 → 1782/1827 | 0 | expr 41→0 |
| ACCIS (VB1) | 4039/5025 → 4078/5025 | 0 | partial 52→13、marker 931、unrestored_comment 3、exec 4078/4094 |
| LabStats (VB1) | 3473/4260 → 3494/4260 | 0 | partial 26→5、marker 761、exec 3494/3499 |
| FontMonster31 | 5368/5445 → 5380/5420 | 0 | expr 16→0、underflow:array_idx 37→0、分母 −25 Dim 併併 |
| PGTW | 4918/5027 → 4928/5012 | 0 | underflow:array_idx 48→21、expr 6→0、分母 −15 |
| GradeBook | 12530/12682 → 12530/12672 | 0 | underflow:array_idx 18→0、spurious 11→2、分母 −10 |
| Tyahoo | 922/934 → 922/928 | 0 | underflow 12→0、spurious 6→0、分母 −6 |
| WealthPartner | 1643/1666 → 1646/1666 | 0 | family 18→13 |
| BLACKOUT | 2358/2373 → 2360/2373 | 0 | unknown 2→0 |
| Measures11 | 1871/1902 → 1872/1903 | 0 | marker 13 |
| CDPROW/Parsec | 不變 | 0 | 未解形未動 |

## 4. 未解（誠實降級／不猜）

- **CDPROW expr_operand_lost**：Variant cleanup（VB3 0x7551）型別相依
  彈暫存，源碼運算式與堆疊消耗未證，不猜。
- **WinFin25 Variant/FPU 殘留**：cleanup/FPU 堆疊模型未證。
- **unknown 殘**：Measures11 0x538d（CurDir 族變體身分未證）等；
  LOCAL_CLEANUP_B 目標字形已解，其餘逐 token 未證不命名。
- **family 殘**：Parsec ARRAY_FAMILY 疑 inline 資料/operand 誤解；
  WealthPartner Variant/Currency 比較族（0x3b87/0x3b76/0x3b2a）運算子
  未定；BLACKOUT PROP family（0x4a20/0x4a89）堆疊模型各形不一致未證；
  FontMonster31 PROP/CTL_FAMILY object_assign。
- **call_indirect 殘 45**：DAEDALUS 38、Measures11 4 等，模板投票無
  一致證據，不猜目標身分。
- **VB1 partial 殘**：REDIM_ARRAY_DESC/DESC_ACCESS（真未還原註解，
  計入可執行分母）、Else DESC_ACCESS、DECL_CALL_CLEANUP 尾等。
- **PGTW underflow:array_idx 殘 21**：ADDR_B 單獨敘述、索引在前敘述，
  pending-bare 未併形未證；LOAD_ARRAY_ELEM_STRING/CURRENCY_BASE 尾形。
- **Dim 型別與 Dim/ReDim 精確語法**未證，渲染明標型別未定。
- GUI 雙口徑顯示未改（本路邊界）；Windows 真機未測，靜態分析而已。

## 5. 測試

副本 `test_decoder.py`（僅改 BASE/樣本相對路徑、import 副本）：254 PASS、ALL PASS（`test_after.log`）。GUI 未改未測。
