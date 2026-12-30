# VB 解碼器第三十四輪 B 路報告（完整簽名／Declare）

日期：2026-12-31。未改主程式 `vb1_decoder.py`／GUI／README；
副本在本目錄 `vb1_decoder.py`，patch 為 `patch_decoder.diff`
（419 行，a/vb1_decoder.py→b/vb1_decoder.py，已驗證套用到
主程式新鮮副本 `verify/` 與修後副本 byte-for-byte 一致）。
樣本／runtime／第三方 VBX 只靜態分析（objdump 反組譯），
絕不執行；未打包、未上傳。

- 基底（主程式 v33）SHA-256
  `0e23540f063eb4c4cd78f9079a9e6e6dc159e2ff8d5298364cd99ca3a717b985`
- 修後副本 SHA-256
  `3904c2c554301993a06472f61d065323a66b0c1cb0f8fb1367c2444f6644b1cf`
- patch SHA-256
  `d479e804767990cc8a92e3f84061f86c333c1c6364c178b9bd33708756d62ce9`

## 數字前後（同口徑 quant_b.py，sig34＋declare99）

| 項目 | 修前 | 修後 |
|---|---|---|
| statements／restored／desyncs | 77,228／76,735／0 | 不變 |
| sig_procs | 4,228 | 不變 |
| 完整簽名證實 | 4,001（94.63%） | **4,005（94.73%，+4）** |
| 未完整（證實口徑） | 227 | 223（新出現 0） |
| nparam 證實（sig34 合計） | 4,136 | **4,188（+52）** |
| 推定 v27／呼叫端／事件形狀／合併 | 25／28／16／99 | 50／25／16／125 |
| 任一推定層去重 | 104 | 130 |
| 證實＋任一推定 | 4,105（97.09%） | **4,135（97.80%）** |
| Declare 型別證實（typed） | 692（46.32%；strict 417） | 不變（見天花板分析） |
| Declare 轉移推定 | 800（A125/B67/C81/D487/E29/F11） | **802（F13，+2）** |
| 證實或轉移 | 1,492（99.87%） | **1,494（100%，剩 0）** |
| nargs 推定 | 81 | 83（Mh 兩支） |

逐支比對（quant 聯集 99 支）：restored／sig_full_proven／
forms／controls／events／declare 證實逐支無退步，desyncs
逐支不增（全 0），errors []。
test_decoder：副本路徑版 **254 PASS、0 FAIL、ALL PASS**
（test_decoder.log）。

## 主題一：heap 模板參數描述子掃描（新證據）

根因：tile 證實要求已存取參數槽完整 tiling 引數框；參數
未被存取（no_access 107）或部分存取（gap/min_frame 66）
時 nparam 被降推定，但參數描述子本體仍在 heap 模板中。

證據（census2_v34.py／analyze_desc2.py，sig34 普查）：
參數描述子 word 在 local operand-4；模板 word 序列中參數
run 為正偶數遞減至 6、槽寬 {2,4}、總和=引數框
（w7 高 byte×2）、maximal 左界；已存取參數 operand word
index 錨定 run 位置；同 w10 群程序序 operand 區間夾住
搜尋範圍。槽寬限 {2,4}：槽 8/16 單參數 run 與控制項
陣列 Index 事件混淆（GT 誤判 25 例全屬此類），排除不採。
GT 驗證：唯一候選 735 支（full 程序）nparam 全對、0 誤判；
未完整 227 支唯一候選 166 支、無候選 61 支、多候選 0。

修正：tile 失敗且掃描唯一、呼叫 nargs 不矛盾、既有
nparam 證實不衝突時，nparam／順序／槽寬計證實，型別仍
依存取形分類（`_vb28_classify_param`），未存取槽型別不猜
（Variant 推定明標），全分類才計 types_proven。
效果：nparam 證實 +52（4,136→4,188，與普查預測恰合）；
nparam 新證實者啟用 v27／合併推定層（推定分開計）。

## 主題二：LONG 槽 lookahead 字串框 + 轉傳傳播

- LONG lookahead：`LOAD_LOCAL_LONG` 後 4 指令內（BOS/CALL
  前止）出現 MSGBOX_STMT／OPEN_FILE_DEFAULT 字串引數框
  標記 → String 分類（與既有 STRING_CTX 同級，引數框標記
  由編譯器依宣告型別產生）。GT：OPEN 形 String 槽 2/2、
  無反例。效果：完整簽名證實 +4。
