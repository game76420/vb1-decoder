# VB 解碼器第三十七輪 A 路（敘述長尾 unknown1/family3/partial）

工作目錄 `work_v37/a_tail/`。主解碼器未直接修改；交付 patch 供整合。
樣本/runtime 只靜態分析（handler 反組譯讀 VBRUN200/300.DLL），絕不執行、不打包樣本。
證據分級：Tier A 計 restored；Tier B `*_GUESS` 明標 explicit，不計 restored。

## 交付物

- `vb1_decoder.py`：本路修改後解碼器副本（SHA-256 `927548d3…6d32`）
- `backup_v36_decoder.py`：v36 基線備份（SHA-256 `c22411e6…4f04`，與主解碼器及 `work_v36/quant_v36.json` meta 一致）
- `patch_decoder.diff`：對 v36 基線的 unified diff；於 `vb1_decoder/` 根目錄 `patch -p1 < work_v37/a_tail/patch_decoder.diff` 套用。已在 `patch_verify/` 實套，結果與 `vb1_decoder.py` byte-for-byte 一致
- `quant_v37a.json` / `quant_v37a.log`：全 437 支量化（同 v36 plan/one() 口徑，Pool4；逐支對照 v36）
- `census.json` / `census_ctx.log`（v36 普查）、`census_v37a.json` / `census_v37a.log`（修改後）、`dis1.log`–`dis5.log`、`dis_tables.log`（handler 反組譯證據）、`render_check.log`
- `test_decoder.log` / `test_samples.log`（副本路徑測試）

## 結論

unknown 1 與 family 3 全消除（ELIM1 0x3C3A 已在 v36 A 修；
剩餘 unknown1=FONTPRT2 VB2 0x4FFC、family3=MINICAL VB2
0x1478，以 quant_v36.json 逐支 reasons 查明）。partial 長尾
主因查明為三類通用誤標/未建模：陣列配置（ReDim）形被呈裸
陣列片段、VB3 陣列 kind 入口全誤標 LOAD_ARRAY_ELEM_ADDR_B
（store 形致指派遺失）、跨 BOS 運算式續接被守衛預先降級。
VBTEST2 58→80/80 全 restored、MINICAL 1,480→1,489/1,489、
TRAP 334→336/336、WINLABEL 3,161→3,195/3,195、
FONTPRT2 1,185→1,186/1,188、MP1 1,014→1,044/1,048、
ADDER30 1,517→1,527/1,529、ELIM1 2,401→2,407/2,415。

## 量化（全 437 支逐支對照 v36，分母不變，quant_v37a）

| 範圍 | v36 | v37A | 差 |
|---|---|---|---|
| 全 437 | 655,699 / 695,093 = 94.33% | 657,482 / 695,093 = **94.59%** | restored +1,783 |
| 全 416 | 641,400 / 679,673 = 94.37% | 643,142 / 679,673 = **94.63%** | +1,742 |
| blind36 21 | 14,299 / 15,420 = 92.73% | 14,340 / 15,420 = **93.00%** | +41 |
| main31 | 42,389 / 46,496 = 91.17% | 42,398 / 46,496 = **91.19%** | +9 |
| VB1（全 437） | 161,364 / 198,083 = 81.46% | 同左 | 0 |
| VB2（全 437） | 229,957 / 231,288 = 99.42% | 230,838 / 231,288 = **99.81%** | +881 |
| VB3（全 437） | 264,378 / 265,722 = 99.49% | 265,280 / 265,722 = **99.83%** | +902 |
| unknown / family | 1 / 3 | **0 / 0** | 全消除 |
| partial 總數 | 2,827 | **1,044** | -1,783 |
| desync / errors | 0 / 0 | 0 / 0 | 0 |

reason 變化（全 437）：underflow:array_idx 64→0、
explicit:VARIANT_TABLE_OP_GUESS 29→0、bare_array_fragment
72→21、spurious_literal 54→26、unknown 1→0、family 3→0；
誠實降級增加 bare_residual_unconsumed 163→235、
expr_operand_lost 53→76（見下）。逐支：改善 112 支
（+1,793，最大 GradeBook302 +188、WIN$EASY +152、
WEBMANIA +121、GradeBook +115）、退步 2 支（-10，誠實
降級，見下）、分母變化 0 支。

## 實質修正（Tier A，handler + 上下文證據）

### unknown/family 消除

- VB2 `0x4FFC` INPUTBOX_FN_XY（FONTPRT2 unknown 1）：xor ax
  jmp 5007 InputBox 本體（call 7094、lcall seg:0244 同
  5002 INPUTBOX_FN、call 5AD2 清理、push dx:ax），同 VB3
  52C7 INPUTBOX_FN_XY。堆疊 [回傳槽,default,prompt,title,
  x,y]，渲染 `Left$(InputBox("Change sample text", …,
  prop_05+1000, prop_06+1000), 20)`。
- VB2 `0x1478` / VB3 `0x1480` ISDATE_FN（MINICAL family 3）：
  cx=-1 預置、pop Variant tag、byte 表索引 handler 表；
  tag7 Date 回 -1、tag8 String 走日期解析（VB2 call
  4050）、其餘 tag not cx 回 0，push cx。MINICAL Text
  欄位後 `<> -1` 跳過「not a valid date」MsgBox 吻合，
  渲染 `IsDate(local.prop_0b) <> -1`。VB3 舊標
  COERCE_DISPATCH_TYPE_M1 更正。附 VB2 1482 cx=7 轉 Date
  型別入口（同 VB3 148A）、148A 通用型別轉換表入口
  identity 標籤補齊。

