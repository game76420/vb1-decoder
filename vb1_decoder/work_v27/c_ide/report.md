# VB 解碼器第二十七輪 C 路：IDE 可開證據強化

工作目錄 `work_v27/c_ide/`。主程式未改（SHA-256
`3bd6c43ba32d565eaf399177eef02cd5ab7024f3ca417eef5ad23080036b3e46`，
與副本基線 `backup_v26_decoder.py` 相同）；修正只在副本
`vb1_decoder.py`（SHA-256
`4c5b9e1b2e64ab009bde7b4207949a0658ea913b8306d9b134c74667d88052c9`）
與 `vb_decoder_v27_c.patch`（479 行，SHA-256
`0e87dd3c36b5489a236c84bcd0091e1e420e4786ee51561d8acf976eb4ee3a5a`）。
樣本只靜態分析、絕不執行；不打包、不上傳。

**IDE 實開未測**：本機無 VB3/VB6 IDE。本輪只做公開格式規格
逐欄對照 + 往返檢查擴大，**不得宣稱 IDE 可開已證實**。

## 結論

找到並修掉 7 類格式偏差（其中 1 類推翻 v25 宣稱），往返樣本
46→67 支、strict 檢查 145,925→233,975 項（67 支口徑），
新匯出僅剩 1 項已知失敗（TRIO 原始 TabIndex 重複，保留證據
不改值）。

## 實質修正（7 類）

1. **Shortcut 數值→文字 token + 代碼表更正**（最重要）。
   v25 宣稱「Shortcut 數值即 FRM 正規表示」**錯誤**：公開 FRM
   範例一律文字 token（`^X`、`{F3}`、`+{F3}`、`^{F3}`、
   `+^{F3}`、`^{INSERT}`、`+{INSERT}`、`{DEL}`、`+{DEL}`、
   `%{BKSP}`）。v26 的 46 專案匯出有 124 行 `Shortcut = <數字>`
   （VB2/VB3 Menu 101、VB1 轉 VB6 23），全數改 token；67 支
   新匯出 206 行 Shortcut、數值形式 0 行。
   代碼表同步更正：舊 `_fp_shortcut_name` 誤含 F10
   （F12=38、Shift+F1=51、最大 79）；公開 MenuAccelConstants
   無 F10 系列（F1=27..F9=35、F11=36、F12=37、Ctrl+F=38..48、
   Shift+F=49..59、Shift+Ctrl+F=60..70、Ctrl+Ins=71、
   Shift+Ins=72、Del=73、Shift+Del=74、Alt+Bksp=75）。
   36–75 的顯示名稱全數重新標示（GUI/報告一併受影響）。
   未知碼（>75）不再寫設計屬性行，改註解保留原碼。
   **推定**：VB1–VB3 串流碼與 MenuAccel 表完全一致未證實
   （27–35 有 rodent F1/F2/F3 等子集支持）；語料衝突例：
   InvMaze 尺寸選單碼 39–43（新表 Ctrl+F2–F6）、Context Help
   碼 51（新表 Shift+F3，慣例應為 Shift+F1）、Docuthek15/
   Quick10 碼 37/38 連續。另有 ShortcutConstants 表
   （Shift+F/Ctrl+F 區段順序相反），採用 MenuAccel 的理由是
   它即 VB Menu.Shortcut 屬性常數；真 IDE/原版行為未測。
2. **VB6 .bas 首行 Attribute**。舊版匯出註解在
   `Attribute VB_Name` 之前（46 專案 96 個 .bas 全如此，其中
   VB6 目標 21 個）；公開格式標準模組首行即 Attribute。
   改為 Attribute 第一行、註解在其後。VB2/VB3 .BAS 無
   Attribute，維持註解首行。
3. **VB6 FRX 字串參照 $ 前綴**。公開範例：Caption/ToolTipText
   長字串 `Caption = $"Form1.frx":0000`（$ = string type），
   Text/List/ItemData/圖片不帶 $。舊 `_ExpFrx._ref` 一律無 $；
   改為 caption-string 記錄帶 $、其餘不帶，往返 regex 同步
   接受並檢查。注意：67 支語料實際 caption-string 記錄 0 筆
   （VB6 FRX 字串只有 Text），此路徑僅合成測試覆蓋，
   語料未觸發。VB2/VB3 字串 FRX 是否帶 $ 無證據，維持裸參照，
   列未解。
