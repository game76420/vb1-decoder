# 第三十輪 B 路報告：完整簽名 / Declare / Alias

基線 v29（主程式 SHA-256 `910026a8…64a`，未改主目錄；副本
`vb1_decoder.py` SHA-256 `43499e6d…fe`）。樣本/runtime 只靜態
分析、絕不執行。量化同口徑分母：簽名 sig34（main31+v22blind21
VB2/VB3，4,228 程序）、Declare declare99（plan147 VB2/VB3，
pool 1,494）。修前 `quant_before.json`、修後 `quant_after.json`
（腳本 `quant_v30.py`）。證實/推定嚴格分開計。

## 結論

- **完整簽名證實不變 3,845/4,228＝90.94%**（未完整仍 383 支）；
  新增「事件形狀推定層」+31 支，含任一推定層（v27 26＋v29
  呼叫端 29＋v30 事件形狀 31，去重 71）＝3,916/4,228＝92.62%。
- **Declare 型別證實不變 650/1,494＝43.51%**（strict 398）；
  轉移推定 807→824，含轉移推定 1,457→**1,474/1,494＝98.66%**，
  兩者皆未完整 **37→20 支**。主因是修掉轉移守衛 bug（見下），
  不是灌分：逐樣本 totals 比對無任何退步（statements/restored/
  desyncs 76,972/76,036/0 不變，sig 證實、declare 證實不下降）。
- **Alias 格式未存結論維持**，本輪以原始位元組搜尋再查佐證。

## 1. Declare 轉移守衛 bug 修正（+15 支，C 層）

轉移表 spec 數字為型別寬（ByRef Integer=`i2`、Double=`d8`、
Currency=`c8`，全表 i2 共 63 處、含 i2/d8/c8 條目 52 條），但
VB2/VB3 引數框中 ByRef 參數恆 far 指標寬 4。舊守衛以型別寬
比對呼叫點寬度/frame 總和，i2/d8/c8 條目只要有呼叫點恆被擋
（無呼叫點才套用，如 qcard BlockDrag）。證據：vbisammx VmxBOF
等呼叫點寬度全 [4,4]、frame 8，對 VB1 donor 真型別
`(ByRef Integer, ByRef Integer)`。

修正 `_vb23_declare_transfer_apply`：ByRef（小寫/`U:`）有效框寬
一律 4（輸出 width 亦改 4，與實際 frame 相符）；字串檢查分開：
ByRef String（`s4`）實參可為位址/Variant/字串，不以
string_actual 擋（舊碼 `parts[i][0]!="S"` 對 s4 雙向誤判）；
ByVal String（`S4`）恆非字串時擋，但 Long 實參（傳 `0&` 空
指標）相容。

效果：GroceryManager VmxBOF/VmxCreate/VmxDelete/VmxFlush/VmxGet/
VmxOpen/VmxPut 7 支、GroceryManager202 同名 6 支（VmxFlush 除外）
由未完整轉 C 層轉移推定（VB1 donor 真型別，本樣本未獨立證實，
推定明標，不計證實）。

## 2. UDT/ctl 型別 donor 補入（+3 支）

VB1 donor 表中型別 `ctl`/`UDT_*` 先前編碼失敗整條被丟。本輪
只補與 declare99 分母相關、且有證據者：

- `vbisammx|vmxinfo|2: i2,U:UDT4`（C 層）：WINWIS VB1 donor
  `VmxInfo(ByRef DatasetNumber As Integer, ByRef IDYES As
  UDT_1328)`；公開 C 原型佐證
  `short FAR PASCAL VmxInfo(LPHANDLE, LPVSTATS)`（mail-archive
  python-list 2008 引 vbis5032）。UDT 型別名未解，渲染為 `UDT`
  不冒充 VSTATS。GroceryManager/202 各 +1。
- `mhelp|mhctrlhwnd|1: U:ctl4`（E 層）：LabStats VB1 donor
  mhen200.vbx `MhCtrlHwnd(X As ctl)`，比照 v29 muscle→mhelp
  跨函式庫先例；ViaPrint `c:\test\mhelp.vbx` nargs 推定 1。
  引數名 X 推定。
- `nddeapi|nddeshareadd|4: S4,I2,A4,L4`（E 層）：Win32 原型
  5 引數含 pSD（NT 安全描述子），樣本 nargs4/frame14/寬度
  [4,2,4,4] 對應 WFW 16-bit 形（lpszServer/nLevel/lpBuffer/
  cBufSize，引數名推定）；第一引數實參 Long（傳 0&）與
  ByVal String 相容（守衛修正後）。Sticky +1。

## 3. 事件形狀推定層（簽名 +31 支，推定分開計）

383 支未完整集中於表單/事件綁定缺失樣本（GroceryManager202
126、CardsMore25 81、Measures11 44、GradeBook302 41、Spades27
31、FootBall10 26，合計 349）；239 支無任何參數存取（空處理器
形狀不唯一，不採）、57 支 tile partial（未證實參數 Variant
佔位）、其餘存取槽有缺口（min_frame≠6 共 49、slot 間隙等）。

