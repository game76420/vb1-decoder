# VB 解碼器第三十三輪 B 路報告（完整簽名／Declare）

日期：2026-12-30。接手前一棒中斷成果，未改主程式
`vb1_decoder.py`／GUI／README；副本在本目錄
`vb1_decoder.py`，patch 為 `patch_decoder.diff`
（126 行，a/vb1_decoder.py→b/vb1_decoder.py，已驗證套用到
主程式副本與修後副本 byte-for-byte 一致）。
樣本／runtime／第三方 DLL 只靜態分析（objdump 反組譯），
絕不執行；未打包、未上傳。

- 基底（主程式）SHA-256
  `0361dcad0a7d2b319f433ccf8022a142bf2b98531a26d808ba37185583a4d16e`
- 修後副本 SHA-256
  `4472ebcf6caa13462bef7993969c5d24c5e8ae9f183d79de6d4ef6ded30a96c8`
  （quant_after2.json meta 為
  `7dc708f8…c91bc02e`，與最終副本僅差兩處註解文字
  26→31 張更正，功能碼相同；test_decoder 以最終副本
  重跑仍 254 PASS）
- patch SHA-256
  `1645158a71ea4b78bee2fdb7ff2af565d037d68edad1a16db65b7847af917278`

本輪兩主題：(1) 前一棒的 VB2/VB3 表單定義第 4 byte
0x00/0x80 兩型皆收（三處 magic 判斷）；(2) Declare 剩
13 支以第三方 DLL 本體靜態反組譯證據新增 F 轉移層
（推定，與證實分開計）。

## 數字前後（同口徑 quant_b.py）

簽名 sig34（main31+v22blind21 的 VB2/VB3，34 支；
quant_before.json／quant_after.json＝僅 magic 修正／
quant_after2.json＝magic+F 層，sig 數字兩者相同）：

| 項目 | 修前 | 修後 |
|---|---|---|
| statements／restored／desyncs | 76,983／76,470／0 | 不變 |
| sig_procs | 4,228 | 不變 |
| 完整簽名證實 | 3,846（90.96%） | **4,001（94.63%，+155）** |
| 未完整（證實口徑） | 382 | 227（新出現 0，以 sample+seg+desc 身分比對） |
| 推定 v27／v29 呼叫端／v30 事件形狀／v32 合併 | 26／29／31／114 | 25／28／16／99（多已轉證實，非退步） |
| 任一推定層去重 | 120 | 104 |
| 證實＋任一推定 | 3,966（93.80%） | **4,105（97.09%）** |

Declare declare99（plan147 VB2/VB3，99 支，pool 1,494）：

| 項目 | 修前 | magic 後 | +F 層後 |
|---|---|---|---|
| 型別證實 | 692（46.32%；strict 417、zeroarg 77） | 不變 | 不變 |
| 轉移推定 | 789（A125/B67/C81/D487/E29） | 不變 | **800（+F11）** |
| 證實或轉移 | 1,481（99.13%） | 不變 | **1,492（99.87%）** |
| 剩餘未完整 | 13 | 13 | **2**（MhPeekByte/MhPokeByte） |
| nargs 推定 | 80 | 80 | 81（Find 由 F 層推定 3） |
| Alias 推定／引數名推定 | 43／442 | 不變 | 不變 |
| 呼叫點 unique/multi/none | 3,687／26／13 | 不變 | 不變 |

逐支比對（quant 聯集 99 支，修前→修後）：restored／
sig_full_proven／forms／controls／events／declare 證實
逐支無退步，desyncs 逐支不增（全 0），errors []。
F 層只改變 declare transfer 相關 totals（6 支樣本
typed_complete_transfer 增加、1 支 nargs 推定），
其餘 totals 不變。

test_decoder：複製根目錄 test_decoder.py 為本目錄
`test_decoder.py`（僅改樣本路徑指向主目錄，import 本目錄
副本解碼器；與原檔 diff 3 處路徑），修後執行
**254 PASS、0 FAIL、ALL PASS**（test_decoder.log）。

