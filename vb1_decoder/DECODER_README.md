# VB1/VB2/VB3 萬用解碼器（Python 版，第九輪）

Visual Basic 1.0/2.0/3.0（VBRUN100/200/300）p-code 靜態解碼器／
反編譯器，純 Python 標準函式庫，不依賴 pip 套件。
**只做靜態分析，絕不執行原版 exe/dll。**

## 第九輪（2026-12-28）：method/間接呼叫/結構化/VB1 Strict-A

研究證據：`work_v9/methods/report.md`、`work_v9/structure/report.md`、
`work_v9/vb1tighten/report.md`；整合量化 `work_v9/stats_v9.json`、
報告 `work_v9/integrate_report.md`。樣本與 runtime 只靜態分析、
絕不執行；第八輪備份在 `work_v9/backup_v8/`。

### 攻下什麼

- **Tier A**：dispatch 字串族定案（id19=`Left$`、id24=`Right$`、
  id38=`String$(n,string)`，連同 Space$/String$(n,code)/LTrim$/
  RTrim$/Len）；Variant Or/Xor/Eqv/Imp 與比較族入 binop，VB3
  `4468`/VB2 `42C6` 更正為 Variant `=`（舊 CBool 渲染錯誤）；
  Declare frame 整族 identity + `6819` ADJ_SP；method 引數模型
  （width 追蹤、引數區/省略槽/return 槽、`CALL_FRAME` 不 pop
  method、`4875/4A23` vtable30）；間接呼叫 RCDATA id2 模板命中
  **39/255** 渲染真名計 restored，未命中 `indirect_<seg>_<slot>`
  身分渲染不計 restored；索引屬性彈 index/obj；呼叫引數依 nargs
  自堆疊頂收集；Select dispatch 雙目標分支。
- **Tier B 明標不計 restored**：method 推定名只作註解、Str$、
  圖形 frame 中性狀態機渲染（Line/PSet 語意未定案）。
- **結構化第一期**：`_vb23_pseudo_proc` 內 hammock If/Else/ElseIf
  + Label 保留 + For Integer 配對縮排；stats 新增
  `structured_if/retained_branch/label_defs/for_paired` 等。
  restored 計數不因結構化灌水。Else/End If marker 口徑改變，
  marker 類數字不可與第八輪直接比較。Select/Do/While/For 註解
  外殼為第二期，未轉換者保留 GoTo+Label 並標原因。
- **VB1 修正**：LOF_FN 渲染、Const 字串補引號、End Select 誤置
  改 Select dispatch 清理註解。

### VB1 三口徑（重要：口徑變嚴非退步）

VB1 保留寬鬆口徑欄位供迴歸連續性，新增 Strict-A 同分母與
Strict-A 可執行分母，進 stats/report/GUI。11 支合計：寬鬆
**19,773/19,773（100%）**；Strict-A 同分母
**14,356/19,773（72.60%）**；可執行分母
**14,356/15,686（91.52%）**。Strict-A 低於 100% 是因為註解行、
Return/Exit 歧義、明標推測與 placeholder 不再全計 restored，
或自可執行分母排除，**不是解碼退步**。研究基線 Strict-A
14,371/19,773（72.68%）；第九輪少 15 句來自 End Select 誤置
修正，屬誠實口徑。身分名敘述 928 句只追蹤、不降級。

### 量化（31 支，第八→第九）

VB2/VB3 20 支 restored **22,803/27,750（82.17%）→
23,127/27,750（83.34%）**，淨增 +324；VB2 5,397→5,463
（76.95%），VB3 17,406→17,664（85.54%）。失步全 0。
逐支 18 支上升或持平；FS.EXE -4、CARDWAR2.EXE -2 為堆疊
模型修正後暴露未知 token/underflow 的誠實降級（完成度 FS
維持 91.3%、CARDWAR2 95.8%→95.7%），量化見整合報告。
結構化 If **2,745/3,341 part（82.16%）**（VB2 69.38%、
VB3 86.43%），保留分支 1,799、Label 722、For 配對 140。
partial 主因仍為 VB3 unknown 與 VB2 family 長尾；圖形/Str$
以 Tier B 明標 partial，間接未命中 216。

### 仍未解 / 部分修

Select 真運算式與 Case 值、For 變數/界限、Do/While、Variant
For、bare_expr 延續/遺失區分、ACCORD 一處 Left$ underflow、
Format$ id50（無樣本 token 只登記）、method 真名/Str$/圖形
語意 Tier B、VB2 family 與 VB3 unknown 長尾。`select_expr`
身分名與 bare_expr 殘留只註記不標 partial，決策與取捨見
整合報告。

### 回歸與測試

`test_decoder.py` 新增第九輪迴歸 ALL PASS；`test_samples.py`
215 PASS（完成度/restored 下限更新第九輪實測，VB1 新增
Strict-A 雙下限）；`test_gui.py` 39 PASS / 0 FAIL（UI 無顯示
環境 SKIP）。第九輪打包 `vb1-decoder-v9.zip` 並同步 GitHub
repo 與展示頁（下載 bytes/SHA-256 見展示頁與 repo README）。

---

## 第八輪（2026-12-28）：偽 Basic 還原率深挖

研究證據：`work_v8/partial/report.md`（partial 根因分類）、
`work_v8/handlers/report.md`（handler/dispatch id 定案）、
`work_v8/structure/report.md`（結構量化/VB1 稽核/人工抽查）。
樣本與 runtime 只靜態分析、絕不執行；第七輪備份在
`work_v8/backup_v7/`。

### partial 根因盤點（20 支，第七輪基線）

20 支（16+盲測 GOLF/CARDWAR2/CLOCKSOL/TTT）敘述 27,750、
restored 20,484、partial 7,266。含根因敘述前列：unknown
4,261（58.6%，VB3 主因）、family 1,701（VB2 主因，佔其
partial 82.4%）、explicit 合計 1,833、underflow 536、
間接呼叫未對應 253。另誠實盤點「計 restored 但語意缺漏」：
variant_op placeholder 221 敘述、method 引數未知 189、
For/Select 註解 473、If…GoTo 結構未還原 2,766。

### 攻下什麼（Tier A，handler 證實）

- **runtime dispatch id 系統**（新發現）：handler call dispatch
  helper 後描述子 byte `b` 決定函數 id=b+1，VB2/VB3 共用 id
  表。證實 id32=字串串接 `&`、id6=`Chr$`、id10=`Mid$`。
- **Variant 運算子表定案**：VB3 `40DF`=`+`、`416A`=`-`、
  `4160`=`*`；VB2 `3F56`=`+`、`3FD0`=`-`（舊名
  VARIANT_TYPE_CHECK 為誤名）。placeholder 消除。
- **真 bug 修正**：VB3 BOOL_CMP `448C` 應為 `<=`（舊渲染
  `>` 錯）；SET_PROP operand 屬性 id 被丟棄（賦值呈一般
  賦值）已修 `obj.prop_xx = val`；FOR_NEXT_STORE 渲染假
  目標 `@0x4775` 改真目標 ops[1]；Select Case 呈運算式。
- **參照載入族**：VB3 `4CA8` LOAD_PROP_REF（571 次，盲測
  partial 主因）、`4EB0` 索引屬性、`4A7F/3200/2CC4/2CF0/
  31C2`、VB2 `2A87/2A81` 全域載入、`321B/3164`。