### Tier B 升級 Tier A

- VB3 `0x74E1` HEX_VARIANT_FN（TRAP VARIANT_TABLE_OP_GUESS
  2、全語料 explicit 29）：pop tag、jmp cs:[74CD+2tag]；
  tag2 Integer 入 74EE（ax=B8 dispatch id184 Hex$）、
  tag3/0 直入 74F6 dispatch 本體、tag4/5/7 FPU 值 12F3
  fistpl 轉 Long、tag6 Currency 12E4 轉 Long、tag8
  String 1365 dispatch 轉 Long、tag1 Null 錯誤。TRAP
  註冊碼 Asc 累加*69 後 Hex$ 比對語境吻合，渲染
  `local = Hex$(local)`。

### partial 長尾（通用形）

- ReDim 陣列配置形建模：077A 家族（0768/076E/0771/0774/
  0777/077A）描述子 far 位址 load + 敘述尾 0813/0816
  配置本體（pop far 位址、型別分派配置；0808 先設 ss
  flag=8000 為 Preserve），堆疊為各維 [lo,hi] 界限對、
  operand[0]=2*維數。舊版呈裸 `var(lo, hi)` 片段降
  partial（VBTEST2/WINLABEL/MINICAL/MP1/ADDER30/ELIM1
  主因），改渲染 `ReDim var(lo To hi, …)` /
  `ReDim Preserve …`（Dim 區域陣列同形，型別未呈現）。
  中運算式元素存取不影響（僅敘述尾配置形）。
- VB3 陣列 kind 入口更正（舊全標 LOAD_ARRAY_ELEM_ADDR_B）：
  003F push [bx] LOAD_ARRAY_ELEM_INT、00A1 pop [bx]
  STORE_ARRAY_ELEM_INT、015E/0175 flds
  LOAD_ARRAY_ELEM_SINGLE、0235 fstps
  STORE_ARRAY_ELEM_SINGLE（VBTEST2 陣列指派 18 句主因）、
  0751 Variant 元素 far 參照 LOAD_ARRAY_ELEM_VARIANT。
- 跨 BOS 運算式續接守衛豁免：bare_residual（堆疊殘留
  >=2、無渲染）為續接候選（如 ReDim 界限對在前句、
  配置在下句；MP1 PUSH_0/PUSH_0 + 配置句），第十二輪 E
  守衛不再預先降級，交 pending_bare 依下句是否消費
  回溯判定（未消費/未呈現仍降 partial，不灌分）。

## 誠實降級 vs 退步

- 逐支退步 2 支共 -10，皆誠實降級非渲染退步：
  Ultima21 -9、WMCSAVE -1。形狀為 ctl_N(idx) 裸片段
  （值+控制項索引殘留）：v36 守衛降級後堆疊回滾、下句
  重算同名片段使 pending 誤判「已消費」計 restored；
  v37A 守衛豁免後堆疊保留、下句實際未消費殘留，
  bare_residual_unconsumed 誠實降 partial。渲染文字
  不變（regress_check.log 對照）。
- reason 淨增 bare_residual_unconsumed +72、
  expr_operand_lost +23 同屬此類：續接候選未被下句
  消費/運算元遺失被揭露，不再被回滾掩蓋。

- 文字變化：ReDim 界限由裸片段改 `lo To hi` 形；
  `current_flag` 為界限下限身分名（目前物件 flag bit，
  原值 0/1 未定案，不猜 Option Base）；Hex$/IsDate/
  InputBox 由推定/裸呈改真名渲染；VB3 陣列 store 由裸
  `var(idx)` 改 `var(idx) = value`。
- 測試期望變化：test_decoder「第十三輪 E bare 字面值
  片段守衛降 partial」合成案例（LOAD+PUSH_1 跨 BOS 後
  MUL+STORE）現正確續接還原（partial 2→0），舊期望
  過時，整合時需更新該項期望（非退步）。

## 測試

- test_samples（副本路徑）：215 PASS、ALL PASS。
- test_decoder（副本路徑）：253 PASS、1 FAIL（上項守衛
  期望過時，見上；其餘全過）。
- GUI 未測（本路只改解碼器副本）；新 mnemonic 供整合者
  同步 GUI 表：ISDATE_FN、HEX_VARIANT_FN、INPUTBOX_FN_XY
  （VB2 新）、LOAD_ARRAY_ELEM_INT、STORE_ARRAY_ELEM_INT
  （其餘為既有 mnemonic）。
- Windows 真機 GUI 未測。

## 未解

- ELIM1 underflow:binop 8：Select Case Single 第三測試
  （Case Is > 1#）左運算元在 FPU、結構層誤呈 Case Else
  後裸 FCMP_GT，select 值續接未建模，未動。
- FONTPRT2 bare_residual 2：method_21 接收者遺失
  （(expr+150).method_21 引數移位），method 引數模型
  長尾，未動。
- MP1 DISPATCH_69_GUESS 1、GRAPHICS_COORD_GUESS 2、
  exit_ambiguous 1；ADDER30 DISPATCH_29_GUESS 2：身分
  未證，Tier B 維持。
- ReDim 型別（As 型別）與 Dim/ReDim 區別未呈現；
  current_flag 界限原值未定案。
