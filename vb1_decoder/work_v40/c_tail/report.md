# VB 解碼器第四十輪 C 路（VB1–VB3 敘述長尾）報告

日期：2026-12-31。工作目錄 `work_v40/c_tail/`。主程式未改；
交付 patch 供整合（相對 `work_v40/backup_v39_decoder.py`／
`backup_v39_gui.py`）。樣本/runtime 只靜態分析、絕不執行
（handler 證據皆 objdump i8086 靜態反組譯，見 dis*.log）。
證據分級不灌分：Tier B `*_GUESS` 僅定案證據閉合者；
通用規則，不做樣本模板。GUI 未改（patch_gui.diff 為空）。

## 結論

- family **44 → 0**（全 494；ONETOUCH 30＋THUNKVB 14，
  敘述計 +42，2 敘述各含 2 family token）。
- explicit GUESS 殘餘逐類定案：GRAPHICS_ARC_FRAME 15、
  GRAPHICS_FRAME 3（皆 Scale）、DISPATCH_29 5、DISPATCH_66 4、
  DISPATCH_82 3、DISPATCH_125 3、DISPATCH_76 3（Date/Time
  variant）、DISPATCH_7 2、DISPATCH_93 2、COERCE_TAG 2、
  DISPATCH_69 1、LONG_CHECK 1，合計 44 條定案；
  剩 LODS_OP 3、RECORD_ELEM_LOAD 2、VARIANT_COMPARE 1
  （合計 6）維持 Tier B 明標。
- ONETOUCH 1445/1477 → **1477/1477（100%）**；
  THUNKVB 109/123 → **123/123（100%）**；
  WINSTIME、SuperClock13、CtDiskCopy、DISKERS、EMAIL、
  SCHNEEM、ADDER30 皆達 100%（census 實測）。
- 量化（受影響子集 36 支＋主 31，同分母對照 v39）：
  受影響子集 120,632/120,906＝99.77% →
  **120,718/120,906＝99.84%**（restored **+86**、分母不變、
  desync 0）；主 31 不變 42,401/46,496；改善 31 支、
  **退步 0 支**、errors 0。+86 恰等於 family 敘述 42＋
  GUESS 定案 44，逐項對帳閉合。
- 全 494 quant 完成：713,647/753,844＝94.67% →
  **713,733/753,844＝94.68%**（+86、分母不變、desync 0、
  errors 0），與子集 delta 逐項對帳閉合；同 479
  699,939→699,979（+40）；新盲測 15 支 98.50%→98.83%。

## 實質修正（證據）

### 1. family 44（ONETOUCH/THUNKVB，VB2 kind 入口長尾）

- `1182 COERCE_VARIANT_LONG_C`（18）：push 型別碼 3、call
  6BEE dispatch id74；同族 117A push2 Int／119B push5
  Double。Mid$/Left$/Right$ 字串結果存 Long/Int 語境。
- `0720 LOAD_ARRAY_ELEM_ADDR_B`（12）：kind 鏈
  ax=0C0E/040E/000E、lods [dim,desc]、lea bx,[bx+6]、
  call 0B57、push dx/bx，同 0706 本體 072F；Declare 引數
  陣列元素位址語境。
- `0ED6 LONG_TO_SINGLE`（3）：fildl ss:[bx]、add sp,4，
  存 Currency／Double Variant 引數語境。
- `0E85 INT_TO_SINGLE`（2）：kind 鏈 ax=0CAB/006A、filds、
  pop ax，同 0E88 本體與 VB3 0E85 定案。
- `5B34 DOUBLE_ARG_FRAME_C`（7）：sub sp,8、fstpl ss:[bx]，
  無 operand，同 VB3 6834 DOUBLE_ARG_FRAME_B 形。
- `509F DATE_SET_VARIANT`／`50A6 TIME_SET_VARIANT`（各 1，
  VB3 `539F/53A6` 同構升級 DISPATCH_76_GUESS 3）：
  cx=1/0、jmp Variant tag 分派表、續段 push cx call
  dispatch id76 終端消費；緊鄰 5093 id63 DATE_SET 字串形；
  ONETOUCH/WINSTIME 恆 Now+偏移連續兩敘述先 Date 後
  Time、SuperClock13 字串單獨 Time，cx 對應由順序與
  語境互證。引擎渲染 `Date = …`／`Time = …`。

### 2. Scale 敘述定案（原 GRAPHICS_ARC_FRAME／FRAME GUESS 18）

