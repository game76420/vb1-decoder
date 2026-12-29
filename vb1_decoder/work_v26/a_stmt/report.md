# VB 解碼器第二十六輪 A 路報告（敘述長尾／完整簽名）

## 結論

- 全 206 支（同 v25 口徑、分母不變）：365,901/394,002
  =92.87% → **368,048/394,002=93.41%**（+2,147 敘述，
  +0.54pp），desync 0、errors 0，206 支逐支無退步、
  分母逐支不變。
- 完整簽名（主31+盲21 中 VB2/VB3 34 支，4,228 程序）：
  3,397/4,228=80.35% → **3,425/4,228=81.01%**（+28，
  來自 seg3 描述子正確歸屬，非型別推定灌分）。
- 主程式 `vb1_decoder.py`／`vb1_gui.py` 未修改；只產出
  本目錄 patch 與副本。樣本/runtime/VBX 只靜態分析，
  未執行、未打包、未上傳。

## 量化前後（同口徑，plan206）

| 範圍 | v25 基線 | v26A 後 |
|---|---|---|
| 全206 | 365,901/394,002=92.87% | 368,048/394,002=93.41% |
| VB1（68） | 74,122/92,780=79.89% | 74,122/92,780=79.89% |
| VB2（67） | 132,144/135,814=97.30% | 133,085/135,814=97.99% |
| VB3（71） | 159,635/165,408=96.51% | 160,841/165,408=97.24% |
| 主31 | 42,244/46,461=90.92% | 42,263/46,461=90.96% |
| v22盲21 | 54,007/57,053=94.66% | 54,574/57,053=95.65% |
| v25盲21 | 40,848/43,014=94.96% | 41,067/43,014=95.47% |

reason 池變化（全206）：call_unresolved 661→0、
expr_operand_lost 1,408→1,020、underflow:field_base
374→0、underflow:field_val 315→0、
digit_method_receiver_lost 404→205、family 379→189、
CURRENCY_OP_GUESS 177→0、LONG_OP_393E_GUESS 145→0、
CURRENCY_CMP_GUESS 86→0、LONG_ADD_GUESS 71→0、
underflow:call_arg 624→571、unknown 505→492。
微增：underflow:assign_ref_val 13→15、
underflow:array_val 3→5（寬度模型副作用，逐支 restored
仍無退步）。

## 改了什麼（證據分級）

### 證實（handler 直讀／重定位 farcall 目標體）

1. **VB2 數學 dispatch**：handler 6-byte dispatch entry
   inline byte+1=dispatch id，VB3 同 id 定案對照：
   0x3A15 Sin（id152）、0x3A1B Cos（144）、0x3A21 Tan
   （153）、0x3A2D Exp（145）原為 family 殘餘；
   0x3A33（VB2）／0x3BB9（VB3）handler 為 `fsqrt`，
   原誤名 LOG_FN，改 SQR_FN 並加 step。
2. **Long Mod/Div/Mul 誤名更正**：NE 重定位走鏈至
   seg58 目標體：1CA0 回餘數（符號隨被除數）=Mod、
   1C06 回商=Div、0100 有號乘+溢位檢查=Mul。
   VB3 0x3924 LONG_DIV→LONG_MOD、0x393E
   LONG_OP_393E_GUESS→LONG_DIV、0x3A63
   LONG_ADD_GUESS→LONG_MUL；VB2 0x379E→LONG_MOD、
   0x37B8 LONG_MUL→LONG_DIV、0x38DD MARK_LONG_B
   →LONG_MUL。新增 LONG_MOD binop（Mod，寬2）。
3. **Currency 比較方向**：farcall seg58:0290 回符號，
   tail 變換定方向，kind 字交叉：0x3CB0 EQ、0x3CC4
   NE、0x3CD7 LE、0x3CE9 GE、0x3CFC LT、0x3D0D GT，
   原全為 CURRENCY_CMP_GUESS。新增 binop 對應。
4. **Currency←Integer**：VB3 0x0E9D pop ax farcall
   seg58:02CF 乘 10000 定標，原 CURRENCY_OP_GUESS
   →CURRENCY_FROM_INT（identity，堆疊頂寬度改 4）。
5. **STORE_FIELD_DWORD_B 是位址計算非 store**：VB2
   0x5FC3 handler lods desc; pop base; add [desc+6];
   push addr。原模型彈 base+val 渲染指派，致
   field_base/field_val underflow 池（
   VirtualElectronicScorebook 370/305）。改 identity。
   另修通用 LOAD_FIELD_/STORE_FIELD_ 分支先攔截
   _FIELD_DWORD_B 使專屬分支不可達之根因。
6. **field_string 兩形分名**：handler 前綴分類——
   pop-base 形（26 ad 93 58…：VB2 6399/63B2、VB3
   70D5/70EE）維持 LOAD/STORE_FIELD_STRING，step 改
   彈 base 渲染 `base.field_string_xxxx`（舊版不彈
   base 致殘留/接收者錯位）；desc-only 形（26 ad 93
   8b 47 fe…：VB2 326F/326C/3296/3282/3293/66B3、
   VB3 32AF/32B2/32EF/32EC/32F8）改名
   LOAD/STORE_FIXED_STRING_DESC，不彈 base。
