# VB1 解碼器架構分析與 VB2/VB3 支援擴充點規劃

> 任務 B（只研究、不改程式）。分析對象：`vb1_decoder.py`（3976 行）、
> `vb1_gui.py`（733 行）、`test_decoder.py`（316 行）、`test_samples.py`
> （78 行）、`test_gui.py`（154 行），並先讀 `README.md` 第五輪與三批
> 稽核修正章節。行號皆為目前檔案的實際行號。
>
> **證據邊界**：本目錄內沒有 VBRUN200/VBRUN300 的 runtime 或 VB2/VB3
> 樣本，因此下文凡稱「VB2/VB3 可能不同」都是**待樣本驗證的假設**，
> 不是已證實的格式事實。能證實的只有：現行程式把哪些 VB1 假設寫死
> 在哪裡、擴充時必須先把哪些東西參數化。

## 0. 結論先行

1. **版本目前不是一個參數，而是一組全域常數。** 整支解碼器沒有
   version/profile 物件；token 的身分就是「vbrun100 interpreter
   segment 內的絕對 offset」（direct-threaded，見 §2.4）。因此 VB2/VB3
   不是「往 `TOKEN_SEMANTICS` 加幾條」就能支援：同一個數值 token 在
   另一版 runtime 裡幾乎必然是另一個 handler，語意表、operand 修正
   表、BOS/LOAD/STORE 集合、偽 Basic 渲染裡的 token 字面值全部是
   以 VB1 位址為鍵。
2. **版本偵測存在但太晚、且不是閘門。** `analyze()` 先找 runtime、
   解析模組、完整解碼，最後才在 `vb1_decoder.py:2356-2361` 由 NE
   import 算出 `is_vb1`。CLI 只印警告（`render_text` 2383-2385）；
   GUI 的 `is_vb1_report()`（`vb1_gui.py:53-59`）甚至有
   `return bool(report.get("modules"))` 的 fallback——VB2 程式若恰好
   被現行模組判定切出模組，GUI 會把它當 VB1 顯示。擴充的第一步
   是把偵測提前到 runtime 搜尋與模組解析之前。
3. **最可重用的部分**是與版本無關的兩層：NE 解析（`NEFile`
   50-150）與 x86-16 指令長度解碼（`insn_len` 184-334）；handler
   operand 長度的 SI 推進模擬（`HandlerTable._simulate` 402-462）
   若 VB2/VB3 仍是 direct-threaded + `es:[si]` 取 operand + 同型
   NEXT 序列，也可重用，但其修正表（`INLINE_TOKENS`、
   `OPLEN_OVERRIDE`）是 VB1 位址鍵，必須分版。
4. **建議隔離策略：版本參數物件（VersionProfile）為主、格式解析
   分支為輔**（§4）。理由：全域表在 import 時被兩波 `update()`
   疊加（3735-3745、3937-3945），任何「直接改全域表支援新版」的
   做法都會同時改到 VB1 的鍵空間，11 樣本回歸幾乎必破；把每版的
   表做成獨立物件、VB1 profile 直接引用現有表（不複製、不改值），
   才能在不動 VB1 行為的前提下加新版。

---

## 1. 整體資料流

```
exe bytes
  └─ NEFile (50) ── segments / resources(RCDATA) / imported_modules
       ├─ analyze (2040)：先找 runtime（寫死 vbrun100.dll，2046-2052）
       │    └─ HandlerTable (374)：選 NEXT 樣式最多的 code segment
       ├─ 每個 RCDATA → Module (1090)
       │    ├─ 符號池 find_symbol_pools (896) + symbase 評分 (908)
       │    ├─ 程序表頭鏈 walk_procs (970) + proc_entry (984)
       │    └─ 全域描述子鏈 (1015) + 描述子區命名 (1059) → slot_names 初版
       ├─ 預解碼 decode_proc (1181) × 全部程序（收集 desc）
       ├─ 程序命名 discover_global_proc_table (1914) 覆寫
       │    build_proc_names (1320) 的池順序推導
       ├─ slot 命名 slot_names_v2 (1967，第五輪包裝 3746)
       ├─ 常數提取 extract_scalar/array_assignments (1513/1482)
       ├─ 偽 Basic pseudo_basic_proc = pseudo_basic_proc_v5 (3302，3754 重綁)
       └─ 統計 + 完成度 (2250-2355)；is_vb1 最後才算 (2356-2361)
  輸出：render_text (2375) / render_pseudo (2451) / report dict（JSON）
GUI (vb1_gui.py)：find_runtime (39) → 背景執行緒 decode_file (240)
  → core.analyze → 分頁渲染 / export_report (223)
```

架構形態是「單檔 + 全域表 + 尾端 patch 層」：第三、四輪的函式在
1568-2462，第五輪與稽核修正以新表與新函式附加在 2464-3945，並在
3734-3754、3937-3945 以 `dict.update()` / 集合聯集 / 函式重綁定
套用。舊 `pseudo_basic_proc`（1568）與 `render_statement`（1701）
因此在 `analyze` 路徑上已是死碼（僅舊函式彼此引用）；
`calibrate_slot_names`（1831）無呼叫者；
`HandlerTable.descriptor_word`（464）只有測試在用。擴充時要認清
「活路徑」是 v5 那一組，改舊函式不會生效、也不會被回歸抓到。

## 2. 架構梳理

### 2.1 NE 解析（與版本無關，可直接重用）

- `NEFile.__init__`（51-83）：驗 MZ（54）與 NE 簽名（57，offset 取
  MZ+0x3C），讀 linker 版本、entry CS:IP、segment/resource/
  module-reference/imported-name 表 offset（ne+0x1C~0x32），
  segment 表每筆 8B（sector<<align_shift 為 file offset，79 行
  `is_code = not (flags & 1)`）。
- `_parse_resources`（91-118）：資源表 shift + type/count + 每筆
  12B，`type_id`/`id` 去掉 0x8000 位；`RES_TYPES`（44-47）只供
  顯示，邏輯只認 `"RCDATA"`（type 10）。
- `_parse_imports`（120-129）：module reference 表逐筆取 imported
  name 的 Pascal 字串——**這是版本偵測的唯一資料來源**（見 §2.2）。
- `resource_bytes`/`segment_bytes`（131-139）做邊界夾取；
  `summary`（141-150）輸出 JSON 可序列化摘要。
- `parse_project_info`（153-160）：RCDATA id1 專案資訊只做字串掃描，
  以 `\.(FRM|GLB|BAS|DLL|VBX)$` 認專案檔案清單（VB2/VB3 若有新
  副檔名如 .MAK/.VBP 類，須在此擴充，屬低風險）。

### 2.2 版本偵測（VBRUN100 判定在哪）