- **For Integer**：VB3 `1A7E` For 設定 pop3 渲染
  `For var = start To limit`、`1C8A` Next。
- **Single 常數/運算/比較**：`37D8`=10、`379A`=2、
  fmulp/fdivrp、Single `>`/`<`（jcc 證實）；VB2 fld1、
  faddp、NOT、整數 `>=`、陣列載入變體、dup 分支、堆疊清理。
- Tier B（堆疊證實、身分推定：Declare frame 族、圖形
  frame、Print、Str$/Space$/Left$/Len 等）**不計 restored**，
  避免推定灌水；清單見 handlers 報告。

口徑變化一處：新 LOAD/STORE 標籤入描述子分母（Accordion
250→380，身分對應全滿），完成度其餘口徑同第七輪。

### 量化（restored 第七→第八輪）

已知 16 支：VB2 4,917/6,949（70.8%）→ **5,278/6,949
（75.9%）**；VB3 14,799/19,051（77.7%）→ **16,103/19,051
（84.5%）**。含盲測 20 支：VB2 5,035/7,099→5,397/7,099
（76.0%）、VB3 15,449/20,651→17,406/20,651（84.3%）。
完成度 VB2 90.1–98.0%、VB3 86.9–99.5%（逐支見
`work_v8/stats_v8.json`）；盲測 CLOCKSOL 87.8%→99.1%、
CARDWAR2 88.2%→95.8%、TTT 91.1%→95.4%、GOLF 96.5%→96.6%。
失步全 0。VB1 11 支全 100.0% 不退步（19,773/19,773
restored，partial 0；但結構稽核指出註解行/推測/placeholder
仍計 restored，口徑寬鬆，見 structure 報告 §2）。

人工抽查（分層隨機 seed 20261228，第七輪基線）：VB2/VB3
restored 70 句正確 0、身分名可接受 30、錯誤 40，加權
可接受 41.2%；VB1 36 句加權可接受 67.9%。第八輪修掉其中
SET_PROP/BOOL_CMP/variant_op 類錯誤，抽查未重跑，不宣稱
新正確率。

### 仍未解

method 引數個數與 vtable 方法名、間接呼叫靜態目標、
Declare frame/圖形 frame 整族建模、runtime id19/24/38/50
與轉換族對應、Variant Or/Xor/Eqv/Imp 入口、VB2 family
長尾（284 相異）、結構化 If/Case/Do 還原（現 If…GoTo
2,766 敘述）、VB1 restored 口徑收緊。

### 回歸與測試

`test_decoder.py` 新增第八輪迴歸全 PASS；`test_samples.py`
下限更新第八輪實測並登記 CLOCKSOL；`test_gui.py` 全 PASS。
GUI 截圖 `gui_screenshots/10_gui_vb3_v8.png`（偽 Basic 分頁）、
`11_gui_vb2_v8.png`。

---

## 第七輪（2026-12-28）：描述子身分/真呼叫/事件命名/偽 Basic 角色修正

研究證據：`work_v7/descriptor/report.md`（seg3/operand/表單/事件）、
`work_v7/calls/report.md`（真呼叫/Declare）、
`work_v7/pseudo/report.md`（偽 Basic 角色/堆疊）、
`work_v7/blind/report.md`（新樣本盲測）。樣本與 runtime 只靜態
分析、絕不執行；第六輪備份在 `work_v7/backup_v6/`。

### 口徑修正（重要：第七輪完成度不可與第六輪直接比大小）

完成度七元件權重不變（程序切分 .15／token 對齊 .20／語意命名
.15／型別 BOS .10／描述子對應 .15／呼叫 Declare .10／偽 Basic
.15），但兩個元件的**定義**依 handler 證據修正：

1. **描述子/符號對應**：第六輪計「operand 對到變數真名」恆 0。
   第七輪計**身分對應**（operand 分類到穩定身分：heap offset
   `(segment, offset)`、屬性 ID `0xC000+n`、控制項索引
   `0x8000+index`、小方法 ID），合計 34,958/35,093 = 99.62%；
   **真名對應另報** 163/35,093 = 0.46%（僅 VB2 控制項索引且
   模組↔表單經事件投票證實者）。身分名（`var_seg4_00a0`、
   `prop_08`）不是原變數名，變數名本體仍不在 exe 內。
2. **呼叫/Declare**：第六輪 VB3 分母 10,161 是**誤分類**——
   CALL_DESC4 家族 `{00CC,006A,0609,050F,0481,024A,0425,007E}`
   經 handler 反組譯證實是**陣列元素存取**（operand=[維度,
   描述子]），不是程序呼叫。第七輪分母改真呼叫家族
   VB2 `{55F6,55F9,55C0}`、VB3 `{62DD,62E0,62A7}`，分子計
   直呼叫描述子對應（程序+外部 Declare），間接呼叫（operand
   為模組資料區 slot、執行期填入）計未對應：
   VB2 442/568 = 77.8%（數字同第六輪、意義不同：126 全是間接）、
   VB3 1,082/1,211 = 89.3%（直 919 程序+163 外部+0 其他；
   取代第六輪 0/10,161）。陣列存取另計（VB3 合計 10,203 次
   含 00E0），不混入呼叫。
3. **偽 Basic 分母**：VB3 真呼叫 token 第六輪誤標
   `STMT_MARK_DESC`，僅含該 token 的敘述被排除在分母外；
   第七輪改標 CALL_PROC 後計入，VB3 敘述分母
   18,277 → 19,051（更嚴格），restored
   3,079 → 14,799（77.68%）。VB2 分母不變 6,949，
   restored 1,463 → 4,917（70.76%）。

因此第七輪完成度跳升主要來自口徑修正（描述子身分、呼叫分母）
與偽 Basic 角色修正，不代表原名還原率跳升：**程序名/變數名
直接還原仍 0%**。

### 16 支樣本：第六輪 → 第七輪逐支對照

