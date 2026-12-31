# VB 解碼器第四十一輪 B 路報告（VB4 member 真名／簽名）

工作目錄：`work_v41/b_vb4names/`（只改此目錄；樣本與 runtime 只靜態分析、絕不執行；不打包／發布）

## 結論先講

- **IID 身分命名**：舊 11 支 vtable/IID 呼叫 9,160 次中，身分證實 0 → **7,224**、推定 181、未解 1,755（同分母）。
- **描述子歧義**：證實／推定／歧義 835/9/9 → **848/2/3**（分母 853）。
- **事件綁表單**：444/446 → **446/446**（APH 兩支同型表單 cmdOk Click 解開）。
- **member 真名（vtable slot → 屬性／方法名）仍未解**：0/15,823，不猜名；本輪只把「介面身分」證實到類別／表單層級，slot 真名需 runtime seg50 名表與 slot 序對應證據，尚未取得。
- **T 變體 4 支仍未解**（thunk 600/604 不變），但分類證據補強、描述子 6 支由推定升證實。
- GUI 無變更（與 v40 副本逐位元相同），故無 `patch_gui.diff`。

## 量化 before/after（同分母，舊 11 支）

| 項目 | before (v40) | after (v41 B) | 分母 |
|---|---|---|---|
| thunk 解析 | 600 | 600 | 604 |
| wrapper 程序 | 950 | 950 | — |
| 程序簽名證實 | 1,550 | 1,550 | 1,554（含 wrapper） |
| 描述子證實／推定／歧義 | 835/9/9 | **848/2/3** | 853 |
| 事件綁表單 | 444 | **446** | 446 |
| 事件命名證實 | 446 | 446 | 446 |
| 事件參數數吻合 | 442 | 442 | 446 |
| call_far 身分未解 | 0 | 0 | 7,881 |
| vtable/IID 呼叫 | 9,160 | 9,160 | — |
| IID 身分證實／推定／未解 | 0/0/9,160 | **7,224/181/1,755** | 9,160 |
| member 真名證實／推定／未解 | 0/0/15,823 | 0/0/15,823 | 15,823（vtable 9,160＋method 6,663） |
| 表單描述子對應 | — | 56/56 | 56 |
| token／語意證實 | 50,439／49,611 | 不變 | — |
| 偽 Basic 敘述／還原 | 1,232／949 | 不變 | — |

逐支描述子變化：APHVB423 31/0/8 → 37/0/2；SETUP1 49/1/1 → 50/0/1；T1/T2 各 0/4/0 → 3/1/0；其餘不變。
量化明細見 `quant_v41.json`（`quant_v41.py` 以 v40 備份與本輪版同口徑重跑）。

## 證據與作法

### 1. 表單描述子與 IID 身分（新證據鏈）

靜態對照舊 11 支發現：

- 資料段（flags `0x1D50`）中 `[03 00][GUID][ff ff ff ff][70 00]` 記錄即**表單描述子**，數量恰等於表單數（合計 56/56；TDEMO40 的模組描述子尾欄不同、不誤計），GUID 第一 dword 步進 4、與 `_IID_<FORM>` 資源同尾碼。
- 表單描述子 GUID 排序 zip `_IID` 資源 GUID 排序的表單，並以 descriptor link chain 驗證：每條 chain 終點表單的控制項 index 集合包含 chain 內全部 index，11/11 支通過才採用對應（驗證不過不給對應、不猜）。
- 呼叫 IID 身分規則（精確 GUID 對應，證實）：
  - `_IID_<FORM>` 資源 GUID 本身 = `<表單> coclass`（call_this 常用）；
  - 表單描述子 GUID−1 = `<表單> 介面`（call_vtable 標準區）；
  - 表單描述子 GUID 本身偶見（ctltk16）= `<表單> 表單描述子`；
  - 標準控制項介面 `e98916(0x19+8·class_code)-45da-101b-b176-08002b336f60` = `<類別> 介面`，與控制項描述子 GUID `e98916(0x1a+8·class_code)` 差 1（陣列再 +1）；逐支對照「出現的標準 IID ⊆ 表單內類別」成立（APH/SETUP 的 `…1681` 為 class 13 DirListBox，屬既有類別表重複編號，非例外）。