| 位置 | 做什麼 | 問題 |
|---|---|---|
| `analyze` 2356-2361 | `imports_upper` 找第一個 `startswith("VBRUN")` → `vb_runtime_import`；`is_vb1 = (== "VBRUN100")` | 在全部解碼**之後**；只認第一個 VBRUN import；不區分 200/300 的後續邏輯 |
| `analyze` 2046-2061 | runtime 未給時掃 exe 同目錄找 `vbrun100.dll`（不分大小寫）；給了就直接 `HandlerTable(f.read())` | 搜尋發生在知道 exe 版本之前；VB2 exe 旁若有 vbrun100.dll 會誤用；手動指定的 runtime 不驗證與 exe import 是否相符 |
| `HandlerTable.__init__` 377-388 | `NEFile(dll_data, "vbrun100.dll")`（名稱寫死、僅標籤用），不查 dll 的 resident name/import | 餵錯版 runtime 不會報錯，只會用錯 segment 模擬 operand 長度，靜默失步 |
| `render_text` 2383-2396 | 非 VB1 印警告、無 runtime 印警告 | CLI 仍輸出完整（不可信）報告與完成度 |
| `vb1_gui.find_runtime` 39-50 | 同目錄找 `vbrun100.dll` | GUI 在選檔當下（`set_exe` 464-477）就填 runtime，此時還沒解碼、不知版本 |
| `vb1_gui.is_vb1_report` 53-59 | `is_vb1` 或「有 modules」即視為 VB1 | **擴充地雷**：VB2/VB3 若切得出模組會被當 VB1；且完成度不歸零（見 §2.8） |
| `vb1_gui.non_vb1_message` 62-77 | 明說「VB2/VB3 將無法解碼」 | 支援新版後文案與判定都要改 |

測試側：`test_decoder.py:26` 斷言 rodent import == `["VBRUN100"]`；
`test_samples.py:30-41,62-72` 以 `is_vb1` + 完成度 0 驗非 VB1
四支（PIPE/STONES/WORDZAP/TUTSTOMB，皆原生碼、無 VBRUN import，
完成度 0 是因為切不出模組，而非版本閘門主動歸零——
`analyze` 2353-2355 只在「無模組或程序數 0」時歸零）。

### 2.3 模組與描述子解析（`Module` 1090-1175 為中樞）

`analyze` 2065-2092 逐一 RCDATA 建 `Module`，以「表單魔數或程序
鏈可走訪」判模組、「含專案檔案清單且非模組」判專案資訊，其餘列
`skipped_resources`。不假設 RCDATA id 配置（第三輪去 rodent 化）。

`Module.__init__`（1091-1149）依序做四件事，全部是 VB1 格式假設：

1. **表單判定與表單名**（1095-1100）：blob 前 2 bytes == `23 CC`
   為表單；表單名長度在 +14、名稱在 +15（長度 1-40）。
2. **符號池與 symbase**（1101-1120）：`find_symbol_pools`（896-905）
   全 blob 掃描 `[len u8][name][hash u16][flag u8]` 記錄串
   （`symbol_run` 881-893：len 1-40、名稱須符合
   `[A-Za-z_][A-Za-z0-9_]*`、每筆推進 len+4），至少 4 筆成池；
   `discover_symbase`（908-931）對每個池評分：在 blob 任意 offset
   找「+4 words<=16、+5 type ∈ `DESCRIPTOR_TYPES`」的描述子樣式，
   統計其 symoff 命中池內記錄的次數，base 在 `pool_start-4095 ..
   pool_start` 內取最高分（次名分數保留供信心判讀）。主池 =
   記錄最多者；同 base 的其他池併入 `symmap`（symoff→name）。
3. **程序表頭鏈**（1121-1125）：`walk_procs`（970-981）以 regex
   `\xff\xff....\x18\x00` 找 init 表頭候選，`_walk_from`
   （939-967）逐程序走：init 表頭 8B、程序表頭 13B
   `[00][desc][f3][ff][a][b][18 00]`，`code_len = a-4`，尾 4
   bytes 須為 ENDPROC token 對 `5e13 5b13`（951），`b ∈ {a-6,
   a-8}`（964），`fd` 終止（956）；取「ENDPROC 全對齊且程序數
   最多」者。`proc_entry`（984-1007）：程序開頭數 `51 36`
   （BOS 0x3651）個數，接 PROCENTRY token `3F82`(Sub)/`3F7F`
   (Function) 的 inline 參數記錄 `[n][desc][kind][nparam]` +
   每參數 8B `[slot][type][x][z]`，驗 `n == 6+8*nparam`；
   或 PROCINIT `3705` + 3 words。
4. **全域描述子鏈與 slot 初版命名**（1126-1148）：
   `discover_global_chain`（1015-1056）找最長變長記錄鏈：記錄
   `[symoff u16][field2 u16][words u8][type u8][value...]`，
   type 須在 `DESCRIPTOR_TYPES`、words<=16、symoff 可解析；
   記錄大小 `24 if type==0xC9 else 6+2*words`（1036）；slot 自
   `0x74` 起累加（1022），前綴 `18 01` 佔 2（1025-1031），
   type `0xA1`（函式/Declare）不配 slot、desc 在 +6（1040-1042）；
   鏈上限 2000 筆。鏈後 `desc_start = chain_end + 8` 起
   `descriptor_area_names`（1059-1087）以「鏡像公式
   slot = end_slot + (off - desc_start)」命名，先 8B 格位掃描、
   再 2B 步距補掃，value 取 +6 的 i16。

第五輪另有通式路徑（與上述投票法並存、互相補名）：
`area_symbase_formula`（2674-2680）找唯一簽名
`blob[area+6:area+10] == 01 00 1b 00`，`symbase = area +
u16@area+4 + 11`；`descriptor_names`（2683-2700）以
`slot = record_off - area` 命名控制項/屬性描述子。
`Module.slot_name`（1167-1168）查 `slot_names` dict；
`prop_name`（1170-1175）把限定屬性 operand 當 symoff 查 symmap
（時鐘座標稽核定案）。

### 2.4 p-code token 表與 handler 語意表

**位址對應方式（核心）**：p-code 是 direct-threaded——程序 code
裡每 2 bytes 一個 token，其值就是 runtime interpreter segment 內
handler 的 offset。`HandlerTable.__init__`（377-388）不寫死
segment 編號，而是掃 runtime 全部 code segment、數 NEXT 樣式
`26 AD FF E0`（`lodsw es:[si]; jmp ax`）出現次數，取最多者為
interpreter segment（VB1 實測為 seg2，README 稽核章節多處引
「seg2:xxxx」；程式本身只存 `seg["index"]` 供報告）。
`_simulate(token)`（402-462）直接 `pc = token` 在該 segment
bytes 內走 handler 前綴。**所以 token 空間 = 該版 runtime
interpreter segment 的位址空間**；換版 runtime，同一數值的意義
全變，這是所有表必須分版的根本原因。

