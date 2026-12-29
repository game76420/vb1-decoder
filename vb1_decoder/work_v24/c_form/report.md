# VB 解碼器第二十四輪 C 路（表單預覽）報告

日期：2026-12-30（Asia/Taipei）。基線：v23 備份
`work_v24/backup_v23_decoder.py`（SHA-256 `98ce3212…ecbb`）與
`work_v24/backup_v23_gui.py`（SHA-256 `be7a7cba…bf7a`），與主程式
`vb1_decoder.py`/`vb1_gui.py` 相同；**主程式未改**，只改副本
`work_v24/c_form/pkg_after/`，修前副本 `pkg_before/`。
樣本與 runtime/VBX 只靜態分析，絕不執行原版 exe/dll/VBX。
截圖為 Xvfb 虛擬顯示，**非 Windows 真機**；真機未測。

## 結論先行

1. **邊框維度證實率大幅上升**：九維度量測（92 支，同口徑修前修後重跑）
   `border_render` 證實 14.90% → **64.41%**（分母 10,572 不變），
   九維等權 composite 證實 50.40% → **55.90%**，覆蓋 99.91% 不變。
   其餘八維逐維不變（見下表）。注意：修前 50.40% 已含本輪量測鏡像
   同步（舊鏡像把已證實邊框槽仍計推定，v22 headline 48.61% 因此
   不可直接與本輪修前比；本輪修前修後用同一鏡像、同一分母）。
2. **字型漏讀真 bug 修復**：166 支語料中 props 已解析出 font 值卻被
   appearance 漏讀者 293 例 → 2 例（1 例 vsPrinter 假槽維持未解、
   1 例 Form 垃圾 font 被合理性守衛拒絕，屬誠實修正）；真漏讀
   292 例全數修復。92 支量測 `font_name_present` 2,091 → 2,225。
   `font_render` headline 維持 0% 證實：字型名/大小/樣式解析可證實，
   但字族替代（MS Sans Serif→Tahoma/Arial 等）為推定，不晉級。
3. **重疊對不變、文字溢出模型微升，皆誠實結論**：重疊對 all92
   2,062 → 2,062（繪製集不變，逐類分解後主體為設計疊放/容器包含，
   非幾何錯誤，不以改口徑壓低）。溢出 all92 220/6,264=3.51% →
   222/6,264=3.54%，上升來自 SSPanel 真字型（大於舊預設 8.25pt
   假設）被正確讀入模型，是真值揭示非退步；GUI 端文字以換行/單行
   裁切繪製，不溢框外。
4. **z-order、menu_render 維持推定明標**：runtime propmap 與 VBX
   MODEL 無 ZOrder 設計時屬性（只有 ZOrder 方法），記錄序=繪製序
   無顯式證據，不晉級。選單 caption/Checked/Shortcut 有證實子集，
   但階層 pop 演算法與 Win3.1 chrome 為近似，headline 維持推定。
5. 本輪中途自我糾正一項：初版把 Label `WordWrap=False` 改單行裁切，
   截圖驗證發現 ZANTI Form7 高標籤長段落（WordWrap 未儲存）會被
   砍成單行；查證 WordWrap 只決定 AutoSize 擴展方向、固定尺寸
   標籤恆換行，已回復換行繪製，`word_wrap` 僅解析揭露不作開關。
   TextBox `MultiLine=False` 單行裁切保留（單行文字框不換行）。

## 實質修正（與驗證分開計）

### 1. 字型槽漏讀（解析層，兩檔共用段）

舊 `_FP_FONT_PROP` 只列少數類別，其餘預設讀 prop12；型別表、
runtime propmap 與 VBX MODEL 證實多類 FontName 不在 12，font 值已
循序解析進 `props` 卻被 `_fp_appearance` 漏讀。補齊槽位：
SSPanel16、Grid10、ctCHECK17、ctTIPS6、vsInForm7、DriveListBox16、
DirListBox16、FileListBox23、FXLabel10、Mh3dLabel9。
SSPanel MODEL 序號 11 DragMode、12 DragIcon、13 TabIndex、
15 Caption、16 FontName；舊型別表把 SSPanel12 列 font 為誤指派，
改 pic（DragIcon）。另補 MODEL FontName 型別：Mh3dButn12、
MhCommand12、CGroupBox9、SSCombo14、SSDir14、SSFile14、SSDrive13、
VideoSoftIndexTab13、SSList15。
新增字型值合理性守衛：名稱可印且 0<size<200pt，否則不冒充字型
（166 支有 1 例 Form 垃圾 font 因此被拒，修前誤計 parsed）。
vsPrinter FontName=14 但串流 prop4 為內嵌 blob（被 font 型別誤讀
成含控制字元、size=0 的垃圾 tuple），prop14 型別未定案，不入
字型表，維持未解，不猜。

