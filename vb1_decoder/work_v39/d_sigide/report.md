# VB 解碼器第三十九輪 D 路報告（簽名／Declare／IDE／WinLite）

基底：v38 整合版主程式（`backup_v38_decoder.py`，SHA-256
`ec398775f190bfab16b67608265d4a73c89ca638903b73e304c6efe12330090a`）。
所有修改只在 `work_v39/d_sigide/vb1_decoder.py`，未動主目錄原檔；
交付 `patch_decoder.diff`（8 hunks，相對 v38，套回備份逐位元一致已驗證）。
樣本／runtime 只靜態分析，未執行；競品只學公開宣稱。
**IDE 實開未測**（本機無 VB3/VB6 IDE），格式對齊不宣稱 IDE 可開。

## 量化總表（同分母）

| 指標 | v38 基線 | 本輪 | 差 |
|---|---|---|---|
| 完整簽名證實（sig34） | 4,188/4,228＝99.05% | **4,188/4,228＝99.05%** | 0（證實層無新證據可升級，見 §1） |
| 完整簽名含任一推定 either4 | 4,188/4,228＝99.05% | **4,199/4,228＝99.31%** | **+11**（孤兒 frame4 事件形狀推定） |
| 未完整 | 40 | 40（證實口徑）；含推定剩 29 | −11 推定 |
| 敘述／還原／desync（sig34） | 77,228／77,098／0 | 77,228／77,098／0 | 不變 |
| Declare 型別證實（declare99） | 692/1,494＝46.32% | 692/1,494＝46.32% | 不變（天花板再查證，§2） |
| Declare 含 transfer 推定 | 1,494/1,494＝100% | 1,494/1,494＝100% | 不變 |
| 匯出 strict（298 支） | 2,288,826/2,288,853（失敗 27） | **2,289,023/2,289,045（失敗 22，僅 TabIndex）** | 同名 5 專案修復；分母 +192 為合併後 FRM 檢查項增加 |
| WinLite | 僅偵測 | 僅偵測（新家族全否證，§4） | 否證擴充 |

## 1. 完整簽名未完整 40 支再攻

逐類普查（`gt_census_v39.py/json/log`、`gt_orphan_access.py/log`、
`gt_orphan_shape.py`、`gt_single_marker.py`、`analyze_orphans.py`）：

- **孤兒事件處理器 30 支**（CardsMore25 11、FootBall10 16、
  GroceryManager202 frmGroceryManager_Proc18、HANGEM 1、AMAZONS 1）：
  本體參數存取 29/30 全無（Editorform_Proc0 arg1 僅 LOAD_LOCAL_FAR
  整數比較，形狀不唯一）；descriptor w4/w5/w6 旗標事件／一般程序
  分布重疊（w6hi=8：事件 98／非事件 42），無綁定證據，**證實層
  維持未解，不以形狀升級證實**。
  推定層新增：表單段孤兒（無事件綁定／無呼叫點）Sub frame4
  事件形狀推定 Integer。GT：綁定事件 frame4 型別 Integer
  **468/468**；表單段 tile 證實一般程序無呼叫 frame4 為
  Integer 15／Single 1（假陽性風險明標）。套用 +11 支
  （CardsMore25 8、HANGEM 1、AMAZONS 1、GroceryManager202 1），
  either4 4,188→4,199。frame8 形狀表含 (String,Integer) 不唯一、
  frame16 三形狀（169/23/5）、frame20 兩形狀（46/6）皆不採。
- **GroceryManager202 7 支**（seg4_Proc2/13/22/32/40/45/46）：
  未證實槽以 LOAD_LOCAL_LONG 轉傳 VmxGet/VmxPut 等 Declare
  Any 位置，呼叫端為全域 UDT 變數／欄位位址（LOAD_GLOBAL_ADDR_B）。
  參數實為 UDT ByRef，型別名不在 exe 內；Declare donor 型別亦
  Any 推定。**無新證據，維持未解**（不以 Any 冒充完整簽名）。
- **Spades27 seg5_Proc19 arg2**：placeholder 描述子、無存取；
  caller LOAD_LOCAL_ADDR_C 本地 Integer 變數。GT 分段呼叫點
  Integer ByRef 187／Variant ByRef 12（本地 Integer 存取形），
  placeholder tag 證實槽分布 Integer 10／Variant 0（variant_
  placeholder 1），證據不足以證實，維持未解。
- **Spades27 frmAbout_Proc6/7 arg1**：本體 LOAD_DESC_CURRENCY_B
  + LONG_DIV/LONG_MOD，槽寬 4；caller 本地 Long 變數位址。
  同存取形證實槽僅 Long ByVal 1（GradeBook302 seg4_Proc8），
  v38 已解 3 支同形靠 caller 值形定案 Long；本 2 支 caller
  僅位址形、無 Long ByVal/ByRef 判別 GT（同形證實例 0），
  維持未解。