**operand 長度**三層決定（`operand_len` 390-400，依序）：
1. `INLINE_TOKENS`（344-353，8 條）：變長 inline 記錄的種類字串
   （`declare` 3721、`string` 2C92、`skip` 3F82/3F7F PROCENTRY、
   `branch` 18EA/18E7、`end` 135E/135B），由 `decode_proc`
   （1181-1257）依種類解析推進量（如 string：`total = 6+ln+
   (ln&1)`，1211；declare：`4+total`，1223）。
2. `OPLEN_OVERRIDE`（356-371 + 2595-2599 + 2616-2623 +
   3790-3795/3908-3916 疊加，**最終 72 條**）：模擬器看不到
   operand 的 token（分支標籤、CALL 3D76=[nargs,desc] 等），
   值為 operand bytes 數，皆 handler 反組譯/流對齊證據。
3. `_simulate` 模擬（402-462）：從 handler 入口走至多 60 步，
   累計 SI 推進——`lodsw es:[si]` +2（415）、`inc/dec si` ±1
   （419/423）、`add/sub si,imm`（427/431）、`x87 es:[si]`
   視為消費（444，長度不計入 SI 但跳過）、`mov r,imm` 描述字
   鏈跳過（435）、si==0 時跟隨 call/jmp 至多 2 次（447）、
   si==0 且非 push/pop/ret 的前 2 條視為「描述字 word 非指令」
   跳過（456-460，`fake<2`）；遇 NEXT 樣式或真工作指令回傳 SI。
   指令長度由 `insn_len`（184-334）+ `_modrm_len`（167-181）
   的 x86-16 子集解碼提供。無 runtime 時 `decode_proc` 只用
   前兩層，未知長度標 `UNKNOWN_OPLEN` 並在該程序失步停下
   （1195-1201，不重同步）。

注意 `_simulate` 對超出 segment 的 token 回傳 `si=0`
（406-407）：VB2/VB3 token 若大於所選 segment 長度、或 segment
選錯，會被靜默當成 0 operand，連鎖失步而非報錯。擴充時應改為
明確未知（但此改動本身要驗 VB1 回歸：VB1 是否有 token 落在
segment 外靠此路徑，須先量測）。

**語意表**：`TOKEN_SEMANTICS` 是 `dict[int, (助記符, 說明)]`，
分五波疊加——482-634（138 條）、636-663、665-685、689-809
（第四輪）、3735-3737 套用 V5_A（115 條，2468-2593）/V5_B
（31 條，2625-2659，覆寫同 token 通名）/FIX（2604-2607），
3937 套用 NEW（105 條，3759-3906）；**最終 517 條**。後波同鍵
直接覆寫前波，無版本/證據等級欄位（推測與否寫在說明字串裡）。
`token_semantics(tok)`（845-875）查詢順序：精確表 →
`push_small_value` 公式（832-842：2BFB=0、2C03=1、2C0E 起每
+6 一值至 11）→ 0x3500-0x37FF 描述字表回 `TYPE_MARKER` →
<0x1000 回 `DESC_ACCESS`（generic）→ 14 段位址區間家族分類
（858-872，`*_FAMILY`）→ `(None, None)` 未知。
`descriptor_word`（464-475）可讀描述字表 `mov ax,imm` 的 imm
（kind 在低 byte），但活路徑未用，BOS/DECL 分類靠寫死集合：
`BOS_TOKENS`（811-813 + 疊加，最終 28）、`DECL_TYPES`
（814-816，7 條，含 372D Variant/3736 Currency 推定）、
`ARG_TYPES`（817-818）、`DESCRIPTOR_TYPES`（819-829 + 疊加，
最終 20 條）。

### 2.5 slot / call 命名

三條命名線在 `analyze` 內依序疊加（後者只補不覆寫或明確覆寫）：

1. **程序名（call 目標）**：預解碼收集全部 desc（程序表頭 desc、
   CALL 3D76 的 operand[1]、Declare desc，2090-2102）。
   `build_proc_names`（1320-1423）先以 a1 描述子記錄錨點定名
   （1330-1341），再以非表單模組公開符號池順序 + 錨點投票
   offset 推導（1344-1363，desc 網格 `idx=(desc-20)/46`，
   `_desc_idx` 1314-1317，offset 只接受 0-8、票數>=3），
   逐模組程序名池配對（1366-1410），最後 Form_Load 首程序
   慣例互換校正（1412-1422）。隨後
   `discover_global_proc_table`（1914-1964）以全域模組 46B
   程序描述子表通式覆寫：`record = glob[desc+k : desc+k+46]`，
   +12 自我參照 == desc、+40 程序名 symoff；k 在 -16..64 搜尋
   取 self_ref 前三名且**強制納入 k=15**（1932-1937，VBDIAL
   實證），symbase 由 field40 投票。覆寫發生在 `analyze`
   2105-2114，來源標「程序描述子表 field40」。
2. **slot 名**：`Module` 初版（全域鏈+鏡像區，§2.3）→
   `slot_names_v2`（1967-2037）聯合搜尋 (symbase, area_start)：
   候選 base 含 `pools[0].start-90`、模組 symbase、全域 base、
   描述子樣式投票前五（1974-1991）；area 先驗：表單
   `u16@blob+5 + 9`、BAS（magic `FC 01` 且程序>1）area=0
   （1992-1997）；以 LOAD/STORE/DECL operand 命中數評分
   （2013-2023）。第五輪包裝（3746-3751）再併
   `descriptor_names` 的控制項/屬性名。結果寫回
   `mod.slot_names`（2145-2150，只覆寫同 slot、不清舊名）。
   `symbol_records`（1877-1911）提供符號記錄全集，含 flag
   集合 `{0,4,64,128}`（1873）與路徑記錄隔斷的單例掃描啟發式。
3. **常數/Declare 名**：`extract_scalar_assignments`（1513-1543）
   與 `extract_array_assignments`（1482-1510）以敘述樣式掃描
   （Const token 3747/374A、store token 集合、陣列 store
   015F 的 [值,索引] 堆疊、首次賦值不覆寫——Rattler 稽核）；
   GLB 字串常數以 type 0x98 描述子順序對賦值順序
   （`analyze` 2154-2166）；陣列上界由 0805/372B 宣告 token
   推導（2169-2187）。`parse_declare`（1265-1293）解析 inline
   記錄 `[total][desc][flags][nargs][arg 8B×n][dll 長度前綴]`，
   arg 型別碼查 `ARG_TYPES`，`flags==0x02A1` 為 Function；
   名稱由 proc_names 查 desc（2220-2233）。