| 樣本 | 版 | 第六輪 | 第七輪 | 程序 | token | 精確語意 | 家族 | 描述子身分（真名） | 真呼叫對應 | 偽 Basic |
|---|---|---:|---:|---|---:|---:|---:|---|---|---|
| Hangem | VB2 | 70.7% | **97.1%** | 28/28 | 5,947 | 95.3% | 251 | 884/884（真名 0） | 0/0 | 968/1,176 |
| Ball Climber | VB2 | 72.5% | **92.0%** | 10/10 | 1,532 | 85.5% | 178 | 269/269（真名 0） | 10/10 | 104/210 |
| Four Seasons | VB2 | 71.2% | **90.4%** | 84/84 | 7,334 | 91.2% | 533 | 1,980/2,061（真名 0） | 130/197 | 766/1,188 |
| Double Match | VB2 | 72.5% | **91.6%** | 89/89 | 5,451 | 87.7% | 627 | 1,355/1,390（真名 14） | 129/144 | 498/910 |
| Neural Ned | VB2 | 69.9% | **94.7%** | 73/73 | 9,503 | 96.0% | 355 | 2,949/2,959（真名 39） | 46/60 | 1,326/1,640 |
| Zanti! | VB2 | 73.4% | **95.3%** | 38/38 | 3,822 | 92.5% | 276 | 1,174/1,174（真名 103） | 23/23 | 412/570 |
| King's Corners | VB2 | 72.1% | **93.5%** | 61/61 | 5,297 | 93.2% | 344 | 1,377/1,386（真名 7） | 86/110 | 722/985 |
| Icicle Solitaire | VB2 | 69.8% | **89.2%** | 27/27 | 1,815 | 88.1% | 212 | 406/406（真名 0） | 18/24 | 121/270 |
| Cyberspace Crossword | VB3 | 60.6% | **95.8%** | 141/141 | 60,353 | 95.4% | 0 | 8,142/8,142（真名 0） | 184/189 | 7,170/9,125 |
| Bogle | VB3 | 60.4% | **90.4%** | 62/62 | 12,812 | 94.1% | 0 | 2,600/2,600（真名 0） | 18/18 | 441/1,025 |
| Noisy Video Poker | VB3 | 61.0% | **88.3%** | 63/63 | 7,801 | 92.3% | 0 | 1,242/1,242（真名 0） | 121/190 | 563/1,043 |
| Game of the Amazons | VB3 | 59.8% | **90.9%** | 32/32 | 4,402 | 84.4% | 0 | 809/809（真名 0） | 33/33 | 375/681 |
| Accordion Solitaire | VB3 | 59.9% | **82.0%** | 29/29 | 1,736 | 82.0% | 0 | 250/250（真名 0） | 31/60 | 78/257 |
| SWATM | VB3 | 63.8% | **93.3%** | 68/68 | 10,544 | 96.0% | 0 | 2,930/2,930（真名 0） | 81/107 | 1,085/1,443 |
| WinTriv | VB3 | 72.9% | **96.3%** | 27/27 | 1,240 | 95.8% | 0 | 398/398（真名 0） | 9/9 | 182/228 |
| BCRYP | VB3 | 64.6% | **98.9%** | 242/242 | 30,967 | 99.2% | 0 | 8,193/8,193（真名 0） | 605/605 | 4,905/5,249 |

合計：VB2 程序 410/410、token 40,701、精確語意 92.50%、含家族
99.32%、描述子身分 10,394/10,529、真名 163、真呼叫 442/568、
偽 Basic 4,917/6,949、失步 0；VB3 程序 664/664、token 129,855、
精確語意 95.49%、描述子身分 24,564/24,564、真名 0、
真呼叫 1,082/1,211、偽 Basic 14,799/19,051、失步 0。
事件參照 382 筆（占程序 382/1,074），其中 209 筆組出
「控制項真名_事件推定名」（VB2 79、VB3 130），其餘推定序號明標。
表單 88：caption 85/88、幾何 78/88、控制項記錄 854/1,522
（count 含陣列元素/選單/VBX；記錄中 caption 367、幾何 618、
font 385）。Declare 池函式 VB2 27、VB3 37，與 seg3 外部描述子
逐支相等；池記錄 link 非零 17 筆全數等於外部描述子 w23
（其中函式 12 筆可對名，DLL 記錄 5 筆）。

### 攻下什麼（證據）

- **seg3 佈局定案**：8B header + 64B 模組描述子 + 56B 程序表，
  NE 重定位 offset = 程序表首筆+38（16/16）；修正第六輪 VB3
  記錄起點晚 36B。模組↔表單改事件參照投票（證實），無票模組
  標全域/BAS 推定。
- **operand 分類**：heap offset 27,367、prop_id 6,990、
  control_index 543（僅 VB2）、method_id 58、special 135；
  handler 定址證據見 descriptor 報告 §2.1。
- **事件/表單**：控制項記錄鏈與 `ff<event> <desc+1>` 事件參照
  格式定案；表單 caption/幾何、控制項 caption/幾何/font 抽出。
- **真呼叫/Declare**：直/間接 handler 同構證據；Declare 池
  `[len][name][link u16][00]` 格式定案（哨兵 link 0x48 不再
  併入名尾，如 FillRect）；外部描述子判準與數量逐支相等。
- **偽 Basic 角色修正**：陣列 load/store 方向（00CC store）、
  屬性 get/set/resolve 方向（kind 0x11/0x12，第六輪 VB3
  STORE_DESC_B 賦值方向反）、字串存入、VB2 比較方向
  （CMP_LE/GE 舊標籤實為 GT/LT）、PUSH_0B/0C/-1B、
  CALL 不彈 nargs（引數框 arg 參照）、跨 BOS 持久堆疊+
  partial 回滾（resync）、Variant/Select/For/Dim/method
  保守角色、Else/End If 標記。階段 4 家族/未知推定分類
  （原型 81/84%）**不計 restored**，避免推定灌水；runtime
  函數身分未定案者維持 partial。

### 新樣本盲測

VB2 GOLF.EXE（slgolf10）96.5%、VB3 BENWARE CARDWAR2 88.2% /
CLOCKSOL 87.8% / TTT 91.1%，程序切分與失步皆 100%/0；
VB3 盲測偽 Basic 較低（未知 token 較多）。來源/hash/排除候選
見 `work_v7/blind/report.md`；樣本 exe 不打包、不上傳。

### 誠實邊界 / 仍未解

- 程序名/變數名本體不在 exe（直接還原 0%）；事件名
  （Click/Timer 等）為推定，參照到哪個程序才是證實；
  選單控制項名、表單本體事件（Load/Resize 等）參照未解。
- 屬性 ID（0xC000+n）→屬性名、小方法 ID→方法名未定案；
  heap 物件 offset→控制項真名（VB3 主要路徑）未對應，
  故 VB3 真名率 0。
- 間接呼叫 slot→描述子對應表未找到（255 次）；Declare
  逐參數型別/Alias、描述子→函式名（link=0 者）未驗證。
- 偽 Basic restored 為堆疊平衡+handler 角色口徑：Variant
  運算子（`variant_op` placeholder）、method 引數、For 標頭
  細節仍有推定/缺漏明標；家族/未知 token 與 runtime 函數
  身分未逐一定案。完成度是公式口徑，不宣稱逐字原始碼還原。

### 回歸與測試

- VB1 11 樣本全 100.0%，`work_audit/run11.py` 輸出與
  `after11_rattler.json` 逐項相同。
- `test_decoder.py` 新增第七輪迴歸（陣列非呼叫、屬性方向、
  比較方向、事件命名、Declare 池、表單 caption/幾何）全 PASS；
  `test_samples.py` 登記 VB1 11 + VB2/VB3 16 + 盲測 3 + 非 VB 4，
  下限更新第七輪實測；`test_gui.py` 邏輯+Xvfb UI 全 PASS。
- GUI 新增「表單/Declare」分頁（caption/幾何/控制項記錄/事件
  參照/Declare 清單/呼叫摘要），總覽顯示身分/真名與真呼叫，
  程序樹顯示事件名；截圖 `gui_screenshots/08_gui_vb2_v7.png`、
  `09_gui_vb3_v7.png`。

---

## 第六輪（2026-12-28）：整合 VB2/VB3 支援

研究證據：`work_v6/architecture.md`（架構/擴充點）、
`work_v6/vb2_format.md`、`work_v6/vb3_format.md`（容器/描述子/
p-code 格式與原型）、`work_v6/blind/report.md`（16 支真樣本盲測）。
樣本與 runtime 只靜態分析、絕不執行；版本一律 NE import 實測。

### 支援版本

