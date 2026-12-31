# VB 解碼器第四十一輪 A 路報告：VB4 偽 Basic restored 續推

工作目錄：`work_v41/a_vb4basic/`（只改此處副本，上層主檔未動）。
樣本、VB40016.DLL runtime、VBX 均只靜態分析，未執行任何樣本。
證據分級：證實／推定／未知分開計，推定不計 restored；通用規則，
無樣本專用模板。量化同分母 before/after（舊 11 支＋盲測 VB4 6 支），
逐支退步檢查見 `quant_v41.json`。

## 結論數字（同分母）

### 舊 11 支（thunk 程序）

| 指標 | v40 before | v41 after |
|---|---|---|
| thunk 解析 | 600/604 | 600/604 |
| tokens / proven-oplen | 50,439 / 50,421 | 50,439 / 50,421 |
| desync | 0 | 0 |
| 語意證實／推定／未知 | 49,611 / 601 / 227 | 50,344 / 17 / 78 |
| 偽 Basic restored（BOS 嚴口徑） | 949/1,232 = 77.0% | **1,195/1,232 = 97.0%** |
| sub-statements restored | 5,542/6,253 | 6,103/6,231（分母變因見下） |
| structured If / Else / Do / For / Select | 770 / 130 / 4 / 5 / 22 | 1,046 / 411 / 45 / 59 / 23 |
| retained GoTo | 346 | **34** |
| retained If-GoTo | 294 | **25**（含新增 branch_helper If 32 個） |
| 屬性 named/total | 6,151/6,666（未命名 515） | 6,187/6,666（未命名 479） |
| stack residuals | 266 | 248 |
| assembly mismatches（診斷） | 435 | 428 |

註：任務文字「屬性未命名 613」與本口徑（props_total−props_named
=515，舊11；加盲測 80 共 595）不一致，疑為另一分母；本輪以
props_total/props_named 同分母前後對照，不混用 613。
sub-statements 分母 6,253→6,231：新增 completing 語句種類
（dispatch_put/call、erase、runtime_stmt 等）使 sub 段合併，
非退步；restored 絕對數 5,542→6,103。

### 盲測 VB4 6 支（thunk 程序）

| 指標 | v40 before | v41 after |
|---|---|---|
| thunk 解析 | 128/131 | 128/131 |
| tokens / proven-oplen | 8,815 / 8,815 | 8,815 / 8,815 |
| desync | 0 | 0 |
| 語意證實／推定／未知 | 8,474 / 160 / 181 | 8,808 / 6 / 1 |
| 偽 Basic restored | 113/179 = 63.1% | **173/179 = 96.6%** |
| structured If / Else / Do / For / Select | 115 / 24 / 0 / 0 / 4 | 123 / 45 / 9 / 1 / 4 |
| retained GoTo / If-GoTo | 31 / 17 | 1 / 9 |
| 屬性 named/total | 655/735（未命名 80） | 659/735（未命名 76） |
| assembly mismatches | 264 | 92 |

### Wrapper 程序（獨立分母，舊 11 支）

| 指標 | v40 before | v41 after |
|---|---|---|
| wrapper procs / tokens | 950 / 162,384 | 950 / 162,384 |
| 語意證實／推定／未知 | 157,344 / 1,752 / 3,288 | 162,368 / 7 / 9 |
| restored | 1,566/2,294 | 2,189/2,294 |
| retained GoTo / If-GoTo | 1,579 / 1,369 | 215 / 32 |

逐支檢查：舊 11 支與盲測 6 支 restored 無一支退步
（明細 `quant_v41.json` per_sample）。stack residuals 兩支微增
（ctltk16 90→92、CTR-TEXT 1→2），其餘持平或下降。

## 語意轉證實（handler 證據）

方法：token 值＝VB40016 seg4 handler offset，靜態反組譯 handler
（`handlers*.txt`）；far call 目標以 NE reloc chain 定段後反組譯
callee 的 `retf imm` 清理量（`handlers_rt.txt`）。證實＝handler
直接支持 stack 效果／operand／運算；helper/member 真名未解時
明標未解，不影響 stack 證實分級（沿 v40 原則）。