**口徑注意**：slot 覆蓋率分母只算 `LOAD_TOKENS`(22) ∪
`STORE_TOKENS`(21) ∪ `DECL_TOKENS`(8)（1556-1565）的
operand[0]（`analyze` 2258-2262）；渲染端另有 `LOAD_EXTRA`(30)/
`STORE_EXTRA`(15)（2765-2775）**刻意不併入**以免改口徑。
call 覆蓋率只算 token 3D76（2255-2257），但渲染/堆疊模擬
另認 3D79、3D49、3D43、3D3A、3D3D、3D55（2918-2936、
3192-3201）——這些呼叫不進分母、desc 也不進預解碼收集，
是現行口徑的已知窄化，擴充新版時須決定是否維持同口徑。

### 2.6 偽 Basic 渲染（活路徑 = v5）

- 切敘述：`_split_v5`（3284-3299）以 `BOS_TOKENS` ∪
  `BOS_TOKENS_V5_B` 與冒號 token 365E 切分。
- 堆疊模擬：`simulate_stack_v5`（2790-2936）把敘述內 token 流
  模擬成運算式字串堆疊，靠寫死集合/字面值分類：`BINOPS_V5`
  （2714-2734，最終 53 條，含稽核修正的比較方向）、
  `IDENTITY_TOKENS`（2739-2743 + 疊加，最終 42）、
  `FN0/FN1/FN2_TOKENS`（2747-2764）、`DOUBLE_SMALL`
  （2744-2746 + 疊加）、`LOAD_EXTRA/STORE_EXTRA`，以及函式內
  約 57 個相異 hex token 字面值（陣列維度彈索引、限定控制項
  37DD/37D2、runtime 函數 0BA3/0CD5 的 mask&0xFFF id 對照
  1 Beep/2 DoEvents/3 InputBox/4 LoadPicture/5,6 MsgBox/
  8 SendKeys，2872-2895 附近）。
- 單敘述渲染：`render_statement_v5`（2974-3277，約 91 個相異
  hex 字面值）：Const/Dim（含 Dim 全宣告、0805/0808/372B+3742
  型）、圖形 Line/Circle 座標矩陣、Print/檔案、控制項方法
  3802/379E/3977、屬性寫入、陣列/一般賦值、呼叫、控制流程
  fallback。回傳 `(text, restored_bool)`。
- 程序層結構：`pseudo_basic_proc_v5`（3302-3731）：Select/Case
  歸組（3356-3436）、While/Do 迴圈配對（3438-3452）、For/Next
  配對（3453-3464）、GoTo 標籤（3465-3472）、Else 本體偵測
  （3474-3500，推磚稽核）、`exit_kind` 依跳躍目標判 Exit 種類
  （3504-3533，Rattler 稽核）、`render_if_chain` 單行
  If/ElseIf/Else 鏈分段（3555 起，Rattler 稽核）、縮排與
  stats 計數（3602、3725-3727）。標籤目標公式全域一致：
  `tgt_off(label) = code_start + label - 4`（3330-3331），
  `stmt_at`（3333-3348）容忍 BOS 與首 token 差 <=4 bytes。
- 參數名取 `proc_entry` 的 param slot 查 `slot_name`
  （3310-3311）；未命名呈 `slot_xxxx`/`prop_xxxx`/`field_xx`，
  不猜（README 誠實邊界）。

### 2.7 GUI / CLI 介面

- CLI：`main`（3948-3972）argparse 四參數 `exe`、`--runtime`、
  `--module`（RCDATA id）、`--proc`（符號名過濾），`--out` 寫
  report.txt/report.json/pseudo_basic.txt 並印 report.txt。
  無版本參數、無 exit code 區分（非 VB1 也回 0）。
- GUI：`vb1_gui.py` 純邏輯層（39-242：`find_runtime`、
  `is_vb1_report`、`non_vb1_message`、`completion_rows`、
  `overview_text`、`constants_text`、`symbols_rows`、
  `pseudo_for_proc`、`export_report`、`decode_file`）與
  tkinter 層（`Vb1GuiApp` 258-715：工具列 308-337、搜尋列
  339-352、主畫面/分頁 354-417、背景執行緒+queue 解碼
  494-539、完成度進度條 577-596、程序樹 598-645、搜尋標記
  665-697、匯出 699-715）分離，邏輯層可獨立測試。
  `decode_file`（240-242）只是 `core.analyze` 的薄包裝；
  GUI 全部 VB1 字樣寫死在標題/標籤/檔案對話框（270、313、
  331-334、481-489、498-504、544-557、724）。
- 報告契約：`analyze` 回傳 dict（2359-2372）含
  `vb_runtime_import`、`is_vb1`、`ne`、`project`、`runtime`
  （path/interpreter_segment/next_pattern_count/segment_length，
  2056-2061）、`modules[]`（含 procs/instructions/pseudo_basic/
  array_tables/declares/stats）、`proc_names`、`totals`、
  `completion`。GUI 與三支測試都直接依賴這些鍵名，擴充時應
  **只加鍵不改鍵**（加 `vb_version`、`profile` 等）。

### 2.8 完成度算法（`analyze` 2335-2355）

七元件加權（權重合計 1.0，`test_gui.py:58` 斷言）：

| 元件 | 權重 | 分子/分母（行號） |
|---|---:|---|
| 程序切分 | 0.15 | ENDPROC 對齊程序 / 全部程序（2280-2281） |
| token 對齊解碼 | 0.20 | 無失步時 1.0，否則 (程序-失步程序)/程序（2341-2343） |
| token 語意命名 | 0.15 | `known`/tokens（2344-2345）；known 含 family+generic（2250） |
| 型別/BOS 分類 | 0.10 | 0x3500-0x37FF 內非 TYPE_MARKER / 該區間 token（2253-2254, 2346-2347） |
| 描述子/符號對應 | 0.15 | slot 已命名 / LOAD∪STORE∪DECL operand 數（2258-2262） |
| 呼叫/Declare | 0.10 | 3D76 desc 已命名 / 3D76 數（2255-2257） |
| 偽 Basic 還原 | 0.15 | restored/statements（v5 stats，3602/3725） |

細節與陷阱：
- `ratio(a,b)` 分母 0 回 1.0（2335-2336）；僅「無模組或程序
  數 0」整體歸零（2353-2355）。非 VB1 但切得出模組者完成度
  不歸零（§2.2）。
- 精確/家族/generic 分開統計（2250-2252、2285-2287）但完成度
  的語意元件用 known（含家族/generic）——第五輪 11 樣本
  家族/generic/未知皆 0，故 100.0% 不受此影響；新版初期
  家族分類會灌高此元件，報告須同時看 precise（README 第五輪
  已明示此口徑，擴充時不可默默沿用宣稱）。
- 型別區間 0x3500-0x37FF、slot/call 分母集合皆 VB1 位址鍵，
  新版須由 profile 提供，否則分母錯誤、百分比失真。