| 版本 | NE import | runtime | 容器 | 語意表 | 樣本實測 |
|---|---|---|---|---|---|
| VB1 | VBRUN100 | vbrun100.dll | 模組在 RCDATA、程序表頭鏈、符號池 | 517 條精確 | 11 支完成度全 100.0% |
| VB2 | VBRUN200 | vbrun200.dll | seg3 描述子 + seg4 起 code segment；表單 RCDATA `FF CC 2B 00` id3 起成對 | 139 條精確 + 家族分類 | 8 支 69.8–73.4% |
| VB3 | VBRUN300 | vbrun300.dll | 同 VB2 骨架；表單 RCDATA `FF CC 2C 00` id4 起成對（id 跳過 3、id0 幻影項） | 136 條精確（原型 127 + BOS/ENDPROC 定案） | 8 支 59.8–72.9% |

版本偵測前移：先由 NE import 判定版本，再自動找 exe 同目錄對應
runtime 並驗證其常駐名配對（配錯版不使用、報告明示；VB2/VB3 無
runtime 時 token 層未解碼、完成度歸零，不冒充）。CLI 新增
`--vb-version auto/1/2/3`（預設 auto）；`--module` 對 VB2/VB3 為
segment 編號。報告新增 `vb_version`/`supported`/`runtime_warning`
等鍵，`is_vb1` 保留相容。非 VBRUN100/200/300 短路回傳完成度 0。

### 16 支樣本：盲測 0% → 第六輪完成度

盲測為整合前現版解碼器（正確拒絕、模組辨識 0、完成度全 0.0%）。
完成度七元件權重同 VB1（程序切分 .15／token 對齊 .20／語意命名
.15／型別 BOS .10／描述子對應 .15／呼叫 Declare .10／偽 Basic
.15），分母定義見下節；精確/家族語意分開統計。

| 樣本 | 版 | 盲測 | 第六輪 | 程序 | token | 精確語意 | 家族 | 描述子對應 | 呼叫對應 | 偽 Basic |
|---|---|---:|---:|---|---:|---:|---:|---|---|---|
| Hangem | VB2 | 0.0% | **70.7%** | 28/28 | 5,947 | 95.3% | 251 | 0/884 | 0/0 | 77/1,176 |
| Ball Climber | VB2 | 0.0% | **72.5%** | 10/10 | 1,532 | 85.5% | 178 | 0/269 | 10/10 | 41/210 |
| Four Seasons | VB2 | 0.0% | **71.2%** | 84/84 | 7,334 | 91.2% | 533 | 0/2,061 | 130/197 | 390/1,188 |
| Double Match | VB2 | 0.0% | **72.5%** | 89/89 | 5,451 | 87.7% | 627 | 0/1,390 | 129/144 | 225/910 |
| Neural Ned | VB2 | 0.0% | **69.9%** | 73/73 | 9,503 | 96.0% | 355 | 0/2,959 | 46/60 | 245/1,640 |
| Zanti! | VB2 | 0.0% | **73.4%** | 38/38 | 3,822 | 92.5% | 276 | 0/1,174 | 23/23 | 149/570 |
| King's Corners | VB2 | 0.0% | **72.1%** | 61/61 | 5,297 | 93.2% | 344 | 0/1,386 | 86/110 | 294/985 |
| Icicle Solitaire | VB2 | 0.0% | **69.8%** | 27/27 | 1,815 | 88.1% | 212 | 0/406 | 18/24 | 42/270 |
| Cyberspace Crossword | VB3 | 0.0% | **60.6%** | 141/141 | 60,353 | 95.4% | 0 | 0/8,142 | 0/7,725 | 761/9,048 |
| Bogle | VB3 | 0.0% | **60.4%** | 62/62 | 12,812 | 94.1% | 0 | 0/2,600 | 0/965 | 100/1,009 |
| Noisy Video Poker | VB3 | 0.0% | **61.0%** | 63/63 | 7,801 | 92.0% | 0 | 0/1,242 | 0/134 | 150/1,010 |
| Game of the Amazons | VB3 | 0.0% | **59.8%** | 32/32 | 4,402 | 84.4% | 0 | 0/809 | 0/201 | 95/664 |
| Accordion Solitaire | VB3 | 0.0% | **59.9%** | 29/29 | 1,736 | 82.0% | 0 | 0/250 | 0/30 | 42/245 |
| SWATM | VB3 | 0.0% | **63.8%** | 68/68 | 10,544 | 96.0% | 0 | 0/2,930 | 0/305 | 419/1,438 |
| WinTriv | VB3 | 0.0% | **72.9%** | 27/27 | 1,240 | 95.5% | 0 | 0/398 | 0/0 | 52/219 |
| BCRYP | VB3 | 0.0% | **64.6%** | 242/242 | 30,967 | 99.2% | 0 | 0/8,193 | 0/801 | 1,460/4,644 |

合計：VB2 程序 410/410、token 40,701、精確語意 92.50%、含家族
99.32%、失步 0、表單 44、控制項名 473/684（非空/含空名）；
VB3 程序 664/664、token 129,855（含 ENDPROC 對，原型口徑
128,527 不含）、精確語意 95.46%、失步 0、表單 44、控制項名
817/838。**程序名直接還原 VB2 0/410、VB3 0/664（0%）**。

### 完成度分母定義（VB2/VB3）

1. **程序切分**：ENDPROC 對（`0E5E 0E5B`）對齊程序 / 全部程序。
2. **token 對齊解碼**：失步 0 時 1.0，否則（程序−失步段）/程序。
3. **token 語意命名**：已知（精確+家族）/ 全部 token；精確與家族
   另分開報（VB3 無家族分類，已知=精確）。
4. **型別/BOS 分類**：BOS 描述子區（VB2 `4700–4827`、VB3
   `4800–49D0`）與型別標記 token 中，精確標籤者 / 該區 token。
5. **描述子/符號對應**：LOAD/STORE/PROP 描述子 operand 已命名 /
   該類 operand。VB2/VB3 無符號池、operand 無法對應變數名，
   分子恆 0；表單/控制項名另列，不混入分母灌水。
6. **呼叫/Declare**：呼叫目標已對應 / 呼叫 token（VB2 CALL_PROC
   家族、VB3 CALL_DESC4 家族）。VB2 operand[1] 對到 seg3 程序
   描述子者計「推定名對應」（442/568）；VB3 描述子未對應到程序
   計 0（0/10,161）；Declare 記錄在 id2 未解析、只列字串不計分。
   分母為 0 時該元件 1.0（同 VB1 `ratio` 口徑，Hangem/WinTriv）。
7. **偽 Basic 還原**：restored / 敘述（BOS 切分，排除僅
   epilogue/cleanup/mark 敘述）；含未知/家族 token、呼叫記錄、
   屬性分派或堆疊不平衡者明標 `partial`，不計 restored。

### 格式差異（VB1 → VB2/VB3）

- 容器根本改變：VB1 模組全在 RCDATA（含符號池+程序表頭鏈）；
  VB2/VB3 align_shift=8、seg1 stub/seg2 data/seg3 描述子/
  seg4 起每模組一 code segment，表單定義與名稱清單在 RCDATA
  成對出現（名稱清單總數=表單 count+1，88/88 表單驗證）。
