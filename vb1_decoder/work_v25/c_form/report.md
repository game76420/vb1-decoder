# VB 解碼器第二十五輪 C 路：表單預覽九維度

## 結論

- 只在 `work_v25/c_form/` 修改副本；主程式未改。主程式與 `work_v25/backup_v24_*.py` SHA-256 相同：decoder `8443380405674c16a52fd2c68882382d54884b896d419abc48d42097a0ca8864`、GUI `98264e056e39a5f5c6a62e655abee3ee310a38bdcb176ad0cabd51e9e8095cba`。
- 副本修後 SHA-256：decoder `322f84bdc28dfb21af224bd11129b8392b85c53555fb2232ea05f4c364be28cf`、GUI `bdfe4bdd290dfb9cdae57da280748043fc055c419c8edef23af48f9a25f8fcdd`。
- 92 支同分母、同量測鏡像：九維等權證實 **56.00% → 57.74%（+1.74pp）**，覆蓋維持 **99.91%**；pooled 證實 **59.58% → 61.80%**。
- 實質上升只來自顏色與邊框：color_render 證實 **9,525 → 9,997（+472）**；border_render **6,809 → 8,052（+1,243）**。其餘七維 headline 不變，不灌分。
- 重疊對 all92 維持 **2,062**，未找到可安全修的真幾何錯誤；分類顯示主體為設計疊放。文字溢出維持 **222/6,264 = 3.54%**，根因以設計裁切、窄控制項、runtime 文字與字族替代度量差異為主，未縮字或改口徑壓低。
- 樣本、runtime、VBX 全程只靜態分析，未執行原版 exe/dll/VBX；未打包、未上傳。截圖為 Xvfb，非 Windows 真機。

## 基線口徑說明

v24 報告的 55.90% 是 v24 C 路 `pkg_after` 的數字；本輪 patch 基線是整合後主程式備份 `work_v25/backup_v24_*.py`，兩者 SHA 不同。以本輪同一 `measure_v25.py` 鏡像量修前基線為 **56.00%**：

- coord/size 證實各比 v24 C 路多 20（11,302 → 11,322），屬本輪前已整合的其他修正，非本輪成果。
- color_render 修前 9,525，比 v24 C 路 9,457 多 68；其中 SSRibbon BackColor stored 已證實且 GUI 已使用、v24 量測鏡像漏列 `COLOR_USED`，本輪修前/修後同表更正，報告分開揭露，不把鏡像漏列全算成本輪程式修正。
- 本輪修前/修後使用同一鏡像、同一 92 支、同一分母；counters 完全相同：表單 760、instances 14,080、visual 11,412、menus 2,532、pictures 1,327。
- 量測使用 `USE_CACHE=1` 的報告骨架快取（複製 v24 `report_cache` 92 份到本目錄）；`form_preview_data()` 仍以修前/修後各自 GUI 重解析 exe 表單串流。修前 320.8 秒、修後 365.2 秒。

## 九維度結果（92 支）

| 維度 | 分母 | 修前證實 | 修後證實 | 推定修前→修後 | 未解 |
|---|---:|---:|---:|---:|---:|
| coord_control | 11,412 | 11,322（99.21%） | 11,322（99.21%） | 74 → 74 | 16 |
| size_control | 11,412 | 11,322（99.21%） | 11,322（99.21%） | 74 → 74 | 16 |
| caption_control | 7,497 | 6,085（81.17%） | 6,085（81.17%） | 1,412 → 1,412 | 0 |
| color_render | 12,172 | 9,525（78.25%） | 9,997（82.13%） | 2,630 → 2,158 | 17 |
| font_render | 9,116 | 0（0.00%） | 0（0.00%） | 9,112 → 9,112 | 4 |
| border_render | 10,572 | 6,809（64.41%） | 8,052（76.16%） | 3,747 → 2,504 | 16 |
| zorder_instance | 11,412 | 0（0.00%） | 0（0.00%） | 11,396 → 11,396 | 16 |
| picture_mode | 1,327 | 1,085（81.76%） | 1,085（81.76%） | 241 → 241 | 1 |
| menu_render | 2,532 | 0（0.00%） | 0（0.00%） | 2,532 → 2,532 | 0 |
| composite 等權 | — | 56.00% | 57.74% | — | 覆蓋 99.91% |