VB2 `2814 SCALE_SINGLE`（FPU 四座標、fsub 差值、call
28AE 取物件尺寸、fidivr 縮放比、fstps frame 槽、jmp
27EB frame 九字複製至物件）、`2875 SCALE_INT`（pop 四
Integer、差值零跳錯誤）、`27CC SCALE_DEFAULT`（原點 0、
寬高 1、旗標=1）；VB3 同構偏移 +0x1C：`2830/2891/27E8`。
堆疊序 [x1,y1,x2,y2]（2875 pop 序與槽位對應證實）。
引擎渲染 `obj.Scale (x1, y1)-(x2, y2)`／`obj.Scale`。

### 3. dispatch id 跨版對照定案（id 為跨版穩定編號）

- id29 `ASSIGN_VARIANT_REF`（VB3 7759 本體＋7753 前綴
  xor/push ax、mov ax,009B）：與 VB2 6A0F 入口同構，
  堆疊 [value,target_ref]。−5
- id66 `HEX_FN`（VB3 74F6）：VB2 同 id 入口 67BA 已定案
  Hex$（Variant 形 67B2 tag 表落入本體）。−4
- id125 `RMDIR_STMT`（VB3 540D）：VB2 同 id 510D 已定案
  （DOS AH=3A，鄰 id102 Kill/105 MkDir/106 Name）；
  CtDiskCopy `RmDir "…\temp"`、MMAKER Kill 後 RmDir
  語境吻合。−3
- id82 `FILEATTR_FN`（VB2 3487／VB3 360D）：檔案函式群
  id91 EOF/92 Input$/94 LOF/95 FreeFile/96 Loc 中唯一
  未定者；FontMonster 恆 [檔案號,2] 回 Long 存 Integer，
  FileAttr(filenumber,2)=DOS handle。−3
- id7 `ENVIRON_FN_IDX`（VB2 4FD9／VB3 52A3）：緊鄰 id8
  Environ$ 名稱形；恆 Integer 引數回字串，EMAIL 環境
  字串串接 CRLF 語境，Environ(n) 回第 n 條 NAME=value。−2
- id93 `SEEK_FN`（VB2 3499／VB3 361F）：檔案函式群定案
  後唯一未定者，恆一檔案號回 Long 位置；Seek 敘述形
  為 id129 兩引數異形。−2。VB3 362B 同 id96 原標
  SEEK_FN 推定與 VB2 34A5 LOC_FN 定案衝突，更正
  `LOC_FN`（渲染更正，計數不變）。
- `0EC2 LONG_TO_INT_CHECK`（VB2）：mov ax,006A 落入
  0EC5 本體，同 VB3 0EC2 定案。−1（LONG_CHECK）
- `0F25 STR_LONG_FN`／`0EB9 STR_FN`（VB2）：mov ax,006A
  call 6BEE db45/db44 = id70/id69，同 VB3 定案；原
  DISPATCH_69 為 id 誤計。−1
- `10D4 COERCE_VARIANT_INT_B`（VB3）：mov ax,006A 前綴
  落入 10D7 本體。−2（COERCE_TAG）

## 量化（quant_subset.py / quant_subset.json）

子集定義：v39 quant 中 family／GUESS／NO_OBJ reason
樣本 36 支（本輪 token 定案可能影響之全集：新標 token
若在其他樣本出現，v39 必以 family/GUESS reason 計入）
＋主 31，共 67 支，同分母逐支對照 v39
（quant_subset.log）。

| 組 | v39 | v40C |
|---|---|---|
| 受影響 36 | 120,632/120,906＝99.77%，desync 0 | **120,718/120,906＝99.84%**（+86），desync 0 |
| 主 31 | 42,401/46,496＝91.19% | 42,401/46,496＝91.19%（不變） |
| 子集 67 | 163,033/167,402＝97.39% | **163,119/167,402＝97.44%**（+86） |

改善 31 支（ONETOUCH +32、THUNKVB +14、T&C40 +3、
FontMonster +3、其餘 +1～2，完整清單 quant_subset.log）、
退步 0 支、分母變化 0 支、errors 0。子集剩餘 reason：
LODS_OP_GUESS 3、RECORD_ELEM_LOAD_GUESS 2、
VARIANT_COMPARE_GUESS 1、GRAPHICS_FRAME_NO_OBJ 12，
其餘為既有降級分類（bare/expr/exit/underflow 等）。

