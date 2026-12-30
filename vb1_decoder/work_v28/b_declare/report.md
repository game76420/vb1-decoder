# VB 解碼器第二十八輪 B 路報告（Declare 型別與 Alias）

## 結論先行

同口徑分母：99 支 VB2/VB3（plan147）、Declare 池 **1,494**、
呼叫點 **3,507**。基線為 v27 主程式（`base_v27_decoder.py`，
SHA-256 62d37d1f…263，與主程式一致）。證實／推定分開計，
不灌分。

| 指標 | v27（修前） | v28（修後） |
|---|---|---|
| 呼叫點寬度唯一解 | 3,460/3,507＝98.7%（多解 30、無解 17） | **3,481/3,507＝99.3%**（多解 26、無解 **0**） |
| 型別完整（本樣本證據含推定） | 648/1,494＝43.4% | 648/1,494＝43.4%（不變） |
| └ 零引數空真 / 排除零引數 | 71 / 577 | 71 / 577（不變） |
| 嚴格口徑 | 396＝26.5%（排除零引數 325） | 396＝26.5%（不變） |
| 轉移推定完整（分開計） | 389（A125／B62／C83／D119） | **774**（A142／B66／C68／D498） |
| └ 其中零引數轉移 | 未拆列 | **65**（A16／B2／C6／D41，分解欄另計） |
| 型別完整＋轉移 | 1,037/1,494＝69.4% | **1,422/1,494＝95.2%** |
| └ 排除零引數轉移 | — | 1,357/1,494＝90.8% |
| 引數位置具名型別 | 1,739/1,843 | 1,741/1,846（ByRef Any 104→105） |
| 核心簽名 | 719＝48.1% | 719＝48.1%（不變） |
| nargs 轉移推定 | 44 | 80 |
| Alias 推定候選 / 引數名推定 | — | 49 支 / 235 支（推定欄位，見 §3） |

未改主程式；patch `work_v28/b_declare/b_declare_v28.patch`
（decoder 一檔，830 行；GUI 無 Declare 轉移碼，不需同步）。
樣本／runtime 只靜態分析，未執行、未打包、未上傳。

誠實揭露：本輪型別完整（證實層）**沒有增加**，增益全在
呼叫點寬度唯一解（+21）與轉移推定層（+385，其中 D 標準
宣告擴表為主）。D 層為外部標準宣告知識、未實測，95.2%
不得宣稱為證實完整率。

## 1. 呼叫點型別流（證實層，+21 唯一解、零退步）

逐呼叫點轉移核對（census 前後對照）：unique→unique 3,460
（寬度／字串位置全不變）、multi→unique 4、none→unique 17、
退步 0。修正四處 tracker 根因：

- **BOS 清空運算堆疊**：舊版殘留前敘述值污染 popped
  （Notebook23 WritePrivateProfileString 15 處 none：
  popped 混入前敘述 `int`，frame/fixup 本可定案）。
  BOS 為敘述邊界，堆疊清空後 15 處全唯一解。
- **STORE_\*_VARIANT＋RUNTIME_CALL_FRAME 物化不彈棧**：
  descriptor Variant 變數物化 temp 引數（Notebook23 連續
  兩筆 [60]/[62]、Spades27／FontMonster WPPS 末引數對照），
  舊版誤彈前一引數造成 `temp:temp:` 與對齊多解。修正後
  WPPS 多解／無解全消（multi 3＋none 2 轉唯一，含上項）。
- **ARG_FRAME_STORE_C**（operand=[框偏移,立即值]）dword
  立即值直接存引數框：push long 槽（QDialer WinHelp
  dwData=0；唯一解對照形 PUSH_LONG_CONST＋
  ARG_FRAME_STORE_B）。
- **VB2 VARIANT_DISPATCH／LOAD_VARIANT_DESC_B**：後者彈
  descriptor 位址 push Variant，前者 Variant 數值分派槽寬
  {2,4}（kind `vdisp`）；ViaPrint GetObject frame8=2+2+4
  兩處 none→unique，該 Declare 進而經 D 轉移完整。

型別分級變化：Integer 強推定 1,062→1,064、String 推定
519→514、Any 推定 153→159、Long 證實 86 不變。String
減少是 temp Variant 引數改判 Any（證據更誠實，非退步）。

剩餘多解 26 處：GetNearestColor 25（LOAD_DESC_C
descriptor 型別未分辨，variant/far 寬 {2,4} 歧義）、
BitBlt 1（MegaJatsy，variant hDC／unknown rop 歧義）。
兩者型別皆已由轉移層覆蓋，不硬判寬度。

## 2. 型別轉移（推定層，分開計）

統一表 478→**867 條**（`gen_transfer_v28.py` 產生，來源
逐條標記 `transfer_source`／evidence），守衛同 v27
（frame 寬度和、本樣本部分型別／字串位置不衝突、無證據
可核對不套用），另加兩條規則：