- 百分比 `round(...,1)`（2369）；測試以 `>=100.0`/`==100.0`
  把關（`test_samples.py:66-68`、`test_decoder.py:220-224`），
  任何口徑改動都會直接動到這兩個斷言。

### 2.9 測試現況（回歸網的實際覆蓋）

| 檔案 | 覆蓋 | 缺口 |
|---|---|---|
| `test_decoder.py` | rodent 全面斷言（NE/模組/程序 58/58/symbase 三值/常數表/Declare 14/覆蓋率）+ HandlerTable 模擬抽查（127-135）+ rodent/Rattler 偽 Basic 稽核迴歸（138-313） | 只鎖 2 支樣本的細節 |
| `test_samples.py` | EXPECTED 只登記 5 支 VB1（rodent/Jigsawed/Rattler/Filer/Rockford，完成度下限 100.0）+ 4 支非 VB1；樣本不存在 SKIP | **第五輪新增 6 支（BBRRW/FONTER/GAPS/SOTCALC/VBDIAL/WINWIS）不在此表**；11 樣本全量靠 `work_audit/run11.py` + `after11_rattler.json` 基準，非自動測試 |
| `test_gui.py` | 邏輯 19 項（find_runtime/is_vb1/完成度 7 元件/匯出 3 檔/非 VB1 訊息）+ 有顯示時 UI 流程 | `find_runtime` 只驗 vbrun100；fake 非 VB1 報告（84-89）不含 modules，抓不到 §2.2 的 fallback 問題 |

## 3. VB2/VB3 擴充需要改的具體位置

優先序：P0 = 不做就會誤判/靜默錯誤；P1 = 新版解碼正確性；
P2 = 呈現與口徑。

### 3.1 P0：版本偵測前移與 runtime 配對

| 位置 | 現況 | 擴充改法 |
|---|---|---|
| `analyze` 2040-2061 | 先找 vbrun100、後知版本 | 開頭先 `NEFile` + 由 imports 判版本（VBRUN100/200/300/其他），選 profile，再依 profile 的 runtime 檔名找同目錄檔；`runtime_path` 手動指定時驗證其 resident name 與 exe import 相符，不符要警告/拒絕而非靜默模擬 |
| `analyze` 2356-2361 | `is_vb1` 尾端計算 | 改為回傳 `vb_version`（1/2/3/None）+ 保留 `is_vb1` 相容鍵；非支援版本在模組解析前短路回傳（完成度 0 + 明確原因），不要跑完整條 VB1 管線 |
| `HandlerTable.__init__` 377-388 | 名稱寫死、不驗身分、segment 靠 NEXT 計數 | 傳入 profile：預期 runtime 名、NEXT 樣式、segment 選擇策略；選不到或計數過低要回報而非用空 code 繼續（現況 `best_seg=None` 時 code=b""，之後全部 token 模擬回 0） |
| `vb1_gui.find_runtime` 39-50、`set_exe` 464-477 | 只找 vbrun100、選檔即填 | 選檔時先輕量讀 NE imports 判版本（或延後到解碼時由 core 找），依版本找 vbrun200/300；找不到時提示文字帶版本 |
| `vb1_gui.is_vb1_report` 53-59 | modules fallback | 改判 `vb_version in 支援清單`；刪除 fallback（先補測試鎖住：有 modules 但 is_vb1=False 的報告必須判非支援/或依新版判定） |
| `vb1_gui.non_vb1_message` 62-77、`overview_text` 113-118、工具列文案 313/331-334、對話框 481-504 | 全 VB1 字樣 | 改為依 `vb_version`/`vb_runtime_import` 動態文案；「VB2/VB3 無法解碼」句刪除或改為未支援版本清單 |
| `main` 3948-3956 | 無版本參數 | 可選 `--vb-version auto/1/2/3`（預設 auto 由 import 判）；非支援版本 exit code 非 0 或明確訊息（注意：改 exit code 屬行為變更，須同步文件） |

### 3.2 P1：handler 表參數化（token 空間分版）

| 位置 | 現況 | 擴充改法 |
|---|---|---|
| `INLINE_TOKENS` 344-353、`OPLEN_OVERRIDE` 356-371（+三波疊加） | 全域 dict，VB1 位址鍵 | 移入 profile（每版一份）；`HandlerTable` 建構時接收 profile 的 inline/override 表，不再讀全域 |
| `TOKEN_SEMANTICS` 482-809 + 3735-3737/3937 疊加（517 條） | 全域 dict，後波覆寫 | 每版獨立 dict；VB1 profile 直接引用現有 dict 物件（快照時點須在全部疊加之後，即 import 完成後），新版表另建，禁止 `update` 進 VB1 表 |
| `token_semantics` 845-875 | 精確表→push_small 公式→0x3500-0x37FF→<0x1000→家族區間，皆寫死 | 改為 profile 方法/參數：push_small 起點/步距/上限、描述字表區間、generic 區間、家族區間清單皆入 profile |
| `push_small_value` 832-842 | 2BFB/2C03/2C0E+6k 公式 | 參數化（base/step/max）或每版函式 |
| `BOS_TOKENS` 811-813、`DECL_TYPES` 814-816、`ARG_TYPES` 817-818、`DESCRIPTOR_TYPES` 819-829、`LOAD/STORE/DECL_TOKENS` 1556-1565、`BINOPS` 1549-1555 | 全域集合 | 全部入 profile；注意 `LOAD/STORE/DECL` 同時是完成度分母定義（§2.8），分版時口徑要一併宣告 |
| v5 渲染集合 2706-2779（IF/WHILE/DO_WHILE/ELSEIF/BRANCH/BINOPS_V5/IDENTITY/FN0/FN1/FN2/LOAD_EXTRA/STORE_EXTRA/END_SELECT/CASE_*） | 全域集合，VB1 位址鍵 | 入 profile；`simulate_stack_v5`/`render_statement_v5`/`pseudo_basic_proc_v5` 改讀 profile 而非全域 |
| 函式內 token 字面值：`decode_proc` 2C72 double（1250）、`proc_entry` 3F82/3F7F/3705/3651（988-1007）、`_split_statements` 365E（1472）、常數提取 015F/3747/374A/store 集合（1489/1520-1525）、`analyze` 3D76/3721/0805/372B/4327/4325/0x98（2097-2187）、`simulate_stack_v5` 約 57 個、`render_statement_v5` 約 91 個、`pseudo_basic_proc_v5` 約 24 個相異 hex 字面值 | 散落硬編碼 | 這是參數化工作量最大處：建議 profile 提供「角色→token 集合」對照（如 `call_tokens`、`declare_token`、`bos_colon`、`string_token`、`double_lit_token`、`procentry_tokens`、`endproc_pair`…），函式改查角色；無法角色化的序列邏輯（如 runtime 函數 mask id 對照、圖形座標矩陣）以 profile 內的對照表或每版渲染子類別處理 |
| `HandlerTable._simulate` 402-462 | NEXT 樣式、fake<2、followed<2、max_steps=60、lodsw/inc/dec/add/sub si、x87 es 皆寫死啟發式 | 啟發式參數入 profile（next_pattern、fake_limit、follow_limit、max_steps）；先以新版 runtime 實測 SI 推進慣例是否相同，再決定共用或分版；超出 segment 回 0 改明確未知（§2.4） |
| `descriptor_word` 464-475 | dec timeslice 樣式 `36 FF 0E 86 00` 寫死 | 入 profile 或每版實作；目前僅測試使用，可考慮在新版路徑正式用它推導 BOS/DECL 分類，減少寫死集合 |