主要家族：

- **Late-bound dispatch**（舊11 推定/未知大宗）：共用 tail
  0x2d7b（flag3 get，結果 Variant 寫 local、消費 ax 個 Variant
  參數、push 結果 far ptr）、0x2d1d（flag1 statement call）、
  0x2e0d/0x91a4（put/putref，消費 ax+1）。direct/name ×
  get/put/putref/call 共 11 token（2d58/2d69/2f9d/2fe4/2df2/
  2e00/3029/3050/3009/2db6/2d15/2fc4），member 真名未解明標。
- **Variant Boolean/Null local** 290c–2925、28e2–2905：
  helper 681a cleanup 0xa（flag＋8 bytes 表達式），結果型別
  1(Null)/11(Boolean) 寫 local 並 push far ptr；函式身分未解。
- **ReDim / ReDim Preserve** 13c8/13c3：op0=維度數，cleanup
  max(op0,1)*8 bounds，descriptor 留 stack。
- **Erase 型** 13b4/1387：callee seg18:1e32 `retf 8`
  （push 0,0 ＋表達式 far ptr）證實 pop1。
- **Set 物件修正**：408d 原推定 load_obj_member，handler 實為
  Set global-member（jmp 4069 pop 物件換入 slot）；409d/3fe6
  同型；3f30 load this-member 物件（盲測最大阻擋 98 次）。
- **Variant store/轉換**：1ac3 型別 9(Object) 與 1ac8/1acd 同
  tail；1a55 Variant→String（型別 8 直接取、否則 helper 轉換
  快取 local）；1a12 字串轉換；19a6 CCur（imul 10000）、
  1742 CBool、194a CSng、1965 CDbl（FPU 精度控制）、
  3530 Int（frndint 向下）、34d2 Abs Integer、34fe fabs、
  3600 Long 乘（c3f2 ret8）、33bd Long And、478a Long >=。
- **Variant deref/copy**：3e57 local Variant deref（wrapper
  1,725 次）、3e8f/3ea9 array、3eb4 param-member、3ec1/3dd2
  local copy、4267 Variant 物件參數準備、1083 Variant data
  store（wrapper 463 次）、1ca3 Variant temp、3344/3349
  Variant Long/Single 字面量、32dd Variant Null。
- **Variant 賦值形狀**：444e array、4428 global-member、
  4459/4490 this-member、451b local→local（來源 op0→目的
  op1，helper 8e52 查證）、1428 index 賦值、4574/4578 Set
  Variant local（86ba ret 0xa）。
- **條件分支 helper** 3b4c/3b8c：cleanup 12/8（local 位址＋
  表達式 8/4 bytes），結果 =-1 / !=-1 分支；各為 16 段唯一
  阻擋。目標公式 pos+6+signed(op1)（見下修正）。
- **runtime statement/push**：460d/45d4 callee retf 4/2 證實
  消費表達式 4/2 bytes；1fb4/1f8a cleanup 14/8；3a2c、10a9、
  3b09、3a00、130a、49bd（callee retf 8）、4a5a、1dc6、
  3ac0/3ae5 物件檢查、1e19/1e71 經 far ptr 存 helper 結果。
- **member float**：3763/3754 fld this-member、3876 local-obj
  member、3926/37ca/37dc fstp、2c8f fstp global-member。
- **For Long** 2391/23ae init/next。
- **On Error/Resume operand 證實**：3d49 ffff 存 -1 sentinel
  （Resume Next）、fffe 存 0（GoTo 0）；3d79 fffe=Resume、
  ffff=Resume Next、其餘分支 pos+2+op0。舊版 ffff/分支標
  推定並 mark_bad，本輪轉證實（restored +36 段舊11）。

