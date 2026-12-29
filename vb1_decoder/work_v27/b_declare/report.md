# VB 解碼器第二十七輪 B 路報告（Declare 型別與 Alias）

## 結論先行

同口徑分母：99 支 VB2/VB3（plan147）、Declare 池 **1,494**、
呼叫點 **3,507**。證實／推定分開計，不灌分。

| 指標 | v26 | v27 |
|---|---|---|
| 呼叫點寬度唯一解 | 3,451/3,507＝98.4% | **3,457/3,507＝98.6%**（多解 36→30、無解 20 維持） |
| 型別完整（本樣本證據含推定） | 576/1,494＝38.6% | **648/1,494＝43.4%** |
| └ 其中零引數空真（呼叫點證實 nargs=0） | 未計（0） | **71**（分解欄另計） |
| └ 排除零引數（舊口徑可比） | 576＝38.6% | **577＝38.6%**（+1） |
| 嚴格口徑 | 324＝21.7% | **396＝26.5%**（排除零引數 325，+1） |
| 轉移推定完整（分開計） | 108 | **389**（A125／B62／C83／D119） |
| 型別完整＋轉移 | 684/1,494＝45.8% | **1,037/1,494＝69.4%** |
| 引數位置具名型別 | 1,729/1,832 | **1,732/1,834**（ByRef Any 103→102） |
| 核心簽名 | 719＝48.1% | 719＝48.1%（不變） |

未改主程式；patch `work_v27/b_declare/b_declare_v27.patch`
（decoder 一檔；GUI 無 Declare 轉移碼，不需同步）。
樣本／runtime 只靜態分析，未執行、未打包、未上傳。

## 1. 呼叫點型別流（證實層）

根因：tracker 只認 `TO_LONG/TO_INT`，handler 證實的
`COERCE_VARIANT_LONG/INT/DOUBLE`（Variant→Long/Integer/
Double）落入泛 COERCE 跳過。修正後：

- IconWorks GetNearestColor 2 處多解→唯一解（variant,long
  frame6=2+4），該 Declare 型別完整 +1（舊口徑 576→577
  即此）；Measures11 GPPS/GPS 4 處多解→唯一解（lpKeyName
  傳 0& 的 long 實參證據浮現，arg2 由 String 改判 Any
  混合，型別完整不變、證據更誠實）；hmemcpy arg3
  Any→Long 證實。
- COERCE_VARIANT_INT 值為 Integer 但傳入 Long 引數槽寬 4
  （SimpleLauncher SetWindowLong frame8=2+2+4 對照），
  新 kind `cint` 寬 {2,4} 由 frame 定案，避免唯一解退步。
- 型別分級：Integer 強推定 1,054→1,055、String 推定
  521→519、Any 推定 150→151、Long 證實 81→86、Long
  推定 26→23。
- 剩餘未唯一解 50 處：GetNearestColor 25（LOAD_DESC_C
  far 寬 {2,4} 歧義，HelpColr 24+IconWorks 1）、
  WritePrivateProfileString 18（temp 機制）、SortT2 2、
  GetObject 2、DeleteT/WinHelp/BitBlt 各 1。不硬判。

零引數空真：呼叫點證實 nargs=0 的 71 支（GetVersion、
GetTickCount 等）無引數可型別化，舊口徑永遠不計
typed_complete 屬口徑缺陷；本輪計入並以
`signature_typed_complete_zeroarg` 分解欄拆列，舊口徑
可比值（577／325）並列於上表，不混計灌分。

## 2. 型別轉移四層（推定層，分開計）

統一表 478 條（`gen_transfer_v27.py` 產生，來源逐條標記
`transfer_source`／evidence），守衛同 v26（frame 寬度和、
本樣本部分型別／字串位置不衝突、無證據可核對不套用）：

- **A** VB2/VB3 語料 ≥2 donor 呼叫端證據唯一簽名 98 條
  （v26 既有）→ 套用 125 支（nargs 推定新增涵蓋）。
- **B** 同法單 donor 86 條 → 套用 62 支。
- **C** VB1 真名轉移：48 支 VB1 語料 489 筆 Declare 記錄
  （含逐引數型別碼／ByVal flag／Alias 36 筆），以匯出名
  （alias 或名）＋DLL＋nargs 建表，唯一簽名 299 鍵、
  衝突 7 鍵排除，與 A/B 重疊 50 鍵以 A/B 優先，入表
  249 條 → 套用 83 支。A 與 C 不一致 4 鍵（vmxclose、
  vmxkill、exitwindows、escape，宣告變體）以 A 為準。