7. **seg3 描述子全域 chain 以 w10 過濾**：w13 chain
   交錯多模組描述子，w10 為模組識別。舊守衛全有全無
   失敗退回連續表致 desc 錯配（Spades27/
   TwoHandedSpades/GradeBook302 call_unresolved 共
   661）。改走全域 chain、以 table 首筆 w10 過濾、
   code_off 排序驗證（首筆 0、嚴格遞增、next 相接、
   末筆不越段長）後採用，失敗才退回舊法。
   call_unresolved 661→0，完整簽名 +28。
8. **VB2 引數框 family**：0x5B81（mov dx/cx jmp 引數
   框本體）→ARG_FRAME_CALL_B、0x5C34→
   ARG_FRAME_CLEANUP_B、0x5DB5（fstpl frame 槽+push
   far）→DOUBLE_ARG_FRAME_B。VB3 0x31BC kind 入口
   收斂 LOAD_GLOBAL_ADDR_C 本體（lods/push ds/push
   ax）→LOAD_GLOBAL_ADDR_C。

### 模型修正（上下文+寬度證據）

9. **堆疊寬度模型**：通用 load 寬度補 ADDR/LONG/
   SINGLE/DOUBLE=2、CURRENCY=4；identity 型別轉換
   （*_TO_SINGLE/DOUBLE/LONG=2、*_TO_CURRENCY=4、
   *_TO_INT=1）改堆疊頂寬度。根因：LOAD_GLOBAL_ADDR
   寬度誤 1 使 CALL_METHOD 引數區多彈接收者
   （digit_method_receiver_lost 404→205）。

## 完整簽名：call-site census（新證據，結論為不可證）

`sig_census_calls.py`／`sig_census_calls.txt`，口徑
主31+盲21 VB2/VB3，解析呼叫點 5,163：

- 呼叫端 nargs 與描述子 nparam 一致 2,992/3,005
  （99.6%，13 例 +1），nparam 交叉驗證成立。
- 事件程序被直接呼叫僅 8 次，無法以事件 ground
  truth 驗證 coercion→型別映射。
- 非事件多呼叫點目標 253 個中，coercion/引數框
  token 序列全站一致僅 57 個——序列反映引數式型別，
  非參數型別。呼叫前尾 token 以
  LOAD_LOCAL_VARIANT_ADDR 為主（748），僅能推定
  Variant ByRef 傳遞，不計證實。
- 結論：非事件參數型別/ByVal-ByRef 維持未解明標，
  不灌分；本輪簽名 +28 全來自 seg3 描述子歸屬。

## 測試

- `test_decoder_v26a.py`（v25A 測試複製，副本上跑）：
  **251 PASS／3 FAIL**。同一測試對未修改 v25 主程式
  亦 251 PASS／3 FAIL（MARK-only 降 partial、Image
  prop8、CommandButton Enabled8），3 FAIL 為既有
  （測試副本舊於整合主程式），非本輪退步。
- patch 驗證：對現行主程式新鮮副本 `patch -p1`
  套用 `vb_decoder_v26_a.patch` 成功，與副本逐位元
  相同。
- 副本 SHA-256
  `bf02e33c95ab763b0da58f1b2db8f2471bef0d04ad6c6153b7a8da2a6d66648e`；
  patch SHA-256
  `736f41a5fced0b59c29cd141e0d5e06ec2c276aba8907bc8ebdbcbba26d2a13f`
  （338 行）。
- test_samples／test_gui 未跑（整合者統一）；
  Windows 真機未測。

## 產出（work_v26/a_stmt/）

- `vb_decoder_v26_a.patch`（對 vb1_decoder.py unified
  diff；vb1_gui.py 無需改）
- `vb1_decoder.py`（修改後副本）、`report.md`
- `quant_v26a.py`、`quant_after_all206.json`、
  `quant_after_mainblind.json`
- `sig_census_calls.py`／`.txt`
- harvest/cluster/edit_batch*.py 證據與編輯腳本、
  test_decoder_v26a.py/log、test_decoder_base.log

## 未解（明標）

- 非事件參數型別/ByVal-ByRef：描述子、參數存取、
  呼叫端 coercion 三來源均無證據（見上）。
- LOAD_DESC_OBJECT_GUESS 224（WordsearchMania 171）：
  receiver identity 與堆疊效應未全 reconciled。
- ON_ERROR_GUESS、CASE_RANGE_UNMODELLED 116、
  GRAPHICS_FRAME_NO_OBJ、LODS_OP_GUESS 266、
  VARIANT_LOAD_7570_GUESS、DISPATCH_87/129/150 等
  Print/dispatch 族。
- call_indirect_unresolved 686、underflow:call_arg
  571：PUSH_0 frame 槽模型未有 handler 證據，不做
  blanket pop heuristic。
- unknown 492：VB3 0x09CB/0x76A8（陣列元素位址）、
  0x3654（疑 BOS/行號，分母影響須先證）、0x70B8/
  0x773A/0x7281、token 0/1（疑 operand 誤切）等。
- expr_operand_lost 1,020：LOAD_LOCAL_VARIANT_ADDR
  wrap-top、Ultima21 陣列 store 形等未逐形證實。