## 證據與實作

### Runtime 描述子與 VBX MODEL

- 靜態探針確認描述子預設：BackColor `0x80000005`、ForeColor/BorderColor `0x80000008`、Enabled/Visible `-1`、Alignment `0`、Label BackStyle `1`、Shape BackStyle `0`、WordWrap/AutoSize/MultiLine `0`、Menu Checked/Shortcut/WindowList `0`。證據見 `probe_defaults_v25.log`、`probe_common_v25.log`。
- VBX MODEL common 代碼確認 `-4` BackColor、`-5` ForeColor、`-13` Caption、`-14` FontName、`-29` BorderStyle；custom PROPINFO `+8` 為預設值。證據見 `probe_vbx_model_v25.log`、`probe_propinfo_v25.log`。PROPINFO enum 字串解碼不可靠，未引用。
- 系統色 hex 是 Win3.1 標準配色對映；使用者系統配色不同時實際 RGB 可不同。

### 顏色

- 新增 VBX 顏色槽：Label3D、MhCardDeck、Grid、MhThreed、CGroupBox、Spin、VideoSoftElastic、HMeter、MDIChild、Mh3dLabel、vsPrinter、VideoSoftIndexTab；GUI 同步 PicBtn。
- 面板/按鈕類只把 ForeColor 缺存預設黑計預設證實；BackColor 缺存不套 COLOR_WINDOW 白底，因為實際塗色可能被按鈕面覆寫。CommandButton BackColor 缺存 1,382 維持推定。
- Grid、MhCardDeck、vsPrinter、VideoSoftElastic、VideoSoftIndexTab 的底色預設實際套繪，計預設證實；Elastic/IndexTab 使用 custom PROPINFO 預設 `#c0c0c0`/黑。
- 移除 MhCardDeck BackColor18 舊推定覆寫，改正式 color map；stored 計證實、缺存計預設證實。
- color_parse 子指標：證實 10,909 → 11,382；未解 1,232 → 766。color_render approx palette 1,207 → 745，stored inferred used 20 → 10。
- Image 無 BackColor 屬性，GUI 改透明底，不再誤填 `#e8e8e8`；但 headline 仍不把透明近似計證實，Image 仍在推定桶。

### 邊框與斜邊

- 新增 VBX BorderStyle：Grid、GRAPH、MMControl、ImageMan、vsPrinter（common `-29`，預設 1）；MDIChild（custom 預設 2）、Mh3dLabel/MhInput（custom 預設 0）。
- 新增 bevel/border-state 欄位：SSPanel BevelOuter/Inner/Width/BorderWidth/Outline、SSCommand BevelWidth/Outline、SSRibbon BevelWidth/Outline、SSFrame ShadowStyle、Label3D BorderState/Thickness、VideoSoftElastic BevelInner/Outer/BorderWidth。
- GUI 依有效值繪製：SSPanel Outer 0 無斜邊、1 內凹、2 凸起，Inner 非 0 補內圈；SSFrame ShadowStyle 0 單框、非 0 雙框；Label3D BorderState 1 畫邊框；SSRibbon/SSCommand Outline 0 不畫外框/斜邊；Elastic 依 Outer/Inner 畫斜邊；Grid/GRAPH/MMControl/ImageMan/MhInput/vsPrinter/Mh3dLabel/MDIChild BorderStyle 0 無框。
- 量化視覺缺陷：SSPanel BevelOuter stored 0/1 共 354 例舊版誤畫凸起；Label3D BorderState=1 共 42 例舊版不畫邊框；SSRibbon Outline=0 共 55 例舊版仍畫斜邊；SSFrame ShadowStyle 缺存預設 0 共 26 例舊版誤畫雙框。
- border_parse 子指標：證實 6,810 → 8,053；border_render bevel effective value used 新增 1,208，BorderStyle default/stored 新增 35，合計 +1,243。
- CommandButton、Frame、ListBox、ComboBox、捲軸等無 BorderStyle 屬性的固定 Windows chrome 維持推定，不因「無屬性可變」晉級。