### 3.3 P1：token operand 長度表

- 模擬器本身（`insn_len` 184-334）是 x86-16 通用子集，與版本
  無關；但它只涵蓋 VB1 handler 前綴用到的指令形態，新版
  handler 若用其他前綴（如不同暫存器推進、0F 指令），
  `insn_len` 回 None → `_simulate` 提前回傳已累計 SI
  （411-412），operand 長度可能偏短。擴充時須以新版 handler
  樣本驗證覆蓋，缺的 opcode 補進 `insn_len`（此為共用層，
  補指令不影響 VB1 既有判定，但要跑回歸確認）。
- `OPLEN_OVERRIDE` 每版一份（§3.2）；新版 override 必須逐條
  附 handler 證據（比照 README「如何擴充」），不可把 VB1 的
  72 條複製過去猜。
- `decode_proc`（1181-1257）的 inline 種類解析（string/declare/
  skip/branch/end 的推進公式）與 operand 切分（words + odd
  byte，1242-1249）假設 operand 為 word 單位；新版若有 byte
  operand 或不同 inline 記錄格式，此函式須依 profile 分支。

### 3.4 P1：描述子/模組格式假設中可能版本相依者

以下每一項都是現行寫死值，VB2/VB3 是否相同**未知**，須以樣本
逐項驗證；驗證前不可假設沿用：

| # | 假設 | 位置 |
|---|---|---|
| 1 | 模組在 RCDATA、專案資訊含 .FRM/.GLB/.BAS 清單 | `analyze` 2065-2092、`parse_project_info` 153-160 |
| 2 | 表單魔數 `23 CC`、表單名 len@+14/name@+15 | `Module.__init__` 1095-1100 |
| 3 | BAS magic `FC 01`、area 先驗（表單 u16@+5+9、BAS 0） | `slot_names_v2` 1992-1997 |
| 4 | 符號記錄 `[len][name][hash u16][flag u8]`、len<=40、ASCII 識別字、flag ∈ {0,4,64,128}、池至少 4 筆 | `symbol_run` 881-893、`find_symbol_pools` 896、`_SYMBOL_FLAG_SET` 1873、`symbol_records` 1877-1911 |
| 5 | symbase 搜尋範圍 pool_start-4095..、描述子樣式 words<=16/type@+5 | `discover_symbase` 908-931 |
| 6 | 程序表頭鏈：init 8B、表頭 13B、`18 00` 尾、`code_len=a-4`、`b=a-6/-8`、ENDPROC `5e13 5b13`、`fd` 終止 | `_walk_from` 939-967、`walk_procs` 970-981 |
| 7 | PROCENTRY 3F82/3F7F、參數記錄 8B、`n=6+8*nparam`、BOS 前綴 `51 36`、PROCINIT 3705 | `proc_entry` 984-1007 |
| 8 | 全域鏈 slot 起點 0x74、前綴 `18 01`、記錄大小 6+2*words（C9 為 24）、a1 desc@+6 不配 slot、desc 區鏡像 +8 | `discover_global_chain` 1015-1056、`Module` 1140-1148 |
| 9 | 描述子區 8B 格位 + 2B 補掃、value@+6 | `descriptor_area_names` 1059-1087 |
| 10 | area 簽名 `01 00 1b 00`@area+6、`symbase=area+u16@+4+11`、唯一命中 | `area_symbase_formula` 2674-2680 |
| 11 | 程序描述子表 46B、record=desc+15、+12 自我參照、+40 名稱 symoff、desc 網格 20+46k、offset 投票 0-8 | `discover_global_proc_table` 1914-1964、`_desc_idx` 1314-1317、`build_proc_names` 1320-1423 |
| 12 | Declare inline 記錄佈局、arg 8B、型別碼表、Function flags 0x02A1 | `parse_declare` 1265-1293、`ARG_TYPES` 817-818 |
| 13 | 標籤目標 `code_start+operand-4`、BOS 容忍差 <=4 | `pseudo_basic_proc_v5` 3330-3348 |
| 14 | 描述字表區間 0x3500-0x37FF、kind 低 byte、DECL/BOS token 位址 | `token_semantics` 851-852、`BOS_TOKENS`/`DECL_TYPES`、`analyze` 2253 |
| 15 | slot 先驗 `pools[0].start-90`、area 投票評分權重 | `slot_names_v2` 1974-2023 |

其中 #6/#7/#11 是「切分與命名骨架」，若新版不同，影響是整體
切不出程序/命不了名（完成度直接崩），應最先以樣本驗證；
#4/#5/#8/#10 影響 slot 命名率；#13/#14 影響偽 Basic 結構。

### 3.5 P2：完成度與報告口徑

- `analyze` 2250-2355 的統計集合（known/family/generic 判定、
  型別區間、slot/call 分母）改讀 profile；新版初期家族分類
  佔比高，須在報告同時呈現 precise，避免 100% 誤讀（§2.8）。
- `render_text` 2375-2448、`render_pseudo` 2451-2461 的 VB1
  字樣與警告改依版本；`runtime_info`（2056-2061）加版本欄位。
- GUI 完成度元件列（`completion_rows` 92-98、
  `_render_components` 577-596）是資料驅動，不需改結構，
  但元件名稱若分版不同，`test_gui.py:57-58` 的 7 項/權重
  斷言要同步。

## 4. 風險與隔離策略

### 4.1 最易破壞 VB1 11 樣本回歸的硬編碼（依風險排序）