- seg3 程序描述子 56B/筆：VB2 以 w20=`0FFD` 掃描分組、w12=程序
  起始；VB3 以 seg3 重定位定錨模組表、+16=程序起始。兩版程序
  群組與 ENDPROC 切分逐一吻合（410/410、664/664）。
- p-code 仍 direct-threaded（token=runtime interpreter handler
  offset，NEXT `26 AD FF E0`），但 token 編號空間三版全不同，
  語意表/operand override/BOS 集合必須分版；operand 長度以
  handler SI 推進模擬推導（VB2 模擬器依原型、VB3 沿用 VB1
  模擬器+override），inline 字串記錄 VB2 `3714`/VB3 `389A`。
- 偽 Basic 以 token 角色映射共用堆疊渲染器（push/load/store/
  二元運算/分支/呼叫），做不到的敘述明標 partial（VB2 restored
  21.1%、VB3 16.8%），不套 VB1 集合、不假裝逐字原始碼。

### 誠實邊界 / 未解（VB2/VB3）

- **程序名/變數名本體不在 exe 內**（seg3 無字串、id2 無程序名），
  直接還原 0%；顯示名為「模組標籤_Proc序號」推定，模組↔表單
  僅在 code segment 數與表單數相等時依順序推定並明標，
  事件名（`_Click` 等）未重建。
- 描述子對應元件 0%（load/store operand 無名可對）；VB3 呼叫
  對應 0%（CALL_DESC4 描述子→程序未解）；Declare 記錄格式
  （id2）未解，只列 DLL/函數名字串。
- 表單定義屬性/控制項記錄完整格式、id2 全域表欄位、模組↔表單
  對應鍵（field9/module descriptor 欄位）未解；VB2 未知家族
  token 與 VB3 語意表外 token（出現量約 4.5%）未逐一定案，
  部分標籤為推定（格式報告逐項標明）。
- 完成度約 60–73% 主要被描述子/呼叫命名（權重 .25）與偽 Basic
  partial 拉低，是誠實口徑，不宣稱與 VB1 100.0% 同等還原。

### 回歸與測試

- VB1 11 樣本回歸守住全 100.0%：`work_audit/run11.py` 輸出與
  `after11_rattler.json` 逐項相同（completion/token/精確語意/
  slot/call/偽 Basic/失步）。
- `test_samples.py` 登記 VB1 11 支（含第五輪新 6 支）+ VB2/VB3
  16 支 + 非 VB 4 支，樣本不在 repo 時 SKIP 明示；
  `test_decoder.py` 新增版本偵測/VB2/VB3/配錯 runtime 檢查；
  `test_gui.py` 新增版本判定、modules fallback 回歸與
  VB2/VB3 GUI 邏輯（Xvfb UI 全 PASS）。
- GUI（`vb1_gui.py`）：選檔即判版本、自動找對應 runtime、總覽/
  程序樹/偽 Basic/符號表對 VB2/VB3 可用；截圖見
  `gui_screenshots/04_gui_vb2.png`、`05_gui_vb3.png`。

---
## 稽核修正（2026-12-27，推磚到底檢驗案例）

以《老鼠復仇記》獨立重製實測 bug（磚推到底應推不動、卻消失）稽核
解碼器，發現偽 Basic 兩類系統性錯誤，token 切分/operand 長度無誤：

1. **Else 本體漏標**：If/ElseIf 假跳目標為 Else 本體時未輸出 `Else`
   行，Else 本體看似前一分支延續。rodent `FPushBlock` 其他 ch 的
   `Else: Exit Do @4faa` 因此被誤讀為落到 Wend。已修正（假跳目標 +
   前一敘述 Branch 跳過 Else 本體判定），rodent 偽 Basic 新增 14 處
   Else、148 行變更。
2. **Integer 比較方向全錯**：依 vbrun100 seg2 handler 逐式定案
   （堆疊 a,b，cmp 計算 a-b）：2d37 `=`、2d34 `=`、2d4a `<>`、
   2d5d `<=`、2d70 `>=`、2d83 `>`、2d96 `<`。舊表（CMP_GE=2d4a 等）
   與實際不符，已更名修正；同類 placeholder 一併修正：349d Variant
   `=`、3008 Double `>`、2f4c `^` 次方。
3. 11 樣本回歸：完成度/token/slot/call/偽 Basic 計數與修正前
   逐項相同（全 100.0%、失步 0），`test_decoder.py` 新增 Else 與
   比較方向迴歸檢查。殘餘風險：偽 Basic 仍有 `(?` 缺運算元
   （rodent 3 行）、`prop_`/`field_` 未定名、巢狀 If 本體敘述
   渲染不完整（如 FPushBlock HOLE 分支 FldDraw 未呈現），判讀
   邊界條件時須對照 token 層分支目標。

## 稽核修正第三批（2026-12-27，Rattler Race 檢驗案例）

Rattler 解碼完成度 100% 但偽 Basic 渲染多錯（token 對齊正確），
逐類對照 vbrun100 handler/原始 bytes 定位根因並修正：

1. **單行 If…Else 吞/錯置**：整句 `cond IF_FALSE then BRANCH else`
   交通用渲染，兩分支運算元同堆疊，Else 賦值覆蓋 Then（WormSetLen
   只呈 Else、MoveSnakeAtWorm 方向名反轉、NewApples ElseIf 鏈塌縮、
   擦尾 ch 反轉）。改為敘述層解析 If/ElseIf/Else 鏈分段渲染。
   kind49 IF token（2987/296c/2949）非 ElseIf 專屬，ElseIf 改以
   敘述首 Branch 結構判定（SizeField `If visible Then fVis = 1`
   不再誤呈 ElseIf 吞本體）。
2. **守衛 If 遺失**：`cond IF_FALSE EXIT_BRANCH` 整句被 proc 層
   「含 Exit token 即覆寫 Exit Do」吞掉條件。Exit 改依跳躍目標
   判定種類（Return→Exit Sub/Function、跳出 For/While/Do→對應
   Exit），整句覆寫只限單一 Exit token。鍵盤/滑鼠 mode 守衛、
   出口 X 條件、Timer `Rnd < 0.4/0.1` 皆還原。標籤目標等於
   BOS offset 時 stmt_at 差一敘述致 Else 漏標，一併修正
   （容忍 BOS 與首 token 差 ≤4 bytes）。
3. **賦值遺失**：Declare 呼叫清理 token（41d6/15d4）提前回傳
   吞掉後接 STORE（GetPrivateProfileInt 賦值）；3977 為 Declare
   控制項引數框標記非方法，舊提前回傳吞 FldGet 回傳賦值與
   Recurse ch。皆移除提前回傳，交賦值/呼叫渲染。
4. **runtime 函數呼叫（0ba3/0cd5）**：handler 以
   `mask & 0xfff` 為函數 id、高 nibble 為回傳型別。舊版把回傳槽
   呈運算元，MsgBox 呈比較式（`szAppCaptionC <> 2`）。改哨兵
   消費 + id 對照（11 樣本上下文定案）：1 Beep、2 DoEvents、
   3 InputBox、4 LoadPicture、5/6 MsgBox、8 SendKeys，
   未知 id 呈 `RuntimeFn_<id>`。