- **新 caller marker（證實層，通用）**：`LOAD_LOCAL_ADDR_C` +
  caller Single 區域變數存取形（operand 全段存取含 Single
  typed 且無衝突型別）⇒ Single ByVal。GT 分段呼叫點 proc 內／
  segment 內兩口徑皆 **22/22**（`gt_single_marker.py`）。
  sig34 未完整槽無此形，量化不變；供盲測／未來語料。
  Integer/Variant 本地變數同形歧義（187/12）不分類。

## 2. Declare／Alias 天花板再查證（無新證據不動）

`declare_census.py/json/log`（declare99 同分母全盤點）：
pool 1,494、typed **692/1,494＝46.32%**、untyped 802 分類：
**無呼叫點 727**、有呼叫但位置 Any 71、有呼叫無 arg_types 4。
typed 692 全有呼叫點（692/692，含 zeroarg 77）。
位置型別／等級：Integer 強推定 1,122、String 推定 567、
Any 推定 161、Long 證實 92、Long 推定 26。
結論：未 typed 者型別不在 exe 內（無呼叫點或 Any/UDT 位置），
46.32% 為天花板維持；transfer 推定 802（來源 D487/A125/C81/
B67/E29/F13）含推定 100% 分開計。
Alias：`alias_stored=False` 1,494/1,494，池記錄無第二名欄；
`alias_inferred_vb_name` 43/1,494 為 VB1 donor 推定，不渲染
Alias 子句。本輪無新格式證據，不擴充。

## 3. IDE 可開證據深化（匯出 strict 失敗 27 逐類）

### 3.1 表單／模組同名 5 專案：根因修復（實質修正）

根因：表單程式模組跨多 code segment（編譯器拆段），舊匯出
只配第一段、其餘另開同名 BAS。證據（`analyze_modules5.py/log`）：
同名＋is_form＋同 rcdata_id 多段——3DXWord124 XView seg7/8/9
rcdata4、RUMMY500 Main seg7/8 rcdata6、davedude Main seg6/7/8
rcdata3、TAROPRO Taropro seg5/6 rcdata4（另未命名 seg8/9
rcdata12）、WEBMANIA mdiMain seg5/6 rcdata4＋frmForm seg7/8
rcdata6。VB 專案內模組名唯一，同名多段必為同一模組拆段。

修正（`_exp_merge_modules`）：同 rcdata_id（VB2/3）／同名
is_form（VB1）表單模組全段合併入 FRM；未配對同恢復名標準
模組合併單一 BAS。生成名 ProcN 跨段碰撞以 `_segN` 後綴改名
並 remap 該段內引用（跨段同名引用歧義原即存在，明標）；
(init) 串接、Declare 簽名去重。form_files 新增
merged_segments 揭露。

5 專案驗證（`test_export5.py`、`exports5_after.json/log`）：
strict 全過——3DXWord124 3,669/3,669、RUMMY500 15,672/15,672、
davedude 17,524/17,524、TAROPRO 13,157/13,157、WEBMANIA
52,174/52,174；roundtrip 全過；form_module_same_name 風險
6 項→0。TAROPRO 未命名拆段 Module6.BAS 亦併入 Form12.FRM。
TAMAGO（rcdata20 表單拆 9 段，Module4–11.BAS）同法合併，
見全 298 量化。WinBattleship（VB1，模組名未恢復、配對失敗，
Module5/6/7.BAS 各含 Start_Click）未解明標。

全 298 支重匯出（`export_validate_v39.py/json/log`，strict
v38 checker 同口徑、errors []）：strict **2,289,023/2,289,045**
（181 種，失敗僅 frm_tabindex_unique 2,017/2,039＝22 檔；
proj_form_module_name_unique 293/298→**298/298**）、roundtrip
**296,129/296,151**（94 種，失敗同 22）。分母較 v38 +192/+47：
拆段程式碼併入 FRM 後逐行/逐檔檢查項增加，非灌分（失敗數
27→22）。與 v38 逐專案對照：僅 6 專案改變（同名 5 專案
strict 錯誤清空、BAS 5→3/3→2/4→2/3→1/3→1；TAMAGO BAS
10→2），其餘 292 專案 strict_errors 不變、無退步。
IDE 風險盤點 55→**49**（form_module_same_name 6→0；餘
tabindex_dup 28、passwordchar_unquoted 10、contextual_name 9、
form_control_same_name 1、proc_control_same_name 1）。

### 3.2 TabIndex 同容器重複 22 檔／28 組：原版值證明

