# VB 解碼器第二十三輪 B 路：VB2/VB3 事件處理器簽名還原＋事件名推升

日期：2026-12-29。工作目錄 `work_v23/b_event/`，只改副本
`vb1_decoder.py`（patch：`vb_decoder_v23_b.patch`），根目錄本體未動。
樣本/runtime/VBX 只靜態分析、未執行；競品只學公開宣稱功能面，
未拆核心。推定明標，證實才計入證實率。

## 0. 結論先行

舊版事件模型根本錯誤：串流中的 `ff<n>` 不是事件索引，而是
**事件總數**，其後跟著 n 個處理器描述子指標陣列（序號＝
eventmap index，0＝無處理器）。舊掃描只抓到陣列第一筆
（多半是 Click），其餘事件（KeyPress/MouseDown/Form_Load…）
全漏，圖片資料中的 ff 位元組又造成假事件（PictureBox
event_ffff 261 例等）。本輪以 runtime/VBX 事件表 + 尾段陣列
解析取代掃描，事件名與事件參數型別由推定升級證實；程序
簽名 kind/回傳型別/參數數由 seg3 描述子 w6/w7 還原。

量化（主31+盲測21，VB2/VB3 34 支）：事件綁定 1,861→2,408、事件名證實率 76.0%→99.9%（未解僅 VBX:Rotext 3 例）；簽名 kind 證實 97.9%、參數數 97.4%、參數型別全證實 80.6%、完整簽名證實 80.3%（Function 148 支含回傳型別）；restored 與 v22 逐數相同、desync 0，不退步。

## 1. 證據

### 1.1 Runtime 類別 eventmap（VBRUN200/300 靜態解析）

第十五輪 C 已定案類別 header `[16xx][類別名][winclass]
[propmap][eventmap]` 與 propmap；本輪解析 eventmap：
u16 陣列、0 結尾，正值＝事件描述子指標
`[name_ptr][nparam][param_bytes][param_types_ptr]…`（14B），
負值＝共通事件代碼。共通表指標陣列（VB2 seg95 @0x44a、
VB3 seg100 @0x4c0）定案：-1 Click、-2 DblClick、-3 DragDrop、
-4 DragOver、-5 GotFocus、-6 KeyDown、-7 KeyPress、-8 KeyUp、
-9 LostFocus、-10 MouseDown、-11 MouseMove、-12 MouseUp、
-13 LinkError、-14 LinkOpen、-15 LinkClose、-16 LinkNotify、
-17 Change。

參數型別碼與既有 ARG_TYPES 一致，逐事件驗證：
KeyPress [1]=Integer、KeyDown/KeyUp [1,1]、Mouse* [1,1,3,3]
（Integer,Integer,Single,Single）、DragDrop [8,3,3]
（Object,Single,Single）、DragOver [8,3,3,1]、
LinkExecute [6,1]（String,Integer）、Unload [1]、
QueryUnload [1,1]、Data Error/Validate [1,1]。
param_bytes 恆 = 2×nparam（每參數一 2-byte 槽）。

逐類事件清單（VB2/VB3 差異：CheckBox/CommandButton 8→11、
OptionButton 9→12、TextBox 12→17、Frame 2→7，VB3 新增
Mouse*/Click/DblClick；Data 僅 VB3）全表嵌入解碼器
`_VB23_STD_EVENTS`。MDIForm header 未定位（語料無實例），未解。

### 1.2 VBX MODEL pevents

MODEL `[defname][classname][parent][pprops][pevents]`，
pevents 與 runtime eventmap 同形（負值共通代碼、正值
EVENTINFO `[name][nparam][bytes][types]`）。全語料 VBX
靜態抽取 90+ 類別嵌入 `_VB23_VBX_EVENTS`，含自訂簽名：
SSCheck/SSOption/SSRibbon `Click(Value As Integer)`、
Grid RowColChange/SelChange、ctCHECK ChangeValue、
MMControl 40 事件、MhTimer Timer、ToolButton 7 事件等。
同類別 VB2/VB3 版以尾段 count 選變體（SSCommand 8/11 等）。

### 1.3 事件尾段格式（更正舊模型）