- **D** Win16 API 標準 VB 宣告對照（API Viewer 慣例手寫
  表 45 條入表，**未實測、來源明標**）→ 套用 119 支。
  含 UDT ByRef 型別名（TEXTMETRIC／POINTAPI／RECT／
  LOGFONT／CHOOSECOLOR／OPENFILENAME／OFSTRUCT／DCB／
  COMSTAT／MSG），解決 ByRef Any 位置的型別名未解。
  宣告變體常見鍵（SendMessage lParam、WinHelp dwData、
  GPPS 等，A/B/C 衝突排除者）採標準形，evidence 明標
  推定、非原宣告保證。

nargs 推定：nargs 未知或 w12 推定與表唯一 nargs 衝突且
無呼叫點證實時，以表推定 nargs 並明標
（`nargs_inferred_transfer` 44 支；如 BitBlt w12 誤判
16→表 9、SetWindowPos 13→7、GetModuleFileName 6→3）。
有呼叫點證實 nargs 與表衝突者不套用（宣告變體保護）。

量化揭露：轉移表由同語料彙整，屬同語料內測（受贈者
本身未解、必非 donor，leave-one-out 性質同 v26）；D 層
為外部標準宣告知識，未以真機／IDE 驗證。

## 3. Alias 證據（格式未存，證實）

`alias_probe.py` 全 99 支逐位元組核算：

- 池記錄格式 `[len u8][name][link u16][00]`：75 支有池、
  1,707 記錄**連續無間隙 75/75**，非末筆尾 byte 恆 0
  （1,632/1,632），無第二名字串欄位空間。
- ext 描述子 1,537 筆 × 28 word：w20=DLL 符號偏移、
  w23=匯出名符號偏移、w6=回傳型別、w10/w11=模組、
  w12/w13=引數區塊偏移，其餘為常數（0／0xFFFF／12／
  0x100 等），**無 Alias 指標欄**。
- 池名含匯出式拼法 `_lclose`／`_hread` 等 10 筆，佐證
  池名即匯出名；VB1 對照組 Alias 36 筆存於記錄尾字串
  （PutFocus Alias "SetFocus" 等），VB2/VB3 無對應欄。
- 結論：Alias VB 端名**格式未存（證實未存）**，非未解
  待查。新增欄位 `alias_stored=False`，alias_evidence
  更新為證據敘述，不捏造 Alias 子句。

## 驗證

- patch 套用到 v26 主程式副本（`verify/`）：`patch -p1`
  成功、與工作副本 `cmp` 一致。
- 測試（verify 副本，harness 路徑指向主目錄樣本）：
  test_decoder 255 PASS、test_samples 216 PASS、
  test_gui Xvfb 86 PASS（log 同目錄）。Windows 真機未測。
- 量化腳本：`quant_declare.py`＋`aggregate_v27.py`
  （99 支）、`census_v26.py`（呼叫點）、`collect_vb1.py`
  （VB1 48 支）、`gen_transfer_v27.py`（轉移表）、
  `alias_probe.py`（Alias）。結果 `quant_v27.json`／
  `census_v27.json`／`vb1_declares.json`／
  `alias_probe.json`；基線 v26 `quant_t4.json` 同口徑
  重算一致（576／324／108／684）。

## 整合注意

- 新增欄位：`signature_typed_complete_zeroarg`、
  `transfer_source`、`nargs_inferred_transfer`、
  `alias_stored`；totals 新增
  `declare_typed_complete_zeroarg`、`declare_transfer_a/b/c/d`、
  `declare_nargs_inferred_transfer`。
- `signature_typed_complete`／`_strict` 含零引數空真
  71 支，整合報告須拆列（舊口徑 577／325）。
- nargs 推定者 `nargs` 欄改為表推定值、`nargs_source`
  明標推定，核心簽名完整口徑不變（仍 False）。
- 轉移型別含 UDT 名（TEXTMETRIC 等）渲染進簽名，
  evidence 明標來源層與推定。
- GUI 無 Declare 轉移碼，本輪無 GUI patch。