### 2. 邊框槽與預設證據升級（解析層 + GUI 繪製）

舊 `_FP_BORDER_MAP` 只有 Form34、Label19、TextBox19、
PictureBox36、Image15；Shape13、Line11 未指派，GUI 一律實線。
寫探針靜態解析 VBRUN100/200/300 屬性描述子（不執行 runtime；
`probe_defaults.py/.log`、`probe_border_classes.py/.log`）：
描述子 12B `[name_off u16][type u16][f3 u16][f4 u16][default i32]`，
以類別屬性陣列引用反查 BorderStyle 描述子所屬類別。
BorderStyle 預設定案：Form=2、Label=0、TextBox=1、PictureBox=1
（共通代碼 -29）、Image=0、Shape=1、Line=1。語料儲存值全為
非預設，與稀疏序列化吻合（Label 只存 1、TextBox/PictureBox 只存
0、Image 只存 1、Shape 存 0/6、Line 存 2/3/6）。
新分級：stored+文法走完=證實；stored+文法未走完=推定；
缺存+文法走完=`border_style_default` 預設證實；缺存+文法未走完
=未解。新增 `border_style_default`、`border_style_source`
（stored/default/none）。
GUI 改用有效值（stored 或 default）：Image 預設 0 無框（修舊版
缺存誤畫黑框）、PictureBox/TextBox 預設 1 有框、Label 預設 0；
Shape BorderStyle 0 透明無框、2–5 虛線族；Line 0 不繪、2 虛線、
3 點線、4 點虛、5 雙點虛、1/6 實線。Frame 無 BorderStyle 屬性，
不計證實，維持原繪製。
166 支 Shape/Line stored 值由未解析改 parsed：Line 12 例
（值 3×7、6×3、2×2）、Shape 3 例（0×2、6×1）。
未入表維持未解：MMControl prop1 值 0（11 例）非 BorderStyle；
Grid41/GRAPH14/MDIChild14/ImageMan18/Mh3dLabel28 等 VBX
BorderStyle 槽語料幾乎未儲存（Mh3dLabel stored 1 例值 2）。

### 3. WordWrap / MultiLine 解析與 TextBox 單行裁切

Label WordWrap=30、AutoSize=25；TextBox MultiLine=23（runtime
propmap 序號）。appearance 新增 `word_wrap`、`auto_size`、
`multi_line`：stored 證實（文法走完）/推定（未走完）；缺存+文法
走完判預設 False 推定；不適用類別為 None。Label AutoSize25 補
bool 型別（語料未儲存，防未來樣本解析中斷）。
GUI：TextBox MultiLine=False 單行裁切（舊版誤換行多行），其餘
維持換行；Label 維持恆換行（理由見結論 5）。

## 九維度量化（92 支，修前修後同口徑）

量測腳本 `measure_v24.py`（v16 口徑鏡像同步：border_parse/
border_render 改為 stored 證實或預設證實、且 GUI 實際使用有效值
才計 render 證實；修前修後同一鏡像重跑，分母不變）。
log：`measure_before.log`、`measure_after.log`；
原始結果 `preview_before_92.json`、`preview_after_92.json`。