原版值證明（`tabindex_proof.py/json/log`）：匯出 FRM TabIndex
多重集 vs 二進位解析（appearance.props 原始 prop id，依 runtime
類別 propmap 取 TabIndex 槽）——**完全一致 15/22 檔**；另
BONDS add（11×2、9×2）、VB_GS2（10×2）、FONTPRT2（255×3）
重複值本身在二進位解析中精確重現（僅 VBX 控制項槽位不在
標準 propmap 表內致多重集缺項），合計 **18/22 檔重複值證實
為原版值**；WMORTPRO DesktopF 35×5 中二進位標準類別證實
35×3（餘 2 為 VBX）；BONDS Graph、ARCHIVER LaunchPad、
WMDREDIT List 重複控制項為 VBX 類別（SSPanel/SSOption 等），
本法未證實明標。
原版值保留不重編號（改值破壞原版語意），IDE 載入容忍度
未測，風險盤點維持。FONTPRT2 TabIndex=255 三控制項＋缺號
11/12/13、其餘多為序號一組重複＋一號缺漏，與原版 IDE
刪除／搬移未重編號一致（推定明標）。

### 3.3 其他 IDE 風險

passwordchar_unquoted（davedude ID.FRM、WEBMANIA frmDirec/
frmSetup 等）維持盤點；**IDE 實開未測**不宣稱可開。

## 4. WinLite token 文法再試（全否證）

`winlite_probe_v39.py/log`，判準消耗全部輸入（容許尾 ≤16B）
且輸出恰等 declared（seg2 14,837→24,128、seg3 6,104→52,668）：

- KWAJ method3 LZ+Huffman 文法重用（解碼器已驗證 `_ms_lzhuff`）：
  exact 長度 0/17×2 segment。
- LZH/ARJ static Huffman 參數網格（NC 510/512 × NP 14–17
  lh4/5/6/7・ARJ NP16 × offset 0–16）：exact **0/204×2**，
  全組合表頭驗證失敗（自寫解碼器無真 lh6/ARJ 樣本驗證，
  否證強度受限明標）。
- LZW 家族（Unix compress .Z block/non-block maxbits 12–16、
  GIF LZW、ARC crunch 形 MSB、offset 0–16）：exact **0/221×2**，
  全組合早期碼越界。
- 統計：seg2 lag2 相等率 2.33% 仍唯一異常（lag12 0.66% 次之）、
  熵 7.95、mod2/3/4 類別熵／均值無差異；seg3 lag3 8.33%、
  lag26 10.63%、尾段 `01 07 06` 週期重複 7 次。文法仍未解。
- 未測明標：PKZIP Reduce（unzip COPYRIGHT_CLEAN 不支援、
  自寫無驗證樣本）、LZH lh1 adaptive Huffman、DIET。
- `winlite_layout` blocker 已同步本輪否證，維持僅偵測。
  loader/Armor 僅靜態盤點，不模擬解密、不執行。
  公開文件（Rosenthal WinLite 說明）僅稱 standard public
  domain LZ77 sliding dictionary，無 token 規格。

## 5. 測試

- `test_ide_v39.py`：**12 PASS／0 FAIL**（模組合併改名/remap/
  init/Declare 去重、Single marker 三形、WinLite blocker）。
- `test_decoder_v39.py`（主目錄 test_decoder.py 複本，載入本路工作副本）：**254 PASS／ALL PASS**，與 v38 C 路 log 同數。
- patch 套用驗證：`verify/` 套回備份與工作副本逐位元一致。
- Windows 真機 GUI 未測；IDE 實開未測。

## 6. 未解／推定／跳過

- 完整簽名證實未完整 40 支維持（孤兒 30、Grocery UDT 7、
  Spades 3）；推定層 +11 後含推定剩 29。
- Declare 證實天花板 46.32%、Alias 未存格式證據維持。
- TabIndex 重複／PasswordChar 未加引號 IDE 容忍度未解；
  WinBattleship VB1 表單配對未解。
- WinLite 文法未解僅偵測；Reduce/lh1/DIET 未測。
- **IDE 實開未測**；Windows 真機 GUI 未測。

## 7. 檔案

`vb1_decoder.py`（工作副本）、`backup_v38_decoder.py`、
`patch_decoder.diff`、`quant_sig.py`、`quant_before/after.json/log`、
`gt_census_v39.py/json/log`、`gt_orphan_access.py/log`、
`gt_orphan_shape.py`、`gt_single_marker.py`、`gt_currency.py`、
`analyze_orphans.py/log`、`orphans.json`、
`analyze_modules5.py/log`、`modules5.json`、
`declare_census.py/json/log`、`test_export5.py`、
`exports5_after.json/log`、`exports5_after/`、
`export_validate_v39.py/json/log`、`exports_v39/`、
`tabindex_proof.py/json/log`、`winlite_probe_v39.py/log`、
`test_ide_v39.py`、`verify/`。
