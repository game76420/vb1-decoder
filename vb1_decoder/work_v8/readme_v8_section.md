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