### 對齊、Visible/Enabled、BackStyle、Menu 子指標

- Alignment 擴充 Label/TextBox/CheckBox/OptionButton 與多個 VBX；stored 證實、缺存預設證實。Label/TextBox 子指標分母 4,902，證實 1,312 → 4,901（99.98%），未解 1。CheckBox/OptionButton Alignment=1 改右置方框/圓圈。
- Enabled/Visible 缺存且文法走完改預設證實。visible_parse 證實 940 → 13,848/13,944；enabled_parse 369 → 13,586/13,944。runtime 不可見類別覆寫仍優先。
- WordWrap/AutoSize/MultiLine 缺存改預設證實；BackStyle 新增 default/source，Label 預設 1、Shape 預設 0。
- Menu Visible/Enabled/Checked/Shortcut 新增 confidence；menu_visible 與 menu_enabled 子指標各 2,532/2,532 證實（stored + 描述子預設）。但 menu_render headline 維持推定，因為階層 pop 演算法、Win3.1 chrome 與 dropdown 繪製仍是近似。

## 維持推定的維度

- Caption：推定 1,412。VB1 一律儲存 caption，VB2/VB3 才大量缺存；缺存可能是空字串、舊預設名或 runtime 設定。SSPanel absent-empty 341、Label absent 839 等證據不足，維持推定。見 `caption_census_v25.log`。
- Font：parsed font 2,225、無 parsed font 6,887。FontName common `-14` 已確認，但缺存字族/大小預設未定案；GUI 字族替代仍近似，font_render 維持 0% 證實。font_name_parse 證實 2,225/9,116，font_style_parse 證實 2,223/9,116。
- Z-order：無顯式設計時 ZOrder 屬性，只有 ZOrder 方法；記錄序＝繪製序維持推定。父子關係不拿來灌同層 z-order。
- Picture：form icon fit 213、SSRibbon crop 16、DragIcon inset 12 維持推定；系統圖示尺寸/ICO 選圖與 SSRibbon parse-fail 群證據不足。
- Coord/size：推定 74、未解 16，主要是 VBX grammar 未走完；未硬猜型別表。

## 重疊分類

all92 clean drawn 分母 9,931，重疊對 2,062，修後不變：

| 分類 | 對數 | 判讀 |
|---|---:|---|
| A ancestor-descendant | 1,209 | 設計包含 |
| B container contains | 330 | 容器包含 |
| E1 decor contains | 151 | 裝飾包含 |
| J transparent label | 101 | 透明標籤疊放 |
| I Line/Shape bbox | 86 | 線/形狀外框交疊 |
| E2 decor overlap | 110 | 裝飾交疊 |
| F interactive candidate | 60 | 多為牌組瀑布疊牌，設計疊放 |
| C same-rect stacked | 13 | 同矩形疊頁/替代控制項，設計疊放 |
| H nonvisual involved | 2 | vsPrinter 與 Elastic；不猜隱藏 |
| G other | 1 | 未找到真錯誤證據 |

all126 重疊 2,892、all166 重疊 3,874，皆與 v24 analyze 同口徑相同。結論：不降重疊數是誠實結果；未改口徑、未隱藏控制項。

## 文字溢出根因

