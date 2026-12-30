# 第二十九輪 B 路：完整簽名 + Declare 型別

只產 patch + 報告供整合，未改主程式 `vb1_decoder.py`/`vb1_gui.py`（雜湊與開工時相同），未打包、未上傳、未發布。樣本/runtime/VBX 只靜態分析，未執行。

## 量化對照（同口徑，修前 = 現行 v28 主程式，修後 = 本 patch 套用副本）

### 完整簽名（主31+盲21 VB2/VB3，34 支，4,228 程序）

| 指標 | 修前 | 修後 |
|---|---|---|
| 完整證實 | 3,845 / 4,228 = 90.94% | 3,845 / 4,228 = 90.94%（不變，不灌分） |
| v27 推定完整（分開計） | 26 | 26 |
| 呼叫端標記推定完整（新增層，分開計） | — | 29（完整證實+此層 = 3,874 = 91.63%；與 v27 層重疊未合併計算，不宣稱相加） |
| 未完整（證實口徑） | 383 | 383 |
| desync | 0 | 0 |
| statements / restored | 76,971 / 75,970 | 76,971 / 75,970 |

未完整 383 分類：tile partial 57、無 param frame entry 243（其中 frame16 無存取參數 109、frame20 26，多為表單/事件綁定缺失的事件處理程序，屬 d_form 路依賴）、min_frame≠6 49、slot 內在不一致 31、slot_bad 3。254 支無直接呼叫、135 支 frame16/20 無存取參數——無新證據來源，不自創。

### Declare（plan147 VB2/VB3，99 支，pool 1,494，呼叫點 3,507）

| 指標 | 修前 | 修後 |
|---|---|---|
| 型別完整（樣本內證據層） | 648 = 43.4% | 650 = 43.5%（+2 Cloner 變體） |
| strict | 396 = 26.5% | 398 = 26.6% |
| 轉移推定完整（分開計） | 774（A142/B66/C68/D498） | 807（A142/B77/C70/D498/E20） |
| 含轉移推定 | 1,422 = 95.2% | 1,457 = 97.5%（推定，非證實率） |
| 兩者皆未完整 | 72 | 37 |
| 呼叫點寬度唯一解 | 3,481/3,507 = 99.3% | 同（multi 26：GetNearestColor 25、BitBlt 1，未解） |
| Alias 推定候選 | 49 | 44（擴池衝突移除 setfocus→PutFocus，誠實降級） |
| 引數名推定 | 235 | 371 |

轉移表新增 316 條：B 47 + C 254（donor 擴池）+ E 14 + D 1。引數名新增 44 條、移除衝突 6 條。Alias 格式仍證實未存（alias_stored=False），不渲染 Alias 子句。

## 證據來源

