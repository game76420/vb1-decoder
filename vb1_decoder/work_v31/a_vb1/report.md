# 第三十一輪 A 路（VB1 解讀率 + call_indirect）報告

基線：v30 `work_v31/backup_v30_decoder.py` SHA-256
`99d49e215f80863621793355961880dea3aa9dd8200f6bd7178445e1d0d227fa`
（與根目錄 `vb1_decoder.py` 相同，交付前已核對根目錄未動）。
本路只在 `work_v31/a_vb1/` 修改副本 `pkg_after_decoder.py`
（SHA-256 `4c4fc7edd9f623a215ef64b75f8c18a45df02aef3c0ff555de972236334b11ac`）。
樣本／runtime／VBX 只靜態分析，未執行、未打包、未上傳。
推定明標分開計，不灌分。

## 1. 結論先講

- **call_indirect_unresolved 956 → 102（−854）**，全 311 支
  restored **502,869/532,310＝94.47% → 503,700/532,310＝94.63%**
  （+831，分母不變，desync 0→0，逐支退步 0 支）。
- **VB1 80.36% 差距組成首次量化定案**：缺口 25,306 句 =
  comment_only **25,055**（編譯器標記敘述：PROCENTRY／epilogue／
  End If kind35／ENDPROC／Declare 記錄等）+ partial **251**。
  即 VB1 可執行敘述寬鬆口徑 103,550/(128,856−25,055)＝
  **99.76%**；80.36% 是分母含標記敘述、分子註解不計的口徑差，
  非解讀能力差。本輪不改分母口徑（避免灌水嫌疑），只補
  reason 統計使組成可見，並修陣列家族正確性（strict 提升，
  寬鬆 restored 不變，見 §3）。

## 2. call_indirect 三根因（皆證實）

### 2.1 CALL_PROC_C 入口鏈變體 token 從未進模板投票（最大宗）
CALL_PROC_C 有多入口：VB2 `0x55C0`（本體）+ `0x55B1/0x55B4/0x55BA`，
VB3 `0x62A7` + `0x6298/0x629B/0x62A1`（ax=xx0E 入口收斂同一本體，
operand 同為 [nargs,slot]，handler 證據見 token 表註解）。
舊版 `_vb23_id2_indirect_map` 只掃主 token，變體 slot 從未進
id2 模板投票，渲染端卻以 mnemonic 判定間接呼叫，故變體呼叫
恆 unresolved。例：InvestorsToolkit 未解 149 全為 VB3 `0x6298`、
DISKERS 101 全為變體、davedude 34 全為 VB2 `0x55BA`。
修：新增 `VB23_INDIRECT_CALL_TOKENS` 全入口集合，map 投票、
Declare 呼叫追蹤、ext 呼叫收集、呼叫計數、`VB2/VB3_CALL_TOKENS`
一致改用全入口。模板初值對到已知描述子 + proc w7 nargs 驗證
維持不變，命中仍為證實級。

### 2.2 模組鏈 w29=4352 型被誤斷
鏈驗證舊版要求 w29=256；實際有 4352 型（FontMonster md39416、
WindowsMailManager md15768、circular md2104），其 w13 與對應
seg 程序數恰合、w15 續鏈完整。舊版在此斷鏈，後續模組全無
模板對應（FontMonster seg16-18、WindowsMailManager seg21-37、
circular seg6-8 未解主因）。修：w29 認 {256, 4352}。

### 2.3 模組鏈首非固定 72
鏈首由全域描述子（seg3+136）w15 指向，多數 72；
WallpaperManager 為 760（760→3008→72→3520→4424，
w13 32/3/12/0/2 與 seg4-7 程序數 32/3/12/2 恰對應）。
舊版固定 72 使該支模組對應全錯位（未解 29）。
修：鏈首讀全域描述子 w15（驗證 w0=22、範圍內），fallback 72。

三修後定向驗證：InvestorsToolkit／DISKERS／davedude／
FontMonster／WallpaperManager／WindowsMailManager／circular
間接呼叫全數 resolved。

## 3. VB1 陣列元素 load/store 全家族（證實，正確性修正）
VBRUN100 handler 靜態掃描（<0x1000 區）：入口 `mov ax,0x0E`
（load）共 39、`mov ax,0x0F`（store）共 30，後收斂 lods2 或
inc2+lods 本體，operand=[維度,描述子]。舊渲染／模擬清單僅
子集（load 13、store 11），缺漏入口（如 `0x015C`、`0x059B`）
被當 DESC_ACCESS 無堆疊效果：InContact InitFields 67 句誤呈
裸字面 `0`，實為 `arr(0) = Len(...)` 類陣列存入（handler
`0x015C: mov ax,0xF; inc si×2; lods slot; pop index; 邊界檢查;
pop value 存入`）。
修：`VB1_ARRAY_LOAD_TOKENS`／`VB1_ARRAY_STORE_TOKENS`
（入口+本體兩形）全家族入模擬與渲染，`token_semantics`
命名 LOAD/STORE_ARRAY_ELEM。堆疊不足時新 token 保留舊
fallback（不提前回傳、不產 `?`），防退步。
效果：InContact 寬鬆 restored 不變 3,715/5,092，strict
3,194→3,260（+66，bare_literal 67 消失）；全語料 VB1
寬鬆 restored 不變（見 §4），屬正確性／strict 提升，不宣稱
寬鬆增益。