| 維度 | 分母 | 證實 修前 | 證實 修後 | 推定 修後 | 未解 修後 | 覆蓋 修後 |
|---|---:|---:|---:|---:|---:|---:|
| coord_control | 11,412 | 99.04% | 99.04% | 0.82% | 0.14% | 99.86% |
| size_control | 11,412 | 99.04% | 99.04% | 0.82% | 0.14% | 99.86% |
| caption_control | 7,497 | 81.17% | 81.17% | 18.83% | 0.00% | 100.00% |
| color_render | 12,172 | 77.69% | 77.69% | 22.17% | 0.14% | 99.86% |
| font_render | 9,116 | 0.00% | 0.00% | 99.96% | 0.04% | 99.96% |
| border_render | 10,572 | 14.90% | **64.41%** | 35.44% | 0.15% | 99.85% |
| zorder_instance | 11,412 | 0.00% | 0.00% | 99.86% | 0.14% | 99.86% |
| picture_mode | 1,327 | 81.76% | 81.76% | 18.16% | 0.08% | 99.92% |
| menu_render | 2,532 | 0.00% | 0.00% | 100.00% | 0.00% | 100.00% |
| **composite 等權** | — | **50.40%** | **55.90%** | — | — | **99.91%** |

子指標：`font_name_present` 2,091 → 2,225（+134，92 支）；
表單 760、instances 14,080、visual 11,412 修前修後相同。

## 重疊對與文字溢出（同口徑，92/126/166）

口徑：clean drawn（排除 Visible=False、隱藏祖先、staging），
重疊 >50% 較小者、排除直接父子名。收集 `collect_v24.py`
（166 支 = 126 + v22blind21 + v23blind19，errors 0、forms 1,373、
controls 30,885，修前修後相同），分析 `analyze_v24.py`，
結果 `analyze_before.json`、`analyze_after.json`。

| 子集 | clean drawn 分母 | 重疊對 修前→修後 | 溢出 修前 | 溢出 修後 |
|---|---:|---:|---:|---:|
| all92 | 9,931 | 2,062 → 2,062 | 220/6,264 = 3.51% | 222/6,264 = 3.54% |
| all126 | 14,863 | 2,892 → 2,892 | 309/9,540 = 3.24% | 311/9,540 = 3.26% |
| all166 | 19,147 | 3,874 → 3,874 | 350/12,383 = 2.83% | 354/12,383 = 2.86% |

註：all126 修前 2,892 與 v22 的 2,903 不同，因 v23 本體已使
11 個控制項改為隱藏；本輪以 v23 備份為修前基線才是同口徑。

重疊逐類（all92，修前修後相同）：祖孫 1,209、容器包含 330、
裝飾包含 151、透明標籤 101、Line/Shape bbox 86、裝飾重疊 110、
互動-互動 60、同矩形疊頁 13、非視覺參與 2。
all166：祖孫 1,614、容器包含 1,281、裝飾包含 230、裝飾重疊
227、互動-互動 181、Line/Shape bbox 155、透明標籤 129、
同矩形疊頁 33、G_other 22、非視覺參與 2。
僅剩非視覺參與 2 對為 QDialer 的 vsPrinter 與 VideoSoftElastic
重疊；vsPrinter 另有大型預覽面實例，類別可為可見預覽面，不列
runtime 不可見，屬設計疊放，不猜隱藏。互動-互動多為設計疊牌
（如 GOLF MhCardDeck 瀑布疊牌）、SpinButton 貼 TextBox 邊緣。
結論：主體非幾何錯誤，本輪繪製集不變故不降，不改口徑灌水。

溢出逐類（all92 修後）：Label 111、CheckBox 83、OptionButton 14、
SSCommand 10、SSPanel 2、CommandButton 2。上升 +2 為 SSPanel
真字型揭示；all166 +4（SSPanel +3、FXLabel +1）。主體為設計裁切
（如 BioBase 窄 CheckBox），不縮字、不改模型。

字型漏讀（props 有 font、appearance 未讀）：
all92 142 → 1、all126 264 → 1、all166 293 → 2（vsPrinter 假槽
+ Form 垃圾 font 守衛拒絕）。
z-order 普查（all166）：confidence 全推定 30,885；有重疊
11,926、無重疊 18,959；有父容器 6,890。無顯式 z 欄，不晉級；
同層序/父子序結構證據保留於 `zorder_evidence`。

## 截圖（Xvfb，非真機；已逐張親看）

目錄 `work_v24/c_form/screenshots/`，修前/修後各一張分開：

