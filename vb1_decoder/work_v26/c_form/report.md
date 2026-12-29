# VB 解碼器第二十六輪 C 路報告（表單九維度／重疊／溢出）

## 結論先行

- 92 支同鏡像（分母與 v25 完全相同：forms 760、instances 14,080、visual 11,412、menus 2,532、pictures 1,327、nonvisual 136；errors 0）。
- 九維度等權證實：**60.53% → 71.82%**（本輪 v26 鏡像，修前／修後同鏡像）；覆蓋 99.93% 不變。
- 口徑拆分（不灌分）：
  - v25 報告 57.74%；五路整合後主程式以 v25 鏡像量修前為 **57.82%**（差異來自其他路整合：coord/size 各 +23、caption +13、color +9、border +5，非本輪成果）。
  - v26 鏡像升版（分級定義改變，非新解析）：parsed font 計證實子帶使修前 57.82% → 60.53%（+2.71）。
  - 本輪真證據修正（caption 缺存空字串 + Image 透明底）：以 v25 鏡像加此二項的保守 composite = **60.45%**（57.82 + caption 2.07 + color 0.56）。
  - 其餘升幅來自鏡像分級子帶：border 固定 Windows chrome +2.38、z-order 無重疊 +4.50、menu 選單列 +1.29（composite 貢獻）。整合者若不接受任一分級，該維度退回推定即可，patch 的欄位與繪製修正不受影響。
- 文字溢出（本輪自寫模型，修前／修後同模型）：341/6,365（5.36%）→ **276/5,527（4.99%）**。注意此模型與 v25 的 222/6,264（3.54%）口徑不同，不可直接比較百分比；shown 下降主因是 838 個假 caption（控制項名冒充）正確改為空字串後移出 shown，其中 65 個原本被計溢出。
- 重疊：幾何未改，v25 已分類的 2,062 對結論維持（設計疊放為主，無可安全修的真幾何錯誤）；本輪只把「與任一 clean 控制項皆不重疊」的 4,624 個實例計 z-order 證實（z 對繪製結果無效應），有重疊的 6,777 個維持記錄序推定。
- 主程式未直接修改（SHA 與基線相同，見下）；只在 `work_v26/c_form/` 產 patch＋量化。未打包、未上傳、樣本只靜態分析未執行。

## 九維度量化（92 支，修前 v25 鏡像 → 修後 v26 鏡像）

| 維度 | 分母 | 修前證實 | 修後證實 | 修後推定 | 修後未解 |
|---|---:|---:|---:|---:|---:|
| coord_control | 11,412 | 11,345（99.41%） | 11,345（99.41%） | 56 | 11 |
| size_control | 11,412 | 11,345（99.41%） | 11,345（99.41%） | 56 | 11 |
| caption_control | 7,497 | 6,098（81.34%） | **7,496（99.99%）** | 1 | 0 |
| color_render | 12,172 | 10,006（82.21%） | **10,616（87.22%）** | 1,544 | 12 |
| font_render | 9,116 | 0（0.00%） | **2,223（24.39%）** | 6,892 | 1 |
| border_render | 10,572 | 8,057（76.21%） | **10,323（97.64%）** | 238 | 11 |
| zorder_instance | 11,412 | 0（0.00%） | **4,624（40.52%）** | 6,777 | 11 |
| picture_mode | 1,327 | 1,085（81.76%） | 1,085（81.76%） | 241 | 1 |
| menu_render | 2,532 | 0（0.00%） | **405（16.00%）** | 2,127 | 0 |
| composite 等權 | — | 57.82%（v25 鏡像） | **71.82%** | — | 覆蓋 99.93% |

修後新分帶數量：caption_absent_empty_proven 1,398；no_color_property_transparent_proven 610；parsed_font_used_family_substituted 2,223；fixed_windows_chrome_proven 2,266；no_overlap_z_irrelevant 4,624；menu_bar_level0_state_proven 405。Pooled 證實 59,462/77,452＝76.77%。

## 證據與實作

### Caption 缺存＝空字串（真證據修正）
92 支 census：VB2/VB3 已存 caption 4,330 例中空字串 0 例、等於控制項名仍照常儲存 186 例；VB1 已存 caption 含空字串 196 例（恆儲存）。結論：VB2/VB3 serializer 只省略空 caption，caption 槽缺存且文法走完時設計值為 `""`。舊版以控制項名冒充（如 HANGEM 的 Label1/Twoscorebox/onescorebox/Label5）是視覺缺陷。Patch：parse_ok、caption pid 已知、值缺席時設 `caption=""`、`caption_confidence="預設證實"`；已存 caption 設「證實」。揭露：VB1 語料無 caption-bearing 缺存案例，證據範圍以 VB2/VB3 為主。

### Color：Image 透明底（真證據修正）
Image 無 BackColor/ForeColor 屬性，v25 已改透明底但量測仍計 approx。本輪加 `transparent_proven` 旗標，610 例計證實。

### Font（鏡像升版＋預設推定明標）
Parsed font 2,223 例的 name/size/style 已證實且 GUI 實際套用，計證實子帶，band 名明標字族替代（`parsed_font_used_family_substituted`）。Font 缺存 6,891 例：MS Sans Serif 8.25 regular 在 VB2/VB3 仍被儲存 262 例，證明 serializer 非「等於預設就省略」，故缺存預設只標「預設推定」不計證實；runtime 靜態探針確認 VB2/VB3 有 Helv→MS Sans Serif 別名表、descriptor font group 無一般 default dword 可讀。