5. **Rnd/Sgn/Abs/Mod/Asc**：1652=Rnd 無參、1658=Rnd(arg)
   （handler call 48f9 thunk；舊列 IDENTITY 致呈 `1#`）、
   2df7=Sgn（pop/cdq/neg/adc dx,dx；舊呈 TO_BOOL/消失）、
   2d22=Abs 一元（舊列二元 `-` 吞運算元，Form_Unload Movement
   寫入引數遺失）、2d06/2cfa=Mod（舊呈 `-`/消失）、
   2e2d=Long `*`、46f7=Len(Variant)、46c5=Asc。
6. **Dim/For/2D 陣列**：Dim 敘述以跳過宣告的 Branch 開頭被誤標
   `Else: Dim` 且只呈第一個宣告；改全宣告渲染（含 0805 全域
   陣列 `2*維度`、372b+3742 型、型別碼取 372b）。For 標頭堆疊
   `[變數,起,終(,步進)]` 舊呈 `For var@-22 = i To 0 To 3`，
   改取變數名。陣列讀 operand[0]=維度數，2D 須彈兩索引；
   01cf 為 2D 陣列存入左值（舊當讀取，左值遺失）。
7. **限定控制項與引數順序**：37dd[Form] 37d2[field] =
   `Form1.field`，舊版 field 另推一格，BitBlt/Line 引數錯位；
   改 37d2 彈基底組成限定名。BitBlt/Outline Line 引數還原。
8. **slot 定名與常數表**：描述子 type 0xc8（全域陣列）漏列，
   mpdirdx/mpdirdy/mpdirCW/mpdirCCW/mpdirB 呈 `slot_`；補表。
   常數表改取首次賦值（初始化），執行期賦值不覆寫：
   mpmodetimer 由錯誤 `[90,0,0,90,20,4,10,90,5000]` 修正為
   `[90,0,0,90,90,0,10,90,5000]`。
9. **回歸量化**：11 樣本完成度/token/精確語意/slot/call/偽
   Basic 計數與修正前基準逐項完全相同（全 100.0%、失步 0，
   `work_audit/after11_rattler.json`）；`test_decoder.py` 新增
   Rattler 迴歸檢查 19 項全 PASS（rodent Else/比較方向抽查
   不回退，FPushBlock Else 本體出口改呈 Exit While，見殘餘）；
   `test_samples.py`、GUI 邏輯測試（19 項）PASS；
   `sample_output/` 以 rodent 重產。
10. **殘餘風險（未修/歧義）**：①迴圈尾緊鄰 Return 時 Exit
    While/Do 與 Exit Function/Sub 編譯目標相同不可區分
    （rodent FPushBlock 全呈 Exit While，語意等價但原始碼
    寫法未知）；使用者 GoTo 跳出迴圈與 Exit For/While 同形。
    ②冒號續句（`: Exit Sub`）未歸組進單行 If，資訊保留但
    需人工判讀；Else 本體縮排偶不齊。③Method_38（推測
    SetFocus）、kind24 Show/SetFocus（Show/Hide 不可區分）、
    `prop_`/`field_` 未定名維持。④限定名呈 `Form1.field`
    （原碼可能只寫 field）。⑤偽 Basic 100% 為公式/樣本口徑，
    不宣稱逐字原始碼還原；DECL Currency/Variant 推定同前。

## 第五輪（2026-12-27）：全 11 樣本完成度 100.0% + 繁中 GUI

研究證據：`work_v5/semantics/report.md`、`work_v5/pseudo/report.md`、
`work_v5/pseudo2/report.md`、`work_v5/newsamples/report.md`、
`work_v5/vbdial/report.md`。完成度算法與前輪一致（同權重）；
精確/家族/generic 語意分開統計。**100.0% 指已測 11 支樣本與
已定義七元件範圍內**，不宣稱所有 VB1 程式絕對 100%（見未解）。

| 樣本 | 完成度 四→五輪 | 精確語意 | 家族/generic/未知 | slot | 呼叫 | 偽 Basic | 失步 |
|---|---|---:|---|---|---|---|---:|
| rodent | 99.3→**100.0%** | 100% | 0/0/0 | 1355/1355 | 141/141 | 1097/1097 | 0 |
| Rattler | 99.9→**100.0%** | 100% | 0/0/0 | 1507/1507 | 148/148 | 1145/1145 | 0 |
| Jigsawed | 99.0→**100.0%** | 100% | 0/0/0 | 1465/1465 | 118/118 | 1266/1266 | 0 |
| Rockford | 99.6→**100.0%** | 100% | 0/0/0 | 2827/2827 | 143/143 | 3588/3588 | 0 |
| Filer | 99.4→**100.0%** | 100% | 0/0/0 | 333/333 | 29/29 | 663/663 | 0 |
| BBRRW（新） | 盲測99.9→**100.0%** | 100% | 0/0/0 | 1132/1132 | 109/109 | 2995/2995 | 0 |
| FONTER（新） | 盲測99.5→**100.0%** | 100% | 0/0/0 | 110/110 | 0/0 | 279/279 | 0 |
| GAPS（新） | 盲測99.6→**100.0%** | 100% | 0/0/0 | 1766/1766 | 82/82 | 3216/3216 | 0 |
| SOTCALC（新） | 盲測99.8→**100.0%** | 100% | 0/0/0 | 455/455 | 17/17 | 905/905 | 0 |
| VBDIAL（新） | 盲測95.0→**100.0%** | 100% | 0/0/0 | 1558/1558 | 218/218 | 2792/2792 | 0 |
| WINWIS（新） | 盲測99.9→**100.0%** | 100% | 0/0/0 | 1358/1358 | 79/79 | 1827/1827 | 0 |

新樣本 6 支來源 discmaster.textfiles.com（URL/hash 見
`work_v5/newsamples/sources.json`），NE import 皆 VBRUN100；
排除非 VB1 三支不冒充。舊 5 樣本不回歸；非 VB1 四支正確拒絕。
測試：rodent 回歸 60 項、多樣本、GUI 邏輯 19 + Xvfb UI 30 全 PASS。

攻下：未知 21 次與家族/generic 全歸零（thunk id 表解出、新增
115+約80 條精確語意、operand 修正）；偽 Basic partial 52+172 句
全還原（Select/Case Else 歸組、Do/While、GoSub/Return、End/
Randomize/Resume、Dim 陣列 type 0xc8 命名、area 通式取代投票、
控制項/屬性描述子命名、0x9A=Const 證實）；新樣本失敗案例
（GAPS Select Case Variant 239 unknown 根因、VBDIAL slot type
0x0a 與全域表 k=15 必含候選、call 218/218）。

誠實邊界：DECL 372d/3736 Currency/Variant 順序 11 樣本
（約 10.9 萬 token）零實例，維持 372d=Variant、3736=Currency
推定（信心約 65%）；約 50 條 VB 名稱為推測標明；restored 行仍有
`(? = …)` 缺運算元與 `prop_xxxx`/`field_xx` 未定名、1 句 UDT
型別名未定——100.0 為公式口徑，不冒充逐字原始碼還原。

### 繁體中文 GUI（vb1_gui.py）

`python3 vb1_gui.py [VB1程式.exe]` 開啟 tkinter/ttk 全繁中介面
（與 `vb1_decoder.py` 同目錄，純標準函式庫）：開啟 exe 自動找
同目錄 vbrun100.dll、背景解碼、總覽（完成度大字與七元件進度條）、
模組/程序樹、偽 Basic、常數表、符號表、搜尋標記、匯出三檔
（report.txt/pseudo_basic.txt/report.json）。詳細說明見
`GUI_README.md`，截圖在 `gui_screenshots/`（總覽/偽 Basic/常數表）。