控制項串流尾：`ff<count>` + count×u16（處理器 desc_off+1，
0＝無處理器），或 `ff00`（無事件）。count 逐類與 eventmap
長度吻合（CommandButton VB2 8/VB3 11、TextBox 12/17、
Image 7、Label/ListBox/DirListBox 12、FileListBox 14、
Menu/Timer 1、SSCommand 8/11、ctCHECK 13…）。
表單本體同理：head 尾 `ff17`+23 筆或 `ff00`，舊版完全漏掉
Form_Load 等表單事件。實例：BallClim 舊 4 事件 →
新 7（+Form_Load、List1_GotFocus、Picture1_KeyPress）；
Hangem ltrinput 尾段 index5＝KeyPress；Noisy Panel3D1
index4＝MouseDown、vpoker Form MouseDown/MouseUp/Paint。
控制項陣列同 index 多記錄共用處理器，去重綁定並標
is_array（簽名首參數 Index As Integer）。

### 1.4 程序簽名欄位（seg3 描述子，未用欄位盤點）

既有解析已存 28 words 但只用 w11/w12/w13/w18/w20。
本輪定案/啟用：
- **w6 低 byte：1＝Sub、2＝Function**；Function 高 byte＝
  回傳型別碼（ARG_TYPES：1 Integer、2 Long、3 Single、
  4 Double、5 Currency、6 String、7 Variant）。
  證據：外部 Declare 記錄同欄位 handler 已證實
  （work_v7/calls：byte+0x0C/+0x0D 回傳型別）；全語料
  w6 低 byte=2 的程序從不為真事件處理器（7 例全為舊掃描
  假命中 ff00/ff6c/fff0/ffff）；w6=0x801 為 Sub 變體
  （289 例真 Click/Timer 處理器），高 byte 8 語意未解，
  不作回傳型別。
- **w7 高 byte＝參數總位元組**（低 byte 恆 0x34）：
  事件處理器逐類吻合事件描述子 param_bytes（Click 0、
  KeyPress 2、DragDrop 6、Mouse 8）；呼叫點 operand0
  nargs 交叉驗證見 §4。
- w3/w5 小整數、w9 heap offset、w25 計數：語意未定案，
  不用於簽名（非事件參數型別/ByVal-ByRef 因此未解，
  Variant 推定明標）。

## 2. 實作

- `_VB23_STD_EVENTS` / `_VB23_VBX_EVENTS` 事件表、
  `_VB23_EVENT_PARAM_TYPES` 型別碼、
  `_vb23_event_list(version, cls, count)`、
  `_vb23_tail_entries(stream)` 尾段解析取代 ff 掃描；
  表單 ff17 尾段；陣列去重 + is_array。
- 事件 dict 新增 `event_index`、`param_types`、`is_form`、
  `is_array`；`event_name_source` 改證實標示；未對照類別
  明標 `event_idx<n>` 未解。
- 程序命名：控制項真名_事件名（證實）、表單 `Form_<事件>`
  （VB 慣例推定明標）、選單真名_Click。
- `_vb23_signature(words, event, call_nargs)`：kind/回傳/
  參數數證實分級；事件參數型別證實（標準參數名/ByVal-ByRef
  慣例推定明標）；非事件參數型別 Variant 推定。
  偽 Basic 標頭改 `Sub/Function 名(參數 As 型別) As 回傳`
  + `End Sub/Function`，專案匯出直接沿用（不再生成包裝）。
- totals 新增 `events_named`、`sig_*` 統計；報告行更新。

## 3. 已知邊界

- 非事件程序參數型別、ByVal/ByRef、Public/Private、
  Optional/ParamArray：未解（型別 Variant 推定明標，
  不計證實）。參數名 arg1… 生成名。
- 事件參數名（KeyAscii/Button/X/Y…）與 ByVal/ByRef 為
  VB 標準慣例推定；型別碼本身描述子證實。
- MDIForm 事件表未定位；未知 VBX 類別事件明標 event_idx。
- 程序原名仍不在 exe（事件處理器名為真名+事件名組成，
  拼法推定）；競品「事件真名+簽名全對」宣稱中，事件名/
  型別/kind/回傳/參數數本輪證實級，參數名/非事件型別
  仍有差距，不宣稱全對。