全 494 quant（quant_v40.py／quant_v40.json，逐支對照
compare_quant.py → quant_diff.log）：

| 組 | v39 | v40C |
|---|---|---|
| 全 494 | 713,647/753,844＝94.67%，desync 0 | **713,733/753,844＝94.68%**（+86），desync 0 |
| 同 479 | 699,939/739,927＝94.60% | 699,979/739,927＝94.60%（+40） |
| 新盲測 15 | 13,708/13,917＝98.50% | **13,754/13,917＝98.83%**（+46） |
| VB2（全 494） | 265,344/265,789＝99.83% | **265,407/265,789＝99.86%**（+63） |
| VB3（全 494） | 279,016/279,450＝99.84% | **279,039/279,450＝99.85%**（+23） |
| VB1（全 494） | 169,287/208,605＝81.15% | 不變 |
| unknown/family | 0 / 44 | **0 / 0** |

逐支：改善 31 支、**退步 0 支**、分母變化 0 支、
errors 0。reason delta 僅 family −44 與定案 GUESS
各類歸零（ARC_FRAME −15、29 −5、66 −4、125/FRAME/
82/76 各 −3、7/COERCE_TAG/93 各 −2、LONG_CHECK/
69 各 −1），無連帶增減。

## 誠實降級／未解（維持 Tier B，不計 restored）

- LODS_OP_GUESS 3（FontMonster 4B28 物件指派來源、
  Wingo130 2）：lods operand 後 farcall 物件解析形，
  身分（New/GetObject/控制項參照）未閉合。
- RECORD_ELEM_LOAD_GUESS 2（getset 65FA）、
  VARIANT_COMPARE_GUESS 1（NEWSREAD 6B00）：證據不足。
- GRAPHICS_FRAME_NO_OBJ 12（GradeBook 4／GradeBook302
  8）：Print/圖形項目缺 frame 物件，既有降級明標，
  本輪未攻。
- 其餘長尾（bare_residual_unconsumed 270、
  partial_unrestored 159、expr_operand_lost 93、
  exit_ambiguous 77、bare_var_ident 76、underflow 等）
  為既有誠實降級分類，本輪未改引擎模型，明列不灌分。
- VB1 comment_only 39,278 為既有口徑長尾，非本輪範圍。
- 觀察（未修）：MMAKER 字串字面值渲染與實際 literal
  不符（"Checking..." 應為 "C:\MMaker$$"，同長 11），
  屬既有字串表解析問題，非本輪 token 定案範圍。
- GUI 未改，test_gui 未測；Windows 真機未測。

## 計數誠實

- 實質修正：VB2 新標 13 token、VB3 新標/更正 12 token、
  引擎分支 4 處（Date/Time variant、Scale、Environ 索引、
  FileAttr）。
- 驗證：受影響子集＋主 31 量化逐支對照（退步 0）、
  目標樣本 census、patch 實套 byte-for-byte、
  test_decoder 回歸。
- 部分完成：GUESS 剩 6 條 Tier B；NO_OBJ 12 未攻。
- 跳過待證據：LODS_OP 物件身分、RECORD_ELEM_LOAD、
  VARIANT_COMPARE。

## 測試

- test_decoder（副本路徑 test_decoder_v40c.py）：
  **254 PASS、ALL PASS**（test_decoder.log）。
- patch 實套：patch_verify/ 以 v39 基線套
  patch_decoder.diff，結果與 vb1_decoder.py
  byte-for-byte 一致（SHA-256 5130b48a…8a1e）。
- GUI 未改未測；Windows 真機未測。

## 交付物

- `patch_decoder.diff`：相對 v39 基線 unified diff（4 hunks），
  於 vb1_decoder/ 根目錄 `patch -p1 < work_v40/c_tail/patch_decoder.diff`。
- `patch_gui.diff`：空（GUI 未改）。
- `report.md`：本報告。
- `quant_v40.py`／`quant_v40.json`／`quant_v40.log`／
  `quant_v40.json.jsonl`（checkpoint）：全 494 量化；
  `compare_quant.py`／`quant_diff.log`：逐支對照；
  `quant_subset.py`／`quant_subset.json`／
  `quant_subset.log`：受影響子集＋主 31 量化。
- census_*.json/log、dis*.log（handler 靜態反組譯證據）、
  apply1–5.py／apply4b.py、test_decoder_v40c.py／
  test_decoder.log、patch_verify/、vb1_decoder.py
  （修改版）、vb1_gui.py（未改副本）。