4. **VBP 補齊設計器欄位**。舊 VBP 缺 `Command32=""`（應在
   ExeName32/Name 之間）與 ServerSupportFiles、CompilationType、
   OptimizationType、FavorPentiumPro(tm)、CodeViewDebugInfo、
   NoAliasing、BoundsCheck、OverflowCheck、FlPointCheck、
   FDIVCheck、UnroundedFP、StartMode、Unattended、Retained、
   ThreadPerObject、MaxNumberOfThreads、`[MS Transaction Server]`
   區段 + AutoRefresh=1。依公開真 VBP 範例順序補齊，值皆
   設計器預設（生成值，已明標）；IDE 是否要求這些欄位未測。
   IconForm/Startup 為引號表單名，查證正確、未改。
5. **MAK 非法 VBX 行丟棄**（擴大往返新發現）。v26 新盲
   STATS/GIFWEB 的 MAK 含 `#GGRID.VBX`、`#GCMDIALOG.VBX`、
   `.%GCMDIALOG.VBX`、`.%GIMVB3.VBX` 垃圾前綴行（RCDATA 清單
   偏移重複項），IDE 只會找不到檔案。非法檔名行不寫入、
   計 `vbx_invalid_dropped`（67 支共 4，STATS/GIFWEB 各 2）；
   真 VBX 由另列項（GRID/IMVB3）或類別推定（CMDIALOG）涵蓋。
6. **偽 Basic 控制位元組**（擴大往返新發現）。FONTMAN
   Form16.FRM 程式碼字串字面值含 ^A/^Z 控制位元組；改寫為
   `Chr$(1)`/`Chr$(26)` 串接（語意保留），字串外控制字元
   改空白。設計屬性字串原已有 '?' 代替（v25-D）。
7. **小項**：非有限浮點（inf/nan）不再具名匯出（無 VB 數值
   表示，改註解）；Font Size/FontSize 整數值寫 `12` 非 `12.0`
   （設計器形狀）；復原報告新增 v27-C 明標段。

另修檢查器本身 1 處：strict v26 `_frx_record_len` 的
StdPicture CLSID 誤值（`0435e30b…e3d9`），正確小端序
`0452e30b918fce119de300aa004bb851`；且 VB6 圖片記錄非 lt
形式者必須帶正確 CLSID，錯誤 CLSID 不再被 caption-string
路徑掩蓋（負例測試證明會抓）。

## 逐欄對照結果（.MAK/.FRM/.FRX/.BAS/.VBP）

- MAK：欄位/順序與真檔（SCROLL-1.MAK、ATT.MAK 靜態讀取）
  大致一致；VBX 裸檔名有 exe 原始清單證據（46 專案 64 筆），
  不假造完整路徑（ATT 真檔為完整路徑，IDE 搜尋行為未測，
  列風險）。ProjWinSize 為生成預設。
- FRM：VERSION/Object/Begin/Attribute 五欄順序/Font 七欄/
  布林 -1/0/&H 色碼/TabIndex 唯一等既有檢查維持；新增
  Shortcut token、TabIndex/Index 非負、Font Weight
  （100–900 百位）/Size 正值、根類別與目標一致、同名控制項
  Index 全有/唯一/同類別、FRM Object ⊆ VBP Object。
  Seekwell13 `MDIForm1.FRM` 寫成 `Begin Form`：無可靠
  is_mdi 證據，只靠表單名不改，列未解（67 支無 MDIForm 根）。
- FRX：參照引號/$ 前綴、offset、記錄不重疊/無空洞/恰覆蓋、
  圖片魔數、StdPicture CLSID、無孤兒 FRX 全查。
  offset 超 FFFF 自然 5 位 hex（如 :10456）非偏差。