---
## 第四輪（2026-12-27）：命名層通式 + 精確語意 + 結構縮排

研究證據：`work_v4/naming/report.md`、`work_v4/semantics/report.md`。
完成度算法與第三輪一致（同權重）；slot 分母因 LOAD/STORE token 集
補齊而擴大（更嚴格），精確/家族/generic 語意分開統計不灌水。

| 樣本 | 完成度 三→四輪 | 精確語意 | 家族 | generic | 未知 token | slot 命名 | 呼叫命名 | 偽 Basic | 失步 |
|---|---|---:|---:|---:|---:|---|---|---:|---:|
| rodent | 97.9→**99.3%** | 99.2% | 0.6% | 0.2% | 0 | 1355/1355 | 141/141 | 95.5% | 0 |
| Rattler | 92.6→**99.9%** | 99.4% | 0.5% | 0.1% | 0 | 1507/1507 | 148/148 | 99.2% | 0 |
| Jigsawed | 89.5→**99.0%** | 98.8% | 0.9% | 0.3% | 2 | 1465/1465 | 118/118 | 93.6% | 0 |
| Rockford | 85.7→**99.6%** | 99.2% | 0.6% | 0.1% | 12 | 2827/2827 | 143/143 | 97.4% | 0 |
| Filer | 79.9→**99.4%** | 98.4% | 1.2% | 0.2% | 7 | 333/333 | 29/29 | 95.9% | 0 |

攻下：
- **程序名通式**：全域模組 46B 程序描述子表 `record=glob[desc+15:+46]`，
  +40=程序名 symoff、+12=desc 自我參照；自動發現不硬編碼。
  修正第三輪池順序系統性錯位（如 rodent desc112 真 AppSize、
  desc250 真 Form_Load，舊 Form_Load 輪轉校正方向錯誤）。
- **slot 通式**：`slot=描述子記錄 offset-area_start`，表單
  area=u16@blob+5+9、BAS area=0、全域投票；symbase 聯合評分。
  5 樣本 slot/呼叫命名皆 100%（擴大後分母）。
- **精確語意**：家族 token 逐一 handler 反組譯新增 119 條、
  operand 修正 9 條、BOS frame 8–80 補齊。
- **偽 Basic**：If/For/Select 結構縮排、For 標頭、Exit Do/Loop、
  On Error、DoEvents、標記敘述明示渲染。

仍未解：DECL 372d/3736 Currency/Variant 順序（5 樣本零實例，
維持 372d=Variant、3736=Currency 推定標明）；殘餘家族/generic
token（多低頻 runtime，thunk id 表未全解）；Select 整體歸組/
Case Else、Do While/Until 尾條件未分；全域模組 area 公式
（投票）；控制項/屬性描述子命名；圖形/檔案敘述 id 對應推測。

---
## 第三輪萬用程度（5 支真 VB1 樣本實測，2026-12-26）

樣本來源與 hash 見 `work_v3/samples_report.md`；handler 研究見
`work_v3/handler_research.md`。非 VB1 樣本（PIPE/STONES/WORDZAP/
TUTSTOMB，原生碼）正確判定非 VBRUN100、完成度 0，不冒充。

| 樣本 | 模組 | 程序切分 | token | 精確語意 | 家族分類 | slot 命名 | 呼叫命名 | 偽 Basic | 失步 | 完成度 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| rodent | 4 | 58/58 | 6,649 | 98.1% | 1.9% | 98.6% | 141/141 | 87.1% | 0 | **97.9%** |
| Rattler | 6 | 81/81 | 6,816 | 97.2% | 2.5% | 94.3% | 74/148 | 92.5% | 0 | **92.6%** |
| Jigsawed | 6 | 85/85 | 8,581 | 92.4% | 7.3% | 63.6% | 106/118 | 85.2% | 0 | **89.5%** |
| Rockford | 8 | 213/213 | 20,762 | 78.9% | 20.5% | 40.0% | 110/143 | 84.7% | 0 | **85.7%** |
| Filer | 4 | 77/77 | 3,237 | 81.7% | 17.9% | 21.9% | 11/29 | 88.3% | 0 | **79.9%** |

結論：**核心解碼萬用**（5 支 514 程序切分 100%、失步 0、token 對齊
全對）；命名層（slot/呼叫）多模組專案仍有落差，完成度 80–98%。
完成度加權算法同第二輪；語意命名含家族分類，精確/家族已分開統計
（report.json `semantic_precise`/`semantic_family`），不灌水。

第三輪去 rodent 化：Declare 名稱表硬編碼刪除（改 a1 錨點＋公開池
順序推導）、程序名輪轉/49 程序假設刪除（錨點投票 offset＋逐模組
程序名池錨點對齊）、RCDATA id 假設刪除（模組/專案自動判定）、
單一 GLB 假設刪除（多非表單模組合併）、CORE_PROCS 刪除；
slot 平移校準、程序鏈最長鏈選擇＋b=a-8 放寬（大模組）、
handler operand 18 項修正、標籤目標公式（operand-4）整合、
Declare 型別全表（3=Single、4=Double 定案，7=Variant 推定）。

仍未解：DECL 372d/3736 Currency/Variant 順序、標籤外控制結構
縮排完整還原、slot 校準為啟發式（命中最大化，非逐名證據）、
Rockford/Filer 呼叫與 slot 命名落差、家族分類 token 精確語意。

用法與格式說明見下（第二輪內容，數字以本節為準）。

---
## 用法

```bash
python3 vb1_decoder.py <exe> [--runtime vbrun100/200/300.dll] \
                             [--vb-version auto/1/2/3] \
                             [--module N] [--proc 名稱] [--out 目錄]
python3 vb1_gui.py [VB程式.exe]  # 繁中 GUI（VB1/VB2/VB3）
python3 test_decoder.py   # rodent + 版本偵測/VB2/VB3 回歸測試
python3 test_samples.py   # VB1 11 + VB2/VB3 16 + 非 VB 4 樣本測試
python3 test_gui.py       # GUI 邏輯測試（xvfb-run 含 UI）
```

- `--runtime`：對應版 runtime 路徑；未給時依 NE import 版本自動找
  exe 同目錄的 vbrun100/200/300.dll，並驗證常駐名配對（配錯不使用）。
  handler operand 長度由模擬器推導，需要 runtime；VB1 找不到時以
  內建表解碼並明示覆蓋率降低，VB2/VB3 無 runtime 時 token 層
  未解碼、完成度歸零。
- `--module N`：VB1 為 RCDATA id，VB2/VB3 為 segment 編號。
- `--out 目錄`：寫 `report.txt`、`report.json`（完整指令清單）、
  `pseudo_basic.txt`（全部程序偽 Basic 還原）。

## VB1 格式（靜態反組譯歸納，證據見研究文件）

### NE 外殼與模組
- 16-bit NE；專案模組（.FRM/.GLB）放在 RCDATA，id1 = 專案資訊。
- 表單模組以 `23 CC` 開頭，+14 處表單名。