1. **呼叫端引數框標記（簽名推定層）**：使用者程序呼叫前標記 mnemonic 由編譯器依宣告型別產生。主31+盲21 ground truth 可分段呼叫點 1,386 處驗證：String 標記 346/346、Object 343/343、Single 44/44、Variant ByRef 67/67、Integer ByVal 30/30、Integer ByRef 標記 625/636（98.3%，非完美，故只計推定不計證實）。位址類歧義標記不分類；全位置唯一、與 tile 證實不衝突、nargs 相符才採。新增 29 支推定完整。
2. **Donor 擴池**：plan269 中 plan147 外 122 支（VB1 41/VB2 40/VB3 41）靜態提取 Declare 1,834 條。VB2/VB3 typed-complete 新鍵 47（B 層，單 donor）；VB1 Declare 記錄真型別新鍵 254（C 層，多為 JOURNAL 的 muscle|mh*，含 timer2_timer/getclientrect 等鍵名可疑者，鍵含宣告 DLL+名故保留，整合時可再篩）。衝突/不一致鍵不入（AB 內部衝突 9、與既有表不同 4+3，見 donor_analysis.txt）。分母命中：qcard 10、vbcards 2。
3. **E 層公開第三方宣告（推定，新增層）**：qcard.dll GLOBAL.BAS（1994-02-05，qcard2 範例）https://discmaster.textfiles.com/view/13846/SENTINEL.img/wingames/card/1soltv11/qcard2.zi_/qcard2.zi/GLOBAL.BAS ，補 BlockDrag/EndBlockDrag/ReturnBlockDrag/GetFreeDestination/PointInCardTop/SetActiveCard（分母 +12）；MicroHelp muscle.vbx donor（JOURNAL，VB1 真型別）同 Mh* 函數集對 mhelp.vbx 跨函式庫推定 Inp/Out/SAdd/SSeg/SSegAdd/VarPtr/VarSeg/VarSegPtr（+8，DLL 名不同，明標推定）。E 層須過既有 guard（nargs/frame 寬度/部分型別/字串位置/呼叫點證據），多 nargs 優先序 D>E>A>C>B。
4. **GetTempDrive（D 層）**：WIN31API.TXT `Declare Function GetTempDrive Lib "Kernel" (ByVal cDriveLetter As Integer) As Integer` https://discmaster.textfiles.com/view/10255/CICA.cdr/unzipped/programr/vbasic/w31api/win31api.txt （+1）。
5. **Cloner 變體**：TileChildWindows/CascadeChildWindows 同符號兩描述子 nargs 1/2 兩形（不同模組宣告引數數不同），各變體呼叫點證據皆 typed-complete（frame2/4、int push），計 typed-complete 並明標 nargs_variants=[1,2]，不捏造單一 nargs。公開證據 TileChildWindows USER.199 (HWND16, WORD) https://carta.tech/man/TileChildWindows 。
6. **Lib 路徑正規化**：`c:\test\mhelp.vbx` → `mhelp`（取檔名），與轉移表鍵一致。
7. **誠實降級**：alias setfocus 擴池 donor 衝突（PutFocus/APISetFocus）移除（49→44）；引數名衝突鍵 6 條移除（getsystemdirectory/getwindowsdirectory/openfile/modulefirst/modulenext/findwindow），大小寫差異者保留。windowfrompoint 由 D 層 POINTAPI 1 引數改 B 層 I2,I2 2 引數（w12 推定 nargs=2 + donor 支持，變體切換明記）。

未採用證據：NDdeShareAdd Win32 原型 5 引數與樣本 nargs4/frame14 不符，不入；GetWindowList 公開宣告寬度 [4,2,2] 與樣本 [2,4,2] 衝突，guard 擋下不強套；vbisammx/QPRO200/NEDCALC/PVCS 查無可用 VB 宣告；描述子鄰近 word 型別標籤無乾淨分離規則，不強套；未存取參數 heap 模板無描述子，不可復原。

## 驗證

- 簽名量化：quant_sig_v29.json（34 支 0 error，desync 0）。
- Declare 量化：quant_declare_v29.json + aggregate（99 支 0 error）。
- test_decoder.py（副本，路徑調整）：255 PASS，ALL PASS。test_samples/test_gui 未跑；Windows 真機 GUI 未測。
- patch 套用驗證：fresh 基線副本套 patch 後與修後副本 byte-for-byte 相同。

## Patch

- `b_sig_declare_v29.patch`（413 行，a/vb1_decoder.py → b/vb1_decoder.py）SHA-256 `5ae520d10b3181d3fb38f419e50f36a413c11f4188e2d17d76bb7e4c7980c44d`
- 基線 SHA-256 `b0a976a1ded869f2963dd227aab375ad783c95413987b3417f546cca9832d607`；修後副本 `5836b9b3cbd6ccbd0f6c4ab4682c9668ba946c66e3794b471dc7d4ecf51e20b3`（25,419 行）

## 仍未解

- 簽名證實完整率未提升（90.94%）：383 支中 254 無呼叫、135 frame16/20 無存取參數，主因表單/事件綁定缺失（CardsMore25 seg5、GroceryManager202 多 seg、Measures11 seg5 等），依賴 d_form 路；參數名無證據仍 argN；Object ByVal/ByRef 多不可判定；Long/Currency 參數分類無定例。
- Declare 剩 37：vbisammx 15、qpro200 6、pvcsvmw 3、mhelp 3（MhCtrlHwnd 型別 ctl 無轉移碼、MhPeekByte/MhPokeByte 無 donor）、nedcalc 2、jqwk 2、chess 2、printenv 1、getwlst 1（公開宣告與樣本衝突）、vbprint 1、nddeapi 1。多為 address-only Any 位置，tracker 未捕捉實參來源型別。
- GetNearestColor/BitBlt multi-solution 呼叫點 26 未解。
- Alias 格式未存；推定候選 44 僅供參考不渲染。
- 競品 VB Source Code Recovery 未實測項目不宣稱超越；E/D 層為外部宣告知識，97.5% 為含推定數字非證實率。