- BAS：VB6 首行 Attribute、Module 名與 VB_Name 一致、
  程序 Sub/End 平衡。編碼風險見下。
- VBP：設計器欄位齊全、meta 引號形式（字串欄引號/數值欄
  無引號）、Object/Reference 格式、Startup/IconForm 目標。

未擅改的原始值（IDE 容忍度未測，列風險不判死）：
TabIndex 非 0 連續（46 專案 13 表單）、Index 陣列不連續
（8 組）、單一控制項帶 Index（29）、控制項名與類別名相同
（17，如 Label/Frame/TextBox）、TRIO HallOfFame TabIndex=4
重複（67 支唯一失敗項）。

## 量化

往返擴大：46 支（v24 盲 19 + v23 盲 19 + v23-C 8）+
v26 新盲 21 = **67 支**（VB1 22/VB2 22/VB3 23），
`export_validate_v27.py` + `strict_checker_v27.py`：

| 口徑 | 內建往返 | strict 獨立 |
|---|---|---|
| 67 支新匯出 | 57,832/57,833（87 種） | 233,974/233,975（103 種） |
| 其中原 46 支 | 39,309/39,309 | 156,472/156,472 |
| v26 舊匯出 46 支跑 strict v27 | — | 154,731/155,146 |

唯一失敗：TRIO `frm_tabindex_unique`（原始值重複，保留證據）。
匯出統計（67 支）：parsed_props 49,040、exported_named
46,513（94.85%）、exported_comment 2,527、lost 0、
pictures 1,188、vbx_invalid_dropped 4。

新檢查抓舊偏差（strict v27 跑 v26 舊匯出，失敗 415）：
Shortcut 數值 124/124、BAS 首行 21/21、VBP 缺欄位
270（18 欄 × 15 個 VBP 專案）。其餘新檢查在舊匯出全過
（$ 前綴因語料無 caption-string 記錄未觸發）。
註：舊匯出檢查總數與新 46 支不同（155,146 vs 156,472），
因 v26 d_pack 匯出早於 v26 最終整合（新匯出多 432 行設計
屬性，Bogle 對照證實備份解碼器與副本行數相同，非本輪造成）；
目標檢查的失敗數比較不受影響。

測試：
- `test_ide_v27.py` **58 PASS / 0 FAIL**：Shortcut 全碼表/
  token/F10 不存在/未知碼、FRX $ 前綴、非有限浮點、合成
  VB6 專案正例（strict+往返全過）與 7 個負例（數值
  Shortcut、缺 $、BAS 註解首行、VBP 缺欄位、孤兒 FRX、
  同名無 Index、錯誤 CLSID）逐項被抓。
- 既有 `test_decoder.py` 副本版（`test_decoder_v27copy.py`）：
  原預期 252 PASS / 2 FAIL，2 FAIL 皆舊 Shortcut 表預期
  （39=Ctrl+F1、51=Shift+F1 及串流碼 39 標籤）；同步更新
  3 處預期（39=Ctrl+F2、51=Shift+F3）後 **254 ALL PASS**。
  整合時主測試必須同步改這 3 處，否則必紅。
- 副本驗證：patch 套用到乾淨 `backup_v26_decoder.py` 副本，
  與修改後副本 byte-identical（cmp 通過）。
- 未跑 test_samples/test_gui（本輪只動匯出/Shortcut 標籤；
  GUI 顯示名稱受代碼表更正影響，整合時留意）。

## 推定 / 未解 / 跳過待證據

- 推定：串流 Shortcut 碼 = MenuAccel 表（衝突例見上）；
  VBP 補欄位值為設計器預設；StdPicture CLSID 形式圖片
  （既有推定）；ItemData/List FRX 記錄格式（既有推定）。
- 未解：MDIForm 判定（Seekwell13）；VB2/VB3 字串 FRX $
  前綴有無；未對映 VBX 的 VB6 GUID（不捏造，維持）；
  TRIO TabIndex 重複是否 IDE 接受。