- `ehi_collmain_before.png` / `ehi_collmain_after.png`
  （EHI.EXE VB2 `collmain`）：修前底部紅字標題以預設小字繪製；
  修後 SSPanel 24pt 粗體紅字「Essential Home Inventory Test
  Drive」正確放大（面板寬度裁切尾端，符合固定尺寸裁切）。
  裁切放大版 `ehi_crop_before.png` / `ehi_crop_after.png`。
- `helpcolr_lines_before.png` / `helpcolr_lines_after.png`
  （HELPCOLR.EXE VB3 `SampleHelpTextForm`）：修前 Line 一律實線；
  修後 BorderStyle=3 的底線（MacroColor、IFJumpColor、
  IFPopupColor 下方）改點線，JumpColor 下方維持實線。
  裁切放大版 `helpcolr_crop_before.png` / `helpcolr_crop_after.png`
  點線可見。
- `zanti_form7_before.png` / `zanti_form7_after.png`
  （ZANTI05.EXE VB2 `Form7`）：迴歸檢查，兩圖 SHA-256 相同
  （`a016ea4f…6f8`），長段落標籤維持多行換行，未被單行裁切改壞。

## 驗證

- `py_compile`：pkg_after 兩檔通過。
- 合成串流單元檢查：Label stored BorderStyle=1 證實、
  WordWrap=True 證實；Image 缺存 default=0 預設證實；
  Shape 缺存 default=1、stored 0 證實。
- 共用段 AST 比對：decoder 共用 `_fp_*`/`_FP_*` 65 項、GUI 67 項、
  共同 65 項；差異只有既有 `_fp_parse_vb23_record_list` 與 GUI
  專有 `_fp_finish_control`、`_fp_picture_png`（皆修前既有，
  非本輪引入）。
- apply 腳本重現性：以 v23 備份複製到暫存目錄跑
  `apply_patch_v24c.py`，產出與 `pkg_after/` 兩檔逐位元組相同
  （decoder 5 hunk、GUI 11 hunk）。
- 回歸測試（副本模組預載，測試檔不改；`run_tests_v24.py`）：
  `test_decoder.py` ALL PASS（255 PASS 行，`test_decoder.log`）；
  `test_samples.py` ALL PASS（216 PASS 行，`test_samples.log`）；
  `test_gui.py`（Xvfb）86 PASS / 0 FAIL（`test_gui.log`）。
  三者 exit 0，無意圖性語意變更造成的斷言失敗。

## 仍未解 / 推定明標

- z-order：記錄序=繪製序推定，無顯式證據，不晉級。
- font_render：字族替代推定，headline 0% 證實維持；
  字型名解析子指標已上升。
- menu_render：階層與 chrome 近似，推定維持。
- vsPrinter 字型槽（prop14 型別未定案）、VBX BorderStyle 長尾
  （Grid/GRAPH/MDIChild/ImageMan/Mh3dLabel 等）維持未解。
- Windows 真機未測；截圖為 Xvfb。

## 產出清單（`work_v24/c_form/`）

- `patch_decoder.diff`（142 行，對 `work_v24/backup_v23_decoder.py`）
- `patch_gui.diff`（274 行，對 `work_v24/backup_v23_gui.py`）
- `apply_patch_v24c.py`（錨點式套用，斷言唯一；參數為目標目錄）
- `pkg_before/`、`pkg_after/`（修前/修後副本）
- `report.md`（本檔）
- 量化：`collect_v24.py`、`analyze_v24.py`、`measure_v24.py`、
  `analyze_before.json`、`analyze_after.json`、
  `preview_before_92.json`、`preview_after_92.json`、
  `measure_before.log`、`measure_after.log`、`quant.log`、
  `rows_before.pkl`、`rows_after.pkl`
- 證據探針：`probe_defaults.py/.log`、`probe_border_classes.py/.log`
- 截圖：`screenshots/`（6 張全圖 + 4 張裁切放大）
- 測試：`run_tests_v24.py` 與各 `test_*.log`

整合注意事項：共用段（`_fp_*`/`_FP_*`）兩檔須同步套用；
量測鏡像 `measure_v24.py` 的 border 分級須與主程式同步，
否則 headline 會回到舊口徑。主程式本輪未改，整合由整合路負責。