另補 VB1 `reason_comment_only`／`reason_partial_unrestored`
統計（與 VB2/VB3 reason_ 口徑對齊；舊版 VB1 reasons 全空）。
不改 restored／分母口徑。量化 reasons 中 comment_only
62→25,116、partial_unrestored 0→251 為新增可見性，非退步。

## 4. 量化（同口徑 plan311，quant_v30.py 重用）
修前：`quant_before.json`（= work_v30/quant_v30.json，
decoder SHA 與 backup 相同）。修後：`quant_after.json`
（pkg_after SHA 見上）。desync 全 0、errors []。

| 組 | 修前 | 修後 |
|---|---|---|
| 全 311 | 502,869/532,310＝94.47% | **503,700/532,310＝94.63%**（+831） |
| VB1 103 | 103,550/128,856＝80.36% | 103,550/128,856＝**80.36%**（+0；組成見 §1） |
| VB2 102 | 195,533/197,687＝98.91% | **195,753/197,687＝99.02%**（+220） |
| VB3 106 | 203,786/205,767＝99.04% | **204,397/205,767＝99.33%**（+611） |
| main31 VB2 | 6,814/6,836＝99.68% | **6,819/6,836＝99.75%**（+5） |
| main31 VB3 | 19,834/19,852＝99.91% | 19,834/19,852＝99.91%（+0） |

reason 變化：call_indirect_unresolved **956→102**
（VB2 250→27、VB3 706→75）；小幅上升誠實列：
expr_operand_lost 688→691、spurious_literal 190→193、
bare_array_fragment 71→72（reason 轉移，逐支 restored 無退步）。
逐支對照（311 支同名同路徑）：上升 50 支、下降 **0** 支、
不變 261 支。前列增益：InvestorsToolkit +148、DISKERS +96、
HoundsJackals +58、VbIconBrowser +51、FontMonster +35、
davedude +34、WallpaperManager +29、WindowsMailManager +28、
HebrewCalendar +24、Tyahoo +23、WordsearchMania +22、
QDialer +22、PGTW +22、CRIBBAGE +20。

## 5. 測試
`test_v31.py`（test_decoder.py 副本，import 改指
pkg_after_decoder、路徑調整）在修後副本跑：
**253 PASS / 1 FAIL**（test_result.log）。
唯一 FAIL「VB3 陣列家族非呼叫分母」：測試預期
`VB3_CALL_TOKENS == {0x62DD,0x62E0,0x62A7}`，本輪已擴為
含間接變體入口的 6 token 集合，整合時更新該預期
（建議改驗集合含直呼叫+間接全入口且與陣列家族不交），
非功能退步。Accordion calls_indirect=29 等其餘期望全過。

## 6. 整合注意
- patch 相對 `work_v31/backup_v30_decoder.py`，252 行 diff，
  觸及：token_semantics、VB1 陣列家族集合與模擬／渲染、
  VB1 reason 統計、VB2/VB3_CALL_TOKENS、
  VB23_INDIRECT_CALL_TOKENS 與 map／Declare 追蹤／計數呼叫端、
  模組鏈首與 w29 驗證。與其他路同位置插入時注意
  `VB23_INDIRECT_CALL_TOKEN` 定義行後新增集合。
- Declare 型別證據收集因變體呼叫入列可能增加（B 路量化
  整合後重跑確認，本路未量化簽名／Declare）。
- VB1 分母口徑未改；若整合決定與 VB2/VB3 meaningful 分母
  對齊（排除標記敘述），須另列口徑變更並三口徑並列，
  不得計入 restored 增益。

## 7. 未解（誠實列）
- call_indirect 殘 **102**（21 支，MathWiz 18、Infothek／
  CardsMore25／Seekwell13 各 8 等）：模組鏈完整但模板投票
  未命中（無模板／模板不一致／初值非已知描述子），維持
  unresolved 不猜，待 loader heap 定義串流定位。
- VB1 partial 殘 251；comment_only 25,055 為標記敘述，
  其中陣列描述子引用段（4327+3723，Dim 宣告段）語意
  推測未證，未渲染為 Dim。
- VB1 Method_N 方法碼身分：handler 3802 以 method/2 查
  cs 表得 runtime id（表前 22 byte：method 42→82、30→70、
  8→40），runtime 無方法名表，名稱仍推定，未改渲染。
- expr_operand_lost 691、LODS_OP 等非本路範圍未攻。

## 檔案
- `patch_decoder.diff`（相對 backup_v30 的 unified diff）
- `pkg_after_decoder.py`（修後副本）
- `quant_before.json`／`quant_after.json`／`quant_after.log`
- `compare_quant.py`、`diag_callc.py`、`diag_chain.py`、
  `diag_vb1.py`、`diag_vb1_stmt.py`、`dis_vb1_handler.py`
- `apply_v31a_indirect.py`、`apply_v31a_vb1array.py`、
  `apply_v31a_chain.py`（套用腳本，證據註解在程式碼內）
- `test_v31.py`／`test_result.log`