- all92：222/6,264 = 3.54%；all126：311/9,540 = 3.26%；all166：354/12,383 = 2.86%，修後不變。
- all92 類別：Label 111、CheckBox 83、OptionButton 14、SSCommand 10、SSPanel 2、CommandButton 2。
- 樣本集中：BioBase 78、MultiLabel 32、WindowsMailManager 25、Subliminal 10、SimpleLauncher 10。
- 字型來源：default 8.25pt 147、parsed 75；ratio `<=1.1` 99、`1.1–1.5` 13、`1.5–2` 7、`>2` 103。
- 判讀：主體是設計裁切、窄 CheckBox、runtime 設定文字、字族替代度量差異；GUI 已換行/單行裁切，不溢出框外。未縮字、未改模型灌低溢出率。

## 截圖（Xvfb，逐張分開）

- DBLMATCH `Double_Match` 修前：`screenshots/dblmatch_double_match_before.png`；修後：`screenshots/dblmatch_double_match_after.png`。親看確認修後 Image 透明底透出灰色面板，不再有舊版淺灰磚格；SSRibbon Outline=0 斜邊移除，畫面無破圖。
- GroceryManager `Frm_Register` 修前：`screenshots/grocery_frm_register_before.png`；修後：`screenshots/grocery_frm_register_after.png`。親看確認 Label3D BorderState=1 的邊框在修後出現，表單版面未移位。
- 非 Windows 真機；真機字型、系統色與 VBX 實際塗色仍待驗證。

## 驗證

- `py_compile`：pkg_after decoder/GUI 通過。
- 合成串流：`synthetic_v25.py` 16 PASS / 0 FAIL，涵蓋 SSCommand/SSPanel/Label3D/Grid/Elastic/MhCardDeck/Label/Shape/TextBox/Menu。
- Apply 重現性：自 `work_v25/backup_v24_*.py` 複製到 `apply_check/` 執行 `apply_patch_v25c.py`，產出與 `pkg_after` 逐位元組相同。
- 共用段 AST：修後 decoder/GUI common `_fp_*`/`_FP_*` 67 個，差異 3 個既有函數（`_fp_parse_control_stream`、`_fp_parse_vb1_form`、`_fp_parse_vb23_record_list`）；GUI only 2 個既有（`_fp_finish_control`、`_fp_picture_png`）。本輪新增 `_FP_BEVEL_MAP`、`_FP_COLOR_DEFAULT_CUSTOM` 兩檔同步。
- 量測：`preview_before_92.json`、`preview_after_92.json`、`measure_compare_v25.log`；collect/analyze：`rows_after.pkl`、`analyze_after.json`、`analyze_after.log`。
- 回歸測試（副本模組預載，測試檔未改）：
  - `test_decoder.py`：252 PASS / 2 FAIL。2 FAIL 是舊斷言預期 Enabled/Visible 缺存 confidence 為「推定」，本輪依描述子證據改「預設證實」；值本身正確，整合時需同步更新測試斷言。
  - `test_samples.py`：215 PASS / 0 FAIL，ALL PASS。
  - `test_gui.py`（Xvfb）：86 PASS / 0 FAIL。

## 產出

- Patch：`patch_decoder.diff`（對 `work_v25/backup_v24_decoder.py`）、`patch_gui.diff`（對 `work_v25/backup_v24_gui.py`）。
- 套用腳本：`apply_patch_v25c.py`；量測鏡像：`measure_v25.py`；收集/分析：`collect_v25.py`、`analyze_v25.py`。
- 探針與普查：`probe_defaults_v25.log`、`probe_common_v25.log`、`probe_propinfo_v25.log`、`probe_vbx_model_v25.log`、`caption_census_v25.log`、`candidate_census_v25.log`、`breakdown_v25.log`。
- 未解：caption 缺存語意、font 缺存字族/大小、z-order 顯式證據、menu chrome、form icon 模式、coord/size grammar 未走完 74+16、CommandButton/面板底色塗色語意、CGroupBox ForeColor 型別、SSDir/SSFile/SSDrive 顏色與邊框、Mh3dButn/MhCommand parse-fail 群。