## 4. 量化（主31+盲測21，quant_b.py，2026-12-29）

共享 CPU 下全 147 兩版對跑逾時，改以任務下限組
（主31+盲測21＝52 支，含 VB2/VB3 34 支）新版實測，
舊版數字取同組 census1（舊掃描）與 v22 quant。
分母變化須拆解：舊分母漏計非首筆事件、且含圖片 ff
假事件，新分母為真綁定數，兩者不可直接當同口徑百分比，
故並列綁定數與命名數。

| 組 | 舊綁定 | 舊命名 | 新綁定 | 新命名證實 |
|---|---|---|---|---|
| 主31 VB2/VB3（20支） | 682 | 396（58.1%） | 854 | 854（100%） |
| 盲測 VB2/VB3（14支） | 1,179 | 1,018（86.3%） | 1,554 | 1,551（99.8%） |
| 合計 VB2/VB3（34支） | 1,861 | 1,414（76.0%） | 2,408 | 2,405（99.9%） |

全126 舊口徑（任務基準）5,569 綁定、命名 3,348（60.1%）、
event_ff 未命名 2,221——其中多數是舊模型誤讀
（ff 值＝事件總數：SSCommand ff11/ff8、Image ff7、
TextBox ff17/ff12 等）與假事件（PictureBox fff0/ffff），
非真未命名。新未解僅 VBX:Rotext event_idx2/3/4 共 3 例
（該 VBX 未在語料取得 MODEL 表）。

新事件分布（34支）：Click 1,536、Load 197、KeyPress 114、
GotFocus 81、KeyDown 63、Unload 51、MouseDown 49、
Change 49、Timer 43、Paint 35、MouseUp/LostFocus 34、
DragDrop 33、Activate 27 等——Load/KeyPress/Mouse* 等
多為舊版全漏的非首筆事件。

簽名還原率（VB2/VB3 程序 4,228 支）：
- kind（Sub/Function）證實 4,139（97.9%）：Sub 3,991、
  Function 148（含回傳型別碼證實者計入完整簽名）。
- 參數數證實 4,120（97.4%）；呼叫點 nargs 交叉驗證
  944/947（99.7%）與 w7 參數位元組吻合。
- 參數型別全證實 3,409（80.6%）：事件處理器（型別表）
  + 零參數程序；其餘為非事件有參數程序，Variant 推定。
- 完整簽名證實（kind+參數數+型別+回傳）3,397（80.3%）。
- 未證實主因：無描述子程序（kind 未解 89）、w7 奇數/
  缺失（參數數未解 108）、非事件參數型別未解。

回歸（restored，desync 0）：
- 主31：42,068/46,538（90.39%），與 v22 逐數相同。
- 盲測21：51,747/57,236（90.41%），與 v22 逐數相同。
- 偽 Basic 標頭/End 行不計敘述，restored 口徑不變。

測試注意：test_decoder.py BallClim `events_total==4`
為舊漏計口徑，新版正確值 7，整合時須更新該斷言
（Command1/2/3_Click、Timer1_Timer、Form_Load、
List1_GotFocus、Picture1_KeyPress）。
專案匯出實測 BallClim：FRM 內含簽名標頭與 End Sub，
不再生成包裝 Sub。

## 5. 檔案

- `vb1_decoder.py` 副本（根目錄本體未改）、
  `vb_decoder_v23_b.patch`（diff -u 對原版，+459 行級）。
- 證據腳本：`probe_eventmap.py`/`eventmap_raw.json`、
  `probe_common.py`、`probe_vbx_events.py`/`vbx_events.json`、
  `probe_tail.py`、`census1.py`/`census1.json`、
  `gen_tables.py`、`apply_b.py`/`apply_b2.py`/`apply_b3.py`、
  `quant_b.py`/`quant_b.json`/`quant_b.log`。
- 未解：非事件參數型別/ByVal-ByRef、參數名、Public/Private、
  w6=0x801 高 byte、MDIForm 事件表、VBX:Rotext 事件表。