| 風險 | 位置 | 破壞方式 |
|---|---|---|
| 全域表疊加順序 | 3735-3745、3937-3945 的 `update`/聯集/重綁 | 為新版往 `TOKEN_SEMANTICS`/`OPLEN_OVERRIDE`/`BOS_TOKENS` 等加條目，同鍵覆寫 VB1 語意/長度；或在疊加完成前快照 profile，拿到半成品表 |
| operand 長度 | `INLINE_TOKENS`/`OPLEN_OVERRIDE`/`_simulate` 啟發式（fake<2、followed<2） | 改一條長度 → 該程序後續 token 全失步，連鎖污染 desc 收集、命名、偽 Basic；11 樣本目前失步 0、token 計數全鎖定（`after11_rattler.json`） |
| 程序切分常數 | `_walk_from` 的表頭/ENDPROC/fd/b 關係 | 放寬判定（如接受更多 b 值）可能讓假 init 候選勝出，程序數/邊界全變 |
| 命名投票門檻 | `discover_symbase`、`slot_names_v2` 評分、`discover_global_proc_table` k 候選與強制 k=15、`build_proc_names` offset 0-8/票數>=3/Form_Load 互換 | 門檻微調即可能翻轉某模組的 base/area/k，slot/call 命名整批錯位；VBDIAL 的 k=15 是實證特例，動它必破該樣本 |
| 完成度口徑 | 分母集合（LOAD/STORE/DECL、3D76、0x3500-0x37FF）、權重、ratio 分母 0 回 1 | 口徑一改，11 樣本 100.0% 與測試 `>=100.0`/`==100.0` 立刻變動，且無法分辨是退步還是口徑差 |
| 偽 Basic 結構判定 | Else 偵測 3474-3500、exit_kind 3504-3533、render_if_chain 3555 起、標籤公式 -4 | 稽核修正（推磚/Rattler）全靠這些判定；為新版放寬條件易讓 rodent/Rattler 迴歸句（test_decoder 138-313）翻錯 |
| GUI 判定 fallback | `is_vb1_report` 53-59 | 改判定邏輯時若未補測試，VB1 正常路徑與非 VB1 拒絕路徑都可能悄悄改變 |
| 死碼誤改 | 舊 `pseudo_basic_proc` 1568/`render_statement` 1701/`calibrate_slot_names` 1831 | 改了沒效果、或重綁順序被動到（3754）導致活路徑換回舊版 |

### 4.2 建議：VersionProfile 物件（主）+ 格式分支（輔）

**不建議純分支**（`if version==1: 舊管線 else: 新管線` 整份
複製）：NE 解析、x86 長度、operand 模擬、統計/報告/GUI 都是
共用的，複製後兩邊口徑與 bug 修復會漂移；且現行函式彼此以
全域表耦合，複製等於複製 3976 行。

**建議的形狀**（僅規劃，未實作）：

```python
@dataclass(frozen=True)
class VersionProfile:
    version: int                 # 1/2/3
    runtime_names: tuple         # ("vbrun100.dll",) 等
    import_name: str             # "VBRUN100"
    inline_tokens: dict          # 每版一份，禁止跨版 update
    oplen_override: dict
    token_semantics: dict
    bos_tokens: frozenset
    decl_types: dict; arg_types: dict; descriptor_types: dict
    load_tokens: frozenset; store_tokens: frozenset; decl_tokens: frozenset
    binops: dict; identity_tokens: frozenset
    fn0_tokens: dict; fn1_tokens: dict; fn2_tokens: dict
    if_tokens: frozenset; branch_tokens: frozenset; ...  # v5 集合群
    roles: dict                  # call/declare/string/double_lit/
                                 # procentry/endproc/colon 等角色→token
    family_ranges: tuple; type_range: tuple; push_small: tuple
    next_pattern: bytes; simulate_params: dict
    format: FormatParams         # §3.4 的常數：魔數、表頭佈局、
                                 # desc 網格、slot 起點、標籤公式偏移…
```

- `analyze(exe, runtime=None, ..., profile="auto")`：先判版本
  選 profile，再把 profile 傳入 `Module`、`HandlerTable`、
  `decode_proc`、命名與渲染函式；函式預設參數給 VB1 profile
  以維持既有呼叫相容（測試直接 import `analyze`、
  `build_proc_names`、`HandlerTable`、`push_small_value`）。
- **VB1 profile 必須引用現有全域表本身**（import 完成、全部
  疊加之後建立），不複製、不改值；新版表是全新 dict。如此
  VB1 路徑的資料與現況逐位元相同，回歸風險只剩「傳參改動」
  本身，可由 11 樣本基準驗證。
- 只有格式真正分歧處才分支，且分支點收斂在少數函式：
  模組判定/表單名（`Module.__init__`）、程序鏈走訪
  （`walk_procs/_walk_from`）、描述子鏈（`discover_global_chain`）、
  程序表通式（`discover_global_proc_table`）。分支以 profile 的
  `format` 參數驅動為優先，參數表達不了才用每版函式。
- 報告只加鍵：`vb_version`、`profile`、`runtime.version`；
  `is_vb1` 保留。GUI 判定改看 `vb_version`。

### 4.3 落地順序與回歸閘門（建議）

1. **先鎖基準**：把 `work_audit/run11.py` 的 11 樣本輸出
   （completion/tokens/precise/family/generic/unknown/slot/
   call/pseudo/desyncs）與 `after11_rattler.json` 定為閘門；
   並把第五輪 6 支新樣本補進 `test_samples.py` EXPECTED
   （目前只有 5 支，§2.9），否則「11 樣本不回歸」沒有自動
   執行者。偽 Basic 全文 hash 一併鎖定（計數相同不保證文字
   相同，稽核修正多屬文字層）。
2. **版本偵測前移 + GUI fallback 修正**（§3.1），此步不動
   任何表；以非 VB1 四支 + 合成「有 modules 的非 VB1 報告」
   測試驗證。
3. **Profile 傳參重構**（§4.2），VB1 profile 引用原表；
   每改一層跑 11 樣本閘門，要求逐項與基準相同。
4. **取得 VB2/VB3 樣本與 runtime 後**，先驗 §3.4 骨架假設
   （#6 程序鏈、#11 desc 網格、#1 模組容器）與 handler
   慣例（NEXT 樣式、SI 推進），再逐版建表；新版完成度口徑
   與 VB1 分開宣告，precise/family/generic 分開報。
5. GUI/CLI 文案與 runtime 自動尋找依版本切換（§3.1/§3.5），
   `test_gui.py` 補 vbrun200/300 尋找與判定測試。

## 5. 函式 / 行號對照表

### 5.1 `vb1_decoder.py`