保留推定：1077（16 次，operand 0x1069，疑程序頭/資料誤解）、
36a0 Long `\`（far helper 清理量僅上下文）、1c53 runtime
float（callee 清理未證）、460d/45d4 已轉證實後僅剩少數。
未知 78（舊11）多為 freq-1 ASCII 樣 token，疑 inline 資料/
字串 bytes 誤解（fishoot 佔 54），不硬套語意。

## Retained GoTo 結構化

根因修正（handler si=pos+2 推導）：

- **For/Next 目標公式差 2**：舊 pos+8+signed(op1)，實為
  pos+6+signed(op1)；structured_for 5→59（舊11 thunk）、
  wrapper 54→519。
- **branch_helper 目標**同樣 pos+8→pos+6。
- **Resume label 目標** pos+4→pos+2。

結構化放寬（皆可證等價，label 多參照時保留 label 行）：

- BOS token 位置與程序尾的 branch target 補發 label item
  （舊版 BOS continue 跳過 label，no_label 分支主因）。
- forward If/Else、Do While 不再要求 label 單參照；
  refs>1 時 End If/Else/Loop 後保留 label。
- backward Do/Loop While：label 僅被尾 GoTo/If 參照時轉
  Do…Loop / Do…Loop While（For 跨越檢查）。
- For 配對改掃 frame 相符的 for_next；GoTo 緊鄰下一 label
  為 no-op 不計 retained。
- 驗證：舊11 全部 1,615 程序無重複 label 定義；抽樣
  Do/Loop While＋For 渲染人工核對（sample_pseudo_v41.txt）。

結果：retained GoTo 346→34、If-GoTo 294→25（舊11）；
wrapper 1,579→215、1,369→32；盲測 31→1、17→9。

## 屬性未命名

- **Menu pid6 = Separator**：舊11+盲測共 40 例，pid6=255 與
  Caption='-' 40/40 完全對應，VB1 propmap 同名，轉證實命名。
  named 舊11 +36、盲測 +4。
- 其餘未命名（舊11 479、盲測 76）：值幾乎全 0（例外 Menu
  pid7=255、Form pid61=255、TextBox pid45=255），疑 VB4 新增
  Boolean/enum 屬性（如 Appearance 類），證據不足不硬套名稱。
- 匯出改為保留 raw 註解（`' prop_pidN = 值（VB4 新增屬性，
  語意未解）`），不再靜默丟棄；totals 新增 `props_unnamed`。

## 回歸

 - 主 31 支 VB2/VB3 抽查（vb123_main31_v41.py，v41 副本 vs
  v40 主檔同批）：restored 42,401/46,496、desync 0，兩版
  逐支 diff 0 列，無退步。
- test_decoder（副本指向本輪 decoder）：235 PASS / 0 FAIL，
  ALL PASS（test_decoder_v41.log）。
- GUI 副本未改，與主檔逐位元相同。

## 未解（誠實列）

- call_far arg_bytes：args_all 過度消費是 ?stack（舊11 thunk
  56 處）與 stack residuals 主因；RTC/wrapper/native 逐目標
  retf/簽名清理量未建表（已查 RTC export retf 可掃，但
  thunk 跳轉與可選參數需逐一查證），本輪未動，避免灌分。
- helper/member/method 真名：dispatch member、variant_bool
  函式、runtime_* helper 身分未解（stack 效果已證實）。
- 1077 與 freq-1 未知 token：疑資料誤解，未硬套。
- 屬性未命名 479/76：raw 保留，語意未解（Menu pid7 等）。
- retained GoTo 34 / If-GoTo 25：多為跨段/多參照複雜流，
  保留 label 語意正確。
- arg_bytes size 模型、assembly mismatches 428（診斷不否決
  restored，沿 v40 口徑）。
- Windows 真機 GUI／IDE 實開未測；GUI 副本未改
  （patch_gui.diff 為空）。

## 產出

- `patch_decoder.diff`（735 行，已驗證可套回 v40 主檔逐位元
  重現本輪副本）
- `patch_gui.diff`（空，GUI 未改）
- `quant_v41.json`（before/after 同分母＋逐支明細）
- `report.md`（本檔）
- 未打包、未發布；上層主檔未修改。