- 已知風險（保留不強修）：FRM 設計區註解行（46 專案
  59,746 設計行中 7,591 行註解，承載 unresolved/generated
  等證據標記；VB4 表頭註解有公開例，Begin..End 內大量註解
  IDE 容忍度未測）；BAS 為 UTF-8（46 專案 96 檔、410,129
  非 ASCII bytes，中文註解；原生 ANSI，進 IDE 可能亂碼，
  復原報告已明標需轉 ANSI——保留 UTF-8 免中文全變 '?'）；
  VBX 裸檔名搜尋路徑；設計區註解與 UTF-8 兩項不可算
  IDE 相容已證實。
- 跳過：真 IDE 實開（無 IDE）；test_samples/test_gui 副本跑。

## 公開規格來源

- VB6 FRM/VBP 形狀、VERSION、Object、Begin、Font 七欄、
  Attribute、VBP 欄位：https://fileformats.org/code/source/vb/vb6-forms-and-projects/
- VB6/VBA BAS、Attribute 位於檔案頂部：https://fileformats.org/code/source/vb/vb6-and-vba/
- MAK 為 VB3 以前專案檔、ProjWinSize/ProjWinShow/IconForm：https://pronom.nationalarchives.gov.uk/fmt/1548
- Shortcut token 與 F10 無效：https://docs.rs/vb6parse/latest/vb6parse/language/enum.ShortCut.html
- MenuAccelConstants 代碼表：https://docs.twinbasic.com/tB/Packages/VBRUN/Constants/MenuAccelConstants ；https://techshelps.github.io/MSDN/VB98/html/vbcstmenuaccelerator.htm
- ShortcutConstants（順序差異對照）：https://docs.twinbasic.com/tB/Packages/VBRUN/Constants/ShortcutConstants
- VB6 FRX 圖片 lt 表頭：https://www.vbforums.com/showthread.php?852081-RESOLVED-Structure-of-FRX-files
- StdPicture PropertyBag（CLSID {0BE35204-8F91-11CE-9DE3-00AA004BB851}）：https://github.com/hexide-io/HexIDE/issues/6564
- StdFont GUID {0BE35203-8F91-11CE-9DE3-00AA004BB851}：https://legacy.desaware.com/tech/ipersiststream.aspx
- Caption 長字串 $ 前綴 = string type：https://zoomicon.github.io/tranXform/tools/VBFormDesignToXML/index.html
- Text 不帶 $、Caption/ToolTipText 帶 $ 同表單範例：http://www.vbaccelerator.com/home/vb/Code/Libraries/Shell_Projects/Registering_File_Associations/VB6_Startup_Demonstration_zip_frmStartupDemo_frm.html
- 真 VBP 欄位與 IconForm/Startup 引號表單名：https://fileformats.archiveteam.org/wiki/VisualBasic_project ；https://forums.codeguru.com/showthread.php?499212-RESOLVED-getting-the-vbp-filename-in-a-vb-project&p=1950084

## 檔案

- `vb_decoder_v27_c.patch` — 主程式 patch（未套用主程式）
- `vb1_decoder.py` — 修改後副本；`backup_v26_decoder.py` — 基線
- `apply_edits.py` / `apply_edits2.py` / `apply_edits3.py` — 副本套用腳本（依序）
- `strict_checker_v27.py`（`apply_strict_edits.py` 由 v26 擴項）
- `export_validate_v27.py` / `export_validate_v27.json` / `.log` / `exports_v27/`（67 支）
- `strict_v27_on_v26_exports.json` / `.log` — 舊匯出被新檢查抓的量化
- `test_ide_v27.py` — 單元+負例 58 項
- `test_decoder_v27copy.py` / `.log` — 既有測試副本版 254 ALL PASS
- `audit_v26_exports.py` / `audit_v26.log` / `audit2.py` / `audit2.log` / `audit3.py` — 逐欄稽核

整合注意：(1) 主測試 3 處 Shortcut 預期同步更新；
(2) `_fp_shortcut_name` 36–75 重新標示影響 GUI/報告顯示；
(3) strict checker 建議以 v27 取代 v26（CLSID 更正）；
(4) IDE 實開仍未測，整合報告不得宣稱可開已證實。