## 主題一：表單 magic 第 4 byte 0x80 型漏收

證據：

- 第二十四輪 D 已實測散裝二進位 .FRM 有 `ffcc2b80` 型
  （VB2 二進位 FRM 22 支中 4 支，detect_binary_frm 已收
  0x00/0x80），但 exe 內 RCDATA 表單定義三處判斷仍只收
  0x00：`_vb23_parse_forms`、事件參照綁定、表單詳情
  控制項記錄解析。
- 本輪複核普查（magic_probe.py／.log，只 NE 解析）：
  declare99 語料 RCDATA 表單定義第 4 byte 分布
  VB2 0x00 型 477／0x80 型 32，VB3 0x00 型 415／
  0x80 型 27，無其他值；0x80 型共 59 張、11 支樣本。
  sig34 子集 0x80 型 31 張（VB2 26：FootBall10 10＋
  GroceryManager202 16；VB3 5：CardsMore25）。
  註：交接稱「sig34 語料 26 張」，實測 26 為其中 VB2
  部分，含 VB3 共 31 張，本報告以實測為準。
- 修前 forms_probe.log（前一棒，magic 修正前）可見
  GroceryManager202 只解析 2 張表單、多數模組事件
  綁定 0；修後 18 張。

修正：三處 `blob[:4] == magic(…\x00)` 改為前 3 byte
相同且第 4 byte ∈ {0x00, 0x80}，不收其他值。

效果（quant 聯集 99 支合計）：forms 892→951（+59，
與 0x80 型普查數恰合）、controls_total
18,046→19,236、control_records 17,817→19,386、
events_total 9,987→11,140（+1,153）、events_named
9,963→11,115、slot_true_named 2,325→2,797。
受影響 11 支（forms／sig_full_proven 修前→修後）：
GroceryManager202 2→18／324→404、CardsMore25
3→8／151→216、FootBall10 5→15／254→264（以上 3 支
在 sig34 內，證實 +80/+65/+10=155）、WindowsMailManager
27→31／387→446、Infothek 7→13／227→263、TurboThought
10→12／177→197、MapDraw 3→6／91→108、AsciiConvert
3→10／83→93、StockQuest 4→6／35→45、WordsearchMania
24→25／253→259、BubbleChart 3→6／48→52（後 8 支在
declare99 內、sig34 外，證實另 +162，不計入 sig34
百分比）。statements／restored／desync 不變：此修正
只補表單／控制項／事件綁定與由此證實的事件簽名，
不改 p-code 解碼。

## 主題二：Declare 剩 13 支與 F 層

做法：新增轉移來源層 F＝「第三方 DLL 本體靜態反組譯
證據（lret/bp 存取，推定）」。證據彙整
dll_probe2.py／.log（前一棒 dll_probe.log 為 320–400B
片段，本輪擴至函數本體並彙整 lret imm 與 [bp+disp]
存取）：lret imm 定 frame 清理量（寬度和證實級），
bp 存取寬度／les·lds far 指標載入定引數形，型別命名
仍屬推定，計入 transfer 推定層，證實口徑
（typed 692／46.32%）不動。守衛沿用既有機制
（nargs／frame 寬度和／本樣本部分型別與字串位置
不衝突）；totals 新增 declare_transfer_f 分列；
多 nargs 候選優先序尾加 F，不改既有條目行為。

入表 11 條（規格／DLL 證據）：