- 轉傳傳播推定（併入合併推定欄位、來源明標）：未完整
  程序參數以 LOAD_LOCAL_LONG 直傳 CALL_PROC 引數位置
  （引數框 load 數=nargs 定位置）、被呼叫端該位置型別
  證實時以其型別推定。GT：被呼叫端證實 10 處全吻合、
  0 誤判（analyze_fwd.py）。推定分開計，不升級證實。

## 主題三：Declare 剩 2 支結案（F 層）

前輪結論「無 mhelp.vbx 本體」更正：本體在語料內
MUSCLE.VBX（MicroHelp Muscle，WIZFMT30 1993 版
ord222/224、DISKERS 版 ord384/386，另 JOURNAL 隨附
一份），匯出 MHPEEKBYTE／MHPOKEBYTE。靜態反組譯
（probe_muscle.log，只反組譯不執行）：共用本體
bl=1 PeekByte／3 PokeByte，[bp+8]=segment（mov %es）、
[bp+6]=offset（mov %bx）；Peek lret4 回 es:[bx] byte
（ah 清零）；Poke 路徑 [bp+0xa]=值 word 寫 es:[bx]、
lret6。引數序 Peek(ByVal seg%, ByVal off%) As Integer、
Poke(ByVal value%, ByVal seg%, ByVal off%)。
ViaPrint w12 區塊差 46/54（表頭 30=align2(12+17，
Lib 路徑 c:\test\mhelp.vbx 長 17）+8×nargs）獨立吻合
nargs 2/3。Lib 名 mhelp.vbx 與 MUSCLE.VBX 同廠同函數名
（INP/OUT 本體亦同形，公開宣告 INP%／OUT ByVal Integer
佐證慣例），型別仍屬 F 層推定與證實分開計。
效果：剩餘未完整 2→0，證實或轉移 1,494/1,494=100%
（推定分開計，證實口徑不變）。

## Declare 型別證實率天花板分析（新證據查證）

declare_census.py 普查（declare99，pool 1,494）：
未證實 802 支中呼叫點 0 者 727 支——型別資訊不在本
樣本 exe 內（w12 引數區塊內容為零，僅大小編碼 nargs；
池/ext 無逐引數型別欄），本樣本證實不可能，只能轉移
推定。有呼叫點未證實 75 支：71 支卡在 ByRef Any 位置
（位址 push，UDT／Integer／String 型別名不在呼叫點
證據內）、4 支 solver 無唯一解（GetNearestColor／
Escape／ParseString／BitBlt 各一支樣本，間接呼叫為主）。
即本樣本證實天花板約 692+4=696（46.6%），其餘須靠
跨樣本／標準宣告／DLL 本體轉移（皆推定分開計）。
w12 表頭公式 align2(12+len(dll)) 全語料驗證
545 對／137 錯（分組與 DLL 名未知例拖累），不優於
既有表，不採用，僅作 Mh 兩支旁證。Alias 格式未存
結論不變。

## 未解／誠實邊界

- sig34 未完整 223 支：證實口徑型別未全分類為主
  （tile partial LONG 歧義、未存取槽型別不猜）；
  含推定未完整 93 支（4,228−4,135）。集中
  GroceryManager202 44、Measures11 44、GradeBook302
  41、Spades27 31。描述子掃描無候選 61 支（描述子
  交錯 tag word／Index 事件／槽 8-16 形）維持未解。
- Declare 證實口徑仍 46.32%（strict 417）：天花板
  分析如上，非推定灌分可解；轉移 100% 皆推定分開計。
  Mh 引數名（seg/off/value）為本體語意推定，簽名仍
  argN 不冒充原名。
- 本輪量化口徑 sig34＋declare99 聯集 99 支，未跑
  全 374 支語料；整合時建議全語料 quant 複核
  （描述子掃描在 declare99 外樣本的增益／誤判）。
- GUI 未改：param_desc_scan 欄位與 F 層來源標籤在
  解碼器 evidence 文字中已可見，GUI 若有欄位列舉
  需整合時同步。