- 同專案尾碼但表單未定者標推定（181 次，全為 TDEMO40 的 `956aae18…`：與模組描述子 `…ae17` 差 +1、與表單描述子 `…ae22`／資源 `…b044` 皆不合，不硬配表單）。
- 未解 1,755 次：null GUID（vt32、arg_bytes=10，1,039 次）、`fcfb3d22-a0fa-1068-a738-08002b3371b5`（537 次，vt 12/16/24/40/44/52/60）、`a4c466b8/a4c46780-499f-101b-bb78-00aa00383cbb`、ctltk16 自訂控制項族（`79b1f92x…`、`ef404e0x…`）。身分無證據、不命名。

渲染改為 `Call base.vtable_XXXX(...) ' IID=… 身分=PictureBox 介面（證實） 方法真名未解`，totals 新增 `iid_identity_*`、`member_name_*`、`member_calls_total`、`form_descriptors(_mapped)`。

### 2. 描述子消歧（link chain → 表單描述子）

`_vb4_match_descriptors` 新增第零輪前：沿 link chain（reloc type2 定段）走到表單描述子者，以（表單, index）唯一對應證實。此法破同型表單 exact-cover 多解（APH dlgAbout/dlgReg 完全同型，舊法歧義 8 支中 6 支解開、事件綁定 444→446），且不依賴 guid_byte，T 變體 GUID 族步進不同（Picture `…161b`、Text `…1625`、Command `…162f`，步進 10 而非標準 8）亦適用（T1/T2 各 3 支升證實）。

剩餘：歧義 3 支 = APH 兩支 Image（link=0 孤兒、同鍵同型表單，無 chain 證據）＋ SETUP1 一支；推定 2 支 = T1/T2 的 tOut（link=0 孤兒、GUID 變體 index 對應）。

### 3. T 變體（仍未解，證據補強）

T1/T2 各 2 支 thunk：endtok `0x14a7`、desc[4]=0、desc[0]=4（與 Click 無參數相符），但 stream 以 runtime oplen DP 解碼後語意絕大多數未知（大支 1,332 token 中證實僅 1），非證實 p-code，不硬解、不計簽名。未解記錄新增 `descriptor_words`/`endtok` 欄與精確 reason，供後續輪次攻 handler `0x14a7` 語意。

### 4. SLTG 名稱 flags 語意更正（不改分類）

`_vb4_typelib_members` 的 `kind` 實為 SLTG 名稱表 flags：`0xffc0`=函式庫／引數名、`0xffe2`=型別名、其餘 bit `0x20`=使用中、bits 6–15=首個使用此名的型別索引。新增 `flags`／`first_type_index` 欄（kind 保留相容、分類邏輯不變，避免總數漂移）。公開成員歸屬型別可由此推進，但成員 dispid／vtable 位置仍未解析，未宣稱真名對應。

### 5. member 真名為何仍未解

runtime VB40016 seg50 有類別／屬性／方法名表與描述子記錄、seg18 有 514 支 dispatch stub（vtable offset 步進 4），但「名表順序 ↔ vtable slot 序」的對應未證實：例如 PictureBox vt80/88/96/104（arg_bytes=8）頻率形似 Left/Top/Width/Height、Label vt44 形似 Caption、CommandButton vt108（arg_bytes=6）形似 Value，皆僅頻率／型別推測，無結構證據，不命名。current-object method（vt688 起、arg_bytes=4）同理。下一輪建議攻 seg50 類別區塊描述子格式與 seg18 handler 的 slot→描述子映射，取得結構證據後再命名。

## 迴歸

- `test_decoder.py`（副本、路徑調整至本目錄）：**254 PASS / ALL PASS**（`regression_decoder.log`）。
- `test_gui.py`（副本、路徑調整）：**72 PASS / 0 FAIL**，UI 測試因無顯示環境 SKIP（`regression_gui.log`）；Windows 真機 GUI 未測。
- `vb1_gui.py` 未改（與 `../backup_v40_gui.py` 逐位元相同），無 `patch_gui.diff`。
- 舊 11 支 token／語意／偽 Basic 總數與 v40 完全一致（見量化表），無退步。

## 產出檔案

- `patch_decoder.diff`（相對 `../backup_v40_decoder.py`，labels `a/vb1_decoder.py`／`b/vb1_decoder.py`，344 行）
- `report.md`（本檔）
- `quant_v41.json`／`quant_v41.py`／`quant_v41.log`
- probe1–16（盤點與證據探針）、`regression_decoder.log`、`regression_gui.log`
- 未打包、未發布、未改上層任何檔案。