| 行號 | 名稱 | 角色 | 版本相依 |
|---|---|---|---|
| 44-47 | `RES_TYPES` | 資源類型顯示名 | 否 |
| 50-150 | `NEFile`（`_parse_resources` 91、`_parse_imports` 120） | NE/資源/import 解析 | 否（import 是版本來源） |
| 153-160 | `parse_project_info` | 專案檔案清單掃描 | 副檔名清單可能 |
| 167-181 | `_modrm_len` | ModRM 長度 | 否 |
| 184-334 | `insn_len` | x86-16 指令長度子集 | 否（覆蓋面待新版驗） |
| 344-353 | `INLINE_TOKENS`（8） | inline 記錄種類 | **是** |
| 356-371 | `OPLEN_OVERRIDE`（疊加後 72） | operand 長度修正 | **是** |
| 374-475 | `HandlerTable`（`operand_len` 390、`_simulate` 402、`descriptor_word` 464） | interpreter segment 選擇 + SI 模擬 | 樣式/啟發式是 |
| 482-809 | `TOKEN_SEMANTICS` 疊加段（最終 517） | token→(助記符,說明) | **是** |
| 811-829 | `BOS_TOKENS`(28)/`DECL_TYPES`(7)/`ARG_TYPES`(9)/`DESCRIPTOR_TYPES`(20) | 分類集合 | **是** |
| 832-842 | `push_small_value` | 小整數公式 | **是** |
| 845-875 | `token_semantics` | 精確→公式→區間家族查詢 | 區間是 |
| 881-905 | `symbol_run`/`find_symbol_pools` | 符號池掃描 | 記錄格式是 |
| 908-931 | `discover_symbase` | symbase 評分 | 樣式/範圍是 |
| 939-981 | `_walk_from`/`walk_procs` | 程序表頭鏈切分 | **是** |
| 984-1007 | `proc_entry` | BOS/PROCENTRY 參數記錄 | **是** |
| 1015-1056 | `discover_global_chain` | 全域描述子鏈/slot 累加 | **是** |
| 1059-1087 | `descriptor_area_names` | 描述子區鏡像命名 | **是** |
| 1090-1175 | `Module`（`slot_name` 1167、`prop_name` 1170） | 模組中樞 | 魔數/佈局是 |
| 1181-1257 | `decode_proc` | token 對齊解碼/inline 解析 | inline 格式是 |
| 1265-1301 | `parse_declare`/`declare_signature` | Declare 記錄 | **是** |
| 1314-1423 | `_desc_idx`/`build_proc_names` | desc 網格/池順序命名 | **是** |
| 1429-1543 | `_statement_numeric_stack`/`_split_statements`/`extract_array_assignments`/`extract_scalar_assignments` | 常數表提取 | token 樣式是 |
| 1549-1565 | `BINOPS`(17)/`LOAD_TOKENS`(22)/`STORE_TOKENS`(21)/`DECL_TOKENS`(8) | 渲染與口徑集合 | **是** |
| 1568-1825 | `pseudo_basic_proc`/`render_statement`（舊，死碼） | 舊偽 Basic | 是（勿改） |
| 1831-1860 | `calibrate_slot_names`（無呼叫者） | 舊 slot 校準 | 是（勿改） |
| 1872-1911 | `_IDENT_RE`/`_SYMBOL_FLAG_SET`/`symbol_records` | 符號記錄全集 | flag 集合是 |
| 1914-1964 | `discover_global_proc_table` | 46B 程序描述子表通式 | **是** |
| 1967-2037 | `slot_names_v2`（v4 本體） | (symbase,area) 聯合搜尋 | 先驗/評分是 |
| 2040-2372 | `analyze` | 主流程/統計/完成度/is_vb1 | runtime 名/口徑是 |
| 2375-2461 | `render_text`/`render_pseudo` | 文字報告 | 文案是 |
| 2468-2666 | V5_A/V5_B 表（語意 115+31、oplen 14+15、BOS 4+3、描述子 2） | 第五輪疊加表 | **是** |
| 2674-2700 | `area_symbase_formula`/`descriptor_names` | area 通式命名 | 簽名/公式是 |
| 2706-2779 | v5 渲染集合群（IF 19→22、BRANCH 10、BINOPS_V5 53、IDENTITY 42、FN0 7/FN1 14/FN2 5、LOAD_EXTRA 30/STORE_EXTRA 15 等） | 偽 Basic 分類 | **是** |
| 2782-2936 | `_long_lit`/`simulate_stack_v5` | 運算式堆疊模擬 | 字面值是 |
| 2939-2969 | `_array_desc_name`/`_array_desc_typecode` | 陣列描述子輔助 | 佈局是 |
| 2974-3277 | `render_statement_v5` | 單敘述渲染 | 字面值是 |
| 3284-3731 | `_split_v5`/`pseudo_basic_proc_v5` | 結構還原/縮排/stats | 字面值/公式是 |
| 3734-3754 | 第五輪套用（update/聯集/重綁） | patch 層 | **順序敏感** |
| 3758-3945 | NEW 表（語意 105、oplen 11、BOS 4、描述子 0x0A 等）+ 套用 | 新樣本/稽核疊加 | **是** |
| 3948-3976 | `main` | CLI | 文案/參數是 |

### 5.2 `vb1_gui.py` 與測試

| 行號 | 名稱 | 角色 | 版本相依 |
|---|---|---|---|
| gui 39-50 | `find_runtime` | 同目錄找 vbrun100 | **是** |
| gui 53-59 | `is_vb1_report` | VB1 判定（含 modules fallback） | **是（地雷）** |
| gui 62-77 | `non_vb1_message` | 非 VB1 文案 | 是 |
| gui 80-242 | 顯示名/完成度列/總覽/常數/符號/偽 Basic 取用/匯出/`decode_file` | 純邏輯層 | 多為資料驅動 |
| gui 258-715 | `Vb1GuiApp`（工具列 308、主畫面 354、解碼執行緒 494-539、完成判定 541-575、匯出 699） | tkinter 介面 | 文案/判定是 |
| gui 718-733 | `main` | GUI 入口（可預載 exe） | 否 |
| test_decoder 8-135 | rodent 斷言 + HandlerTable 抽查 | 回歸 | 鎖 VB1 行為 |
| test_decoder 138-313 | rodent/Rattler 偽 Basic 稽核迴歸 | 回歸 | 鎖文字層 |
| test_samples 30-72 | 5 VB1 + 4 非 VB1 EXPECTED | 回歸 | 缺新 6 支 |
| test_gui 41-92 / 94-144 | 邏輯測試 / UI 測試 | 回歸 | 只驗 vbrun100 |

## 6. 未解 / 需樣本才能定案

1. VB2/VB3 的 runtime 檔名與 import 名在現行程式中僅以
   `VBRUN` 前綴被辨識（2357-2358）；實際 import 字串、
   interpreter segment 佈局、NEXT 樣式、SI 推進慣例皆未驗。
2. §3.4 十五項格式假設在 VB2/VB3 的成立程度未知；其中程序
   表頭鏈與 desc 網格若不同，命名/切分骨架需新實作而非參數
   調整。
3. VB1 既有未解（README 未解清單：標籤描述子記錄格式、
   DECL 372D/3736 Currency/Variant 推定、BOS frame 對應等）
   在分版時應原樣保留在 VB1 profile 的說明/推定標記中，
   不可因重構而遺失誠實邊界。