- **A/B 重產**：donor 池改用 tracker 修正後量化，含零引數
  donor（呼叫點證實 nargs=0）。A 98→106 條、B 86→102 條、
  C 249→244 條（與 A/B 重疊跳過增加）、衝突排除 7 條不變。
- **D 擴表**：Win16 標準 VB 宣告手寫表由 45 條擴至入表
  415 條（user／gdi／kernel／keyboard／sound／pscript；
  把握不足者不入表：GetTempDrive、PrinterDialog、
  MicroHelp、第三方 DLL）。交叉驗證：與全語料已解呼叫點
  比對，有呼叫點的 D 鍵寬度全一致，僅 PostMessage／
  SendMessage lParam、WinHelp dwData 字串位置與標準形
  不同（宣告變體，守衛逐受贈者把關）；其餘新鍵在語料中
  無呼叫點，僅標準宣告知識、**未實測**，evidence 明標。
- **多 nargs 候選優先**：無呼叫點證據時依 D>A>C>B 唯一
  優先者推定 nargs（WinHelp D4 vs B3 三支、SetWindowPos
  A7 vs B4 一支由此解；有呼叫點證據衝突仍不套用）。
- **D fallback 表 2 條**：同鍵 A/B/C 變體守衛衝突時才試
  D 標準形（PostMessage donor lParam String vs 本樣本
  Long 實參；GetCursorPos donor Any vs UDT POINTAPI）。

套用結果：轉移 389→774（A142／B66／C68／D498），其中
零引數轉移 65 支以 `declare_transfer_zeroarg` 拆列；
型別完整＋轉移 1,422＝95.2%，排除零引數轉移 1,357＝90.8%。
nargs 轉移推定 44→80（如 DestroyIcon w12 誤判 11→1、
LocalShrink 5→2、wvsprintf 9→3，皆推定明標）。
量化揭露：A/B/C 為同語料內測（受贈者必非 donor，
leave-one-out 性質同 v26/v27）；D 為外部標準知識。

剩餘未完整 72 支：第三方 DLL 為主（qcard 22、
vbisammx 15、mhelp 11、qpro200 6、pvcsvmw 3、nedcalc 2、
vbcards 2、jqwk 2、chess 2、printenv／getwlst／vbprint／
nddeapi 各 1），多為 ByRef Any 位置型別名未解或無呼叫點
且無標準宣告；另 Cloner CascadeChildWindows／
TileChildWindows（同名兩描述子 nargs 1／2 變體合併、
呼叫證據衝突，守衛擋下）與 GetTempDrive（標準宣告把握
不足未入表）。不捏造。

## 3. Alias 與引數名（格式未存證實不變＋推定候選欄）

- Alias VB 端名**格式未存（證實未存）**維持 v27 結論
  （池記錄連續無第二名欄、ext 無 Alias 指標欄），
  `alias_stored=False` 不變，不渲染 Alias 子句進簽名。
- 新增 `alias_inferred_vb_name`：VB1 donor 唯一 Alias
  對應表 36 條（dll|匯出名→VB 端名），受贈 49 支。
  **弱推定**：多為 donor 自訂名（GetPrivateProfileString→
  GetAllProf 33 支、Escape→PrtOrient、SetFocus→PutFocus、
  _lclose→lclose），僅供候選參考，evidence 明標非本樣本
  證實，不計入任何完整率。
- 新增 `arg_names_inferred`：VB1 donor 唯一引數名列
  268 條（衝突 28 鍵排除），受贈 235 支；簽名仍 argN，
  不冒充原名。totals 新增 `declare_alias_inferred`、
  `declare_arg_names_inferred`、`declare_transfer_zeroarg`。

## 驗證

- patch 套用到 v27 主程式副本（`patchtest/`）：`patch -p1`
  成功、與工作副本 `cmp` 一致。主程式 SHA-256 未變
  （62d37d1f…263）。
- 量化：`quant_declare.py`＋`aggregate_v28.py`（99 支）
  修前 `quant_v27base.json`／修後 `quant_v28.json`；
  tracker 中間態 `quant_v28a.json`；census
  `census_v27base.json`／`census_v28a.json` 逐呼叫點對照
  退步 0；型別完整／轉移逐支對照退步 0。
- 測試（verify 副本，harness 路徑指向主目錄樣本）：
  test_decoder 254 PASS、test_samples 215 PASS、test_gui Xvfb 86 PASS（log 同目錄）。Windows 真機未測。

## 整合注意

- 新增欄位：`alias_inferred_vb_name`、`arg_names_inferred`；
  totals 新增 `declare_transfer_zeroarg`、
  `declare_alias_inferred`、`declare_arg_names_inferred`。
- `signature_typed_complete_transfer` 含零引數轉移 65 支，
  整合報告須拆列（排除後型別完整＋轉移 1,357＝90.8%）。
- D 層受贈 498 支為標準宣告推定，整合報告不得與證實層
  648 支混計；alias 推定候選不得渲染為 Alias 子句。
- GUI 無 Declare 轉移碼，本輪無 GUI patch。