| 函數 | F 層規格（推定） | 證據 |
|---|---|---|
| PrintEnv.PrinterDialog | (ByVal Integer) As Integer | lret2，單 word 引數 |
| QPRO200.EnumWins | (ByVal Integer, ByRef Integer) As Integer | lret6，[bp+0xa] word 旗標，[bp+6] far 指標寫 word（hwnd 陣列首元素）；呼叫點 EnumWins(2/3, 陣列(0/1)) |
| QPRO200.SortT | (I,I,Any,I,I,I) Sub | 與 SortT2 同體僅 dx 旗標別，lret14 寬 [2,2,4,2,2,2] arg3 far 指標 |
| QPRO200.SortT2 | (I,I,Any,I,I,I) Sub | 同上，且與本樣本呼叫點寬度證據一致 |
| QPRO200.Find | (Any, ByVal String, ByVal String) | lret12 三 far 指標；arg2/arg3 首 word 為 HLSTR 長度，arg1 far 指標型別未定作 Any；nargs 由此推定 3 |
| JQWK.Jlongtoqwk | (ByRef Long, ByRef Integer×4) Sub | lret20 五 far 指標，arg1 讀 dword，arg2–5 寫 word |
| JQWK.JQWKToLong | (ByRef Integer×4) As Long | lret16 四 far 指標讀 byte |
| CHESS.Test | (ByVal Integer) As Integer | lret2，word 引數自加倍回傳 |
| CHESS.TestString | (ByVal String) As Long | lret4 far 指標，字串複製至靜態緩衝回 far 指標 |
| NEDCALC.Stab_NED | (ByVal String, Any, Any, Any) As Integer | lret16 四 far 指標，arg1 呼叫點字串實參，其餘陣列位址 |
| NEDCALC.Train_NED | (ByVal String, Any×4) As Integer | lret20 五 far 指標，同上 |

定向驗證 declare_f_check.log：7 支受影響樣本 11 支
函數皆 transfer=True、source=F、typed（證實）仍
False；簽名渲染仍優先本樣本證據（如 EnumWins arg2
簽名列 Any、transfer 列 Integer），不冒充證實。

未入表 2 支：ViaPrint 的 MhPeekByte（As Integer）／
MhPokeByte（Sub），Lib `c:\test\mhelp.vbx`，nargs
未知、呼叫點 0、語料內無 mhelp.vbx 本體可反組譯。
外部知識（MicroHelp Muscle 慣例疑似 Segment/Offset
Integer 引數）未經公開宣告檔或本體證據驗證，
明標為未驗證推測，不入表、不計分，維持未解。
Alias：VB2/VB3 格式未存 Alias 之既有證實結論不變，
F 層不提供 Alias／引數名，alias_inferred 43 不變。

## 中斷事故處理

前一棒 quant_magic.log 72MB（1,236,756 行）已查明
並刪除：quant_b.py 以不存在／非 .py 路徑啟動時，
multiprocessing Pool initializer 載入失敗
（spec.loader 為 None）且 worker 無限重生
（編號至 77299）灌爆 log。本輪 quant_b.py 加守衛：
主程序先驗證 decoder 路徑為 .py 檔並預載入一次，
失敗即停不進 Pool；load() 對 spec/loader 為 None
明確報錯。重跑量化只重導向摘要 log（<1KB）。

## 未解／誠實邊界

- sig34 未完整 227 支：kind/nparam 已證實者多，
  types_proven 全未過（135 支 nparam 證實、54 支
  tile），集中 GroceryManager202 45、Measures11 44、
  GradeBook302 41、Spades27 31 等；本輪未攻，
  census_v33.json／gt_slots.json 為前一棒普查材料
  留存供後續。
- Declare 證實口徑仍 46.32%：F 層 11 支與其餘轉移
  皆推定；Find arg1、NEDCALC 陣列引數作 Any 是
  型別未定之誠實標示，非證實型別。MhPeekByte／
  MhPokeByte 剩 2 支未解（見上）。
- 本輪量化口徑為 sig34＋declare99 聯集 99 支
  （quant_b.py），未跑全 353 支語料量化；逐支無
  退步結論僅及此 99 支。整合時建議以全語料 quant
  複核（尤其 0x80 表單在 declare99 外樣本的增益）。
- GUI 未改：F 層來源標籤在解碼器 evidence 文字中
  已可見，GUI 若有來源層列舉需整合時同步。