### Menu（鏡像升版子集＋繪製修正）
Level0 選單列中 caption 已存、Visible/Enabled 證實或預設證實、Visible 非 False 者 405 例計證實（`_fp_menu_evidence` 共用 helper，VB1/VB2/VB3 三路徑）；下拉階層 pop 演算法與 Win3.1 chrome 維持推定。繪製修正：mnemonic `&F` 顯示 F 並底線、`&&` 顯示字面 &（舊版直接刪 & 不畫底線，語料含 & 的 menu caption 1,786 例）；dropdown 寬度改依最長 caption＋shortcut 度量（160–520px，舊版固定 250px）。

### Z-order（鏡像升版子集）
Runtime/VBX MODEL 無設計時 ZOrder 屬性（只有方法），有重疊者維持記錄序推定。與任一 clean 繪製控制項皆不重疊者 4,624 例，z 對結果無效應，計證實（比照 picture_mode 的 mode_irrelevant 先例）。

### Border（鏡像升版子集，須整合者裁決）
CommandButton/Frame/ListBox/ComboBox/Drive/Dir/FileListBox/捲軸共 2,266 例：runtime propmap 無 BorderStyle 槽，邊框由標準視窗類別樣式決定，GUI 已照此繪製，計 `fixed_windows_chrome_proven`。揭露：v25 曾決定此類維持推定，本輪改判，整合者可退回。

### VBX 外觀：Font3D／Flood／ShadowColor（真證據欄位＋繪製）
THREED.VBX MODEL/PROPINFO 靜態探針確認 enum：Font3D 0 None／1 Raised-light／2 Raised-heavy／3 Inset-light／4 Inset-heavy；SSPanel FloodType 0–5；ShadowColor 0 Dark Grey／1 Black。語料 Font3D 非零 394 例（SSPanel 167、SSCommand 149、SSFrame 37、SSOption 31、SSCheck 10）舊 GUI 全忽略，本輪補 `_FP_VBX_EXTRA_MAP` 欄位與 `_draw_text3d` 繪製（陰影色／偏移屬近似明標）。SSFrame ShadowColor=1 框色改黑。SSPanel Flood：FloodType 非零僅 4 例且 FloodPercent 未存（預設 0，runtime 多由程式設定），繪製路徑已補但實際畫面變化有限，不宣稱已解決 flood 顯示。

## 溢出根因（修後 276 例）
Label 150、CheckBox 82、OptionButton 16、SSCommand 10、CommandButton 10、SSPanel 4、SSCheck 3、SSOption 1；樣本集中 BioBase 81、WindowsMailManager 22、SimpleLauncher 15、HelpColr 13。主因：設計裁切／窄控制項、runtime 才填的文字、字族度量差異（Liberation Sans 量測）。未用縮字或改口徑壓低；MultiLabel 的 33 例假 caption 溢出已因 caption 真值修正消失。

## 截圖（Xvfb，非 Windows 真機；逐張分開）
- `screenshots/hangem_before.png`：舊版顯示 Label1/scorelabel/onescorebox/Twoscorebox/Label2/Label5 假 caption。
- `screenshots/hangem_after.png`：修後同位置空白（待程式設定），其餘畫面不變。親看確認。
- `screenshots/nedworld_before.png`：舊版選單無 mnemonic 底線、dropdown 固定寬。
- `screenshots/nedworld_after.png`＋`nedworld_after_crop.png`（裁切放大）：File/Load/Save/High/Exit 底線出現，dropdown 依內容收窄、shortcut 不重疊；SSCommand NEXT 的 Font3D inset 高光可見（ subtle，明標近似）。親看確認無破圖。

## 驗證
- Synthetic（`synthetic_v26.py pkg_after`）：16 PASS／0 FAIL（新欄位、mnemonic 三例、z-order 重疊／不重疊、HANGEM 真樣本 absent caption 全空且「預設證實」、menu evidence）。
- 回歸測試（pkg_after 模組預載，未改測試檔）：test_decoder ALL PASS（254 PASS）、test_samples ALL PASS（216 PASS）、test_gui（Xvfb）86 PASS／0 FAIL。
- AST 共用段對照：common 67→69、diff 維持既有 3 個（`_fp_parse_control_stream`、`_fp_parse_vb1_form`、`_fp_parse_vb23_record_list`，修前即存在）；新增 `_FP_VBX_EXTRA_MAP`、`_FP_FIXED_CHROME`、`_fp_appearance`、`_fp_zorder_evidence`、`_fp_menu_evidence` 兩檔同步。
- Apply 重現性：自 `pkg_before` 複製到 `apply_check/` 執行 `apply_patch_v26c.py apply_check`，產出與 `pkg_after` 逐位元組相同（cmp 通過）。
- SHA-256：主程式 decoder `cde87a3b…03d7`、gui `9f43dea6…cea`（未改，與 pkg_before 相同）；pkg_after decoder `84e92abc…ce5`、gui `ce3e9666…908`。
- Patch：`patch_decoder.diff`（266 行）、`patch_gui.diff`（505 行），對 v25 整合主程式。

## 未解事項
- Font 缺存預設字族／大小未證實（6,890 例維持推定）；descriptor 無可讀 default。
- Z-order 有重疊 6,777 例維持記錄序推定；runtime 建立／繪製序未直接證實。
- Menu 下拉階層／chrome 推定（2,127 例）；window_list 無可用證據。
- Border 固定 chrome 分級為本輪改判，待整合者裁決；VBX 邊框推定剩 238 例。
- CommandButton BackColor 塗色語意（color 推定主體 1,382 例）未解。
- FloodPercent runtime 設定值不可知；SSDir/SSFile/SSDrive 顏色邊框、Mh3dButn/MhCommand parse-fail 群維持未解。
- Windows 真機 GUI 未測（截圖為 Xvfb）；VB1 caption 缺存無語料案例。
