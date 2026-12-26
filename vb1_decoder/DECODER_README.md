# VB1.0 萬用解碼器（Python 版，第五輪）

Visual Basic 1.0（VBRUN100）p-code 靜態解碼器／反編譯器，純 Python
標準函式庫，不依賴 pip 套件。**只做靜態分析，絕不執行原版 exe/dll。**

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
python3 vb1_decoder.py <exe> [--runtime vbrun100.dll] \
                             [--module N] [--proc 名稱] [--out 目錄]
python3 test_decoder.py   # rodent 回歸測試（60 項）
python3 test_samples.py   # 多樣本通用性測試（樣本在 work_v3/samples/ 時）
```

- `--runtime`：vbrun100.dll 路徑；未給時自動找 exe 同目錄的
  vbrun100.dll。handler operand 長度由模擬器推導，需要 runtime；
  找不到時以內建表解碼並在報告明示覆蓋率降低。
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