新證據來源：標準事件形狀（`_VB23_EVENT_PARAM_TYPES`＋控制項
陣列 Index Integer 前置）× 參數存取形。未綁定事件、型別未
證實、nparam/框寬（frame=4×nparam）與形狀唯一相符、且已存取
槽存取形全判別一致（Single=SINGLE_B、Integer=FAR/STRING_DEREF/
WORD_C、Object=DESC_FAR 等、String=LONG+字串上下文；歧義 LONG
槽出現即不採）才填 `types_event_shape_inferred`/
`complete_event_shape_inferred`，ByRef 不推定，不升級證實。
存取形抽取與 tile 共用 `_vb28_param_access`。

Ground truth 驗證（sig34 綁定事件＋tile 證實使用者程序，忽略
綁定套用同一規則）：唯一形狀 449 支**全對、0 誤判**（放寬為
容許歧義 LONG 槽時 451 支誤判 1 支使用者程序，故採嚴格版）。
增益 31 支：FootBall10 10、Spades27 10、CardsMore25 5、
GradeBook302 3、WinBond31a 2、3DXWD 1（與 v27/v29 推定層重疊
2 支，去重後含任一推定 71 支）。

描述子 words 再查：w4/w5/w20/w21/w25 對事件名皆不純（w21 多為
65535），無事件編碼新證據；w7 高 byte=nparam×2 於綁定事件
2,408/2,408 相符，但無存取/無呼叫時形狀不唯一，維持 nparam
降推定口徑不放寬。

## 4. Alias 再查（格式未存維持）

對 declare99 中 44 支 alias_inferred（GetPrivateProfileString→
GetAllProf 為主、Escape→PrtOrient、_lclose→lclose、
LoadCursor→LoadCursorByname），於原 exe 全檔做大小寫不敏感
原始位元組搜尋（`alias_byte_search.json`）：推定 VB 名出現
0 次者 41 支、1 次者 3 支（皆 `_lclose`→`lclose`，為匯出名
子字串）；匯出名出現 1 次者 43 支、2 次者 1 支（TiffMaker12
Escape）。但書：推定名未必是該樣本實際 VB 名（樣本可能未用
Alias），故為條件式佐證；與池記錄 `[len][name][link u16][00]`
無第二名欄、ext 28 word 無 Alias 指標欄的結構證據合併，
維持 alias_stored=False、不渲染 Alias 子句。

## 5. 量化對照（同口徑分母）

| 項目 | 修前 v29 | 修後 v30 |
|---|---|---|
| sig 程序 / 完整證實 | 4,228 / 3,845（90.94%） | 同左 |
| sig 推定 v27 / v29 呼叫端 / v30 事件形狀 | 26 / 29 / — | 26 / 29 / 31 |
| sig 含任一推定（去重） | 42（91.93%） | 71（92.62%） |
| declare pool / 型別證實 | 1,494 / 650（43.51%） | 同左 |
| declare 轉移推定 A/B/C/D/E | 807（142/77/70/498/20） | 824（142/77/85/498/22） |
| declare 含轉移推定 | 1,457（97.52%） | 1,474（98.66%） |
| declare 皆未完整 | 37 | 20 |
| nargs 推定 / alias 推定 / 引數名推定 | 89 / 44 / 371 | 90 / 44 / 373 |
| 呼叫點寬度唯一解 | 3,480/3,507（multi 26、none 1） | 同左 |
| statements/restored/desyncs | 76,972/76,036/0 | 同左 |

註：修前基線與 v29 報告微差（statements +1、restored +66、
呼叫點 unique 3,480 vs 3,481）為其他路整合影響，簽名/Declare
計數不變。

## 6. 未解（誠實列出，不強套）

Declare 剩 20 支：NEDCALC Stab_NED/Train_NED、PrintEnv
PrinterDialog、Getwlst GetWindowList（公開宣告寬度 [4,2,2] 與
樣本呼叫點 [2,4,2] 衝突，未查清對齊前不入 E 層）、vbprint
PrinterPort、QPRO200 DeleteT/EnumWins/SortT/SortT2/Find/
ParseString（QuickPak Pro，無公開 VB 宣告查到）、jqwk
Jlongtoqwk/JQWKToLong、CHESS Test/TestString、PVCSVMW
PvcsCreateArchive/pvcsGetUserInfo/PvcsPutRevision（DTK 手冊
有章節未取得原型參數表）、mhelp MhPeekByte/MhPokeByte
（nargs/型別無證據，不臆測 PEEK/POKE 形）。多為 address-only
Any 位置或無呼叫點。

簽名剩未完整 383 支（證實口徑）：239 支無參數存取（空處理器，
依賴 d_form 事件綁定修復）、tile partial 57 支 LONG 歧義槽
（呼叫端/事件形狀已覆部分）、其餘存取缺口/不一致。v29 新盲測
21 支 donor 提取未做（CPU 競爭下優先序後置；預期命中剩 20 支
機率低，建議下輪併入 donor 擴池）。

## 7. 產出與測試

- `b_sig_declare_v30.patch`（相對 v29 基線，227 行，SHA-256
  `90f663c6…ae3`）；fresh 基線副本套 patch 後與副本
  byte-for-byte 相同（PATCH_OK）。
- `quant_before.json` / `quant_after.json` / `quant_v30.py`、
  `census_sig_ctx.py/.json`（sig34 存取上下文普查）、
  `alias_byte_search.json`、`sig_census_compact.json`。
- 副本測試 `test_decoder.py`：254 PASS / 0 FAIL（ALL PASS，
  exit 0，見 `test_decoder.log`）。
- 主目錄 `vb1_decoder.py`/`vb1_gui.py` 雜湊未變。