### 程序表頭鏈（精確切分，不靠重同步）
```
[init 表頭 8B][init code][13B 表頭][code][13B 表頭][code]…[fd]
init 表頭 = ff ff | a u16 | 00 00 | 18 00
程序表頭  = 00 | desc u16 | f3 u16 | ff u16 | a u16 | b u16 | 18 00
code 長度 = a-4，尾 4 bytes 為 ENDPROC token 對 5e13 5b13；b = a-6
```
rodent 四模組 58 程序（含 init）全對齊、fd 終止。init 表頭候選可能
出現在描述子表內，須以「走訪 fd 終止 + ENDPROC 全對齊」篩選。
程序開頭 BOS 群後 PROCENTRY（`3f82` Sub / `3f7f` Function）內嵌
參數記錄 `[n][desc][kind][nparam][參數 8B×nparam]`，n=6+8×nparam。

### 符號池與描述子
- 符號記錄 `[len][name][hash u16][flag u8]`（第一輪錯位一 byte 已修正）。
- 描述子的 symoff 相對 symbase；symbase 以評分搜尋自動發現
  （描述子樣式記錄命中符號記錄數；Form1 0x1a8a 評分 250 vs 次名 70，
  GLB 0x10e1、LEVEL 0x202）。
- 全域描述子鏈變長記錄 `[symoff][field2][words][type][value]`，
  type c9 陣列 24B、a1 函式不配置 slot；資料 slot 自 0x74 累加。
  描述子區鏡像 slot = globals_end_slot + (off - desc_area_start)。
  Form1 slot 命名率 88.0%，未命名多為無名暫存/屬性描述子。

### p-code（direct-threaded）
- token = vbrun100 interpreter segment 內 handler 位址；
  operand 長度由 handler 前綴 SI 推進模擬推導（純標準函式庫
  x86-16 指令長度解碼 + 前綴模擬，與 capstone 版對 Form1 515 個
  相異 token 判定 100% 吻合）。分支/CALL 等少數 token 以證據表修正
  （CALL `3d76` operand=[nargs,desc]、If/Branch 標籤描述子 1 word）。
- 0x3500–0x37FF 是描述字表：`mov ax,imm` 鏈，imm 低 byte=kind、
  高 byte=參數，位址本身編碼資訊。BOS frame 0/4/16/20/32/36/48/52、
  冒號分隔 `365e`、DECL 型別（373f Integer、373c String、3730 Long、
  3733 Single、3739 Double）、Const `3747/374a`、Dim `3728/372b`、
  Declare `3721`。
- 呼叫 desc 步距 46 網格；程序名由 GLB 公開符號順序 + a1 描述子
  交叉驗證；Declare 14 條結構化還原（推進量 total+4，參數名由
  GLB 符號池還原，型別碼 0=Any/1=Integer/2=Long/5=Currency/
  6=String/8=ctl）。

### 常數表（描述子命名，完整索引，未賦值為預設 0）
mpitime=[2000,1000,500,275,180]、mplvlmin=[5,4,5,2,3,4]、
mplvlck=[3,3,6,2,4,4]、mplvldk=[3,3,4,2,3,3]、
mplvlpery=[100,90,87,100,50,50]、mpkeydir/mpkeydir2/mpdirdx/mpdirdy、
mptypech=[16,17]、mpmodetime（mode 索引，含未賦值 0）全還原，
與使用者 GitHub 版參數逐項吻合（對照非證據，值來自 p-code 賦值敘述）。

### 偽 Basic
BOS/冒號切敘述、堆疊模擬運算式、store 定左值、CALL 查 desc 網格、
If/For/Branch 識別。核心程序（AppInit、LevelDraw、GuyMove、
BadMoveKat、t_timer、ModeSet 等）可讀還原；還原不了逐行標 token。

## 稽核修正紀錄（以《老鼠復仇記》為檢驗案例）

第一批（推磚到底，2026-12-27）：Else 本體漏標（FPushBlock 其他
ch 的 Exit Do 被誤讀為落到 Wend）、Integer 比較方向全錯
（2d37/2d34 `=`、2d4a `<>`、2d5d `<=`、2d70 `>=`、2d83 `>`、
2d96 `<`）、349d Variant `=`、3008 Double `>`、2f4c `^`。

第二批（時鐘座標，2026-12-27）：限定屬性 operand 是屬性名
symoff（left/top/width/height/cxChar…），舊版輸出 prop_xxxx
使 AppSize 置中公式不可讀，已用 symmap 解析；Sin/Cos
（2f59/2f65 fsin/fcos）誤列 IDENTITY；Variant 運算誤列
IDENTITY——3408 `-`、33fe `*`、343f `+`（含串接）、34e9 `>`、
3526 取負、2d14 Long 整除 `\\`（thunk inline02h，信心高），
142b/1485/1571 是型別標記非值 1/2/3，1513/151b/1523 為
Variant 轉 Integer/Long/Double，1436/144a 為轉換非運算；
單行 If 本體（同 BOS 敘述 IF_FALSE 之後）舊版遺失；
38e5/3935 控制項陣列渲染；圖形座標 token 矩陣
（1b6b/1b82/1b96/1ba2/1bb2/1bd3 絕對/Step）與 Line Step、
TextHeight/TextWidth 渲染。修正後偽 Basic 可讀出
`pixTime.left = ((scalewidth - pixTime.width) \\ 2)` 等原版
座標公式，rodent prop_ 歸零。兩批修正後 11 樣本回歸
完成度/token/slot/call/偽 Basic 計數皆與修正前逐項相同
（全 100.0%、失步 0），test_decoder 含對應迴歸檢查。
殘餘：偽 Basic `(?` 缺運算元（rodent 3 行）、field_ 未定名，
判讀邊界條件仍須對照 token 層分支目標。

## 未解清單（卡點與已嘗試方法）

1. **標籤描述子 → 跳躍目標**：If/For/Branch operand 為標籤描述子，
   對應 p-code 位置的記錄格式未解（已試描述子區 8B 記錄比對、
   operand 值域分析；值為偶數遞增、重複出現）。影響偽 Basic
   控制結構縮排還原，不影響 token 解碼。
2. **DECL Currency/Variant 入口順序**（372d/3736，rodent 無實例）；
   Declare 型別碼 3/4 Single/Double 順序同理。
3. **BOS frame 逐敘述對應**（暫存框假設合理、未逐一證明）；
   3753 EXPR_MARK、366b、35c7 確切語意。
4. **Function Declare 運算式呼叫序列**（411d…3d49）描述子傳遞；
   呼叫目標本身已由 desc 網格還原，此為序列細節。
5. **表頭 f3/ff 欄位、desc 模組基底配置、符號 hash/flag** 語意；
   LEVEL 程序名僅 desc3064=Text1_KeyPress 有參數證據，其餘未猜。
6. **LEVEL/GLB 區域 slot 命名**：描述子表位置通式未解
   （Form1 公式為實測 + 自動發現，LEVEL slot 0x34/0x94 未命名）。

## 如何擴充

- token 語意：`TOKEN_SEMANTICS` dict 加 token → (助記符, 說明)；
  operand 長度由模擬器自動推導，分支類 token 加 `OPLEN_OVERRIDE`。
- 新 handler 歸納：靜態反組譯 vbrun100 segment 2 對應位址，
  看 SI 推進與堆疊行為（研究文件有方法與證據格式）。
