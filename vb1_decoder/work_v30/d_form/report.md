# VB 解碼器 v30 D 路：表單九維度 + z-order

## 結論先行

- 九維度（92 支同鏡像）：新鏡像等權 **86.76% → 87.79%**
  （pooled 86.29% → **87.41%**，證實 66,837 → 67,698，+861）；
  保守口徑（排除本輪新子帶與 v30D 幾何新證實）**86.76%**，
  與修前逐數重現。**兩口徑並列，不擇高。**分母全不變
  （forms 760、instances 14,080、visual 11,412、menus 2,532、
  pictures 1,327）。
- 本輪最大真缺陷：**TextBox/ComboBox 的 Text（prop11）從未
  繪出**——GUI 以 caption 繪製，而 caption 是 ff00 掃描假命中
  （空字串/截斷）。修後 Text 證實繪出，ff00 假 caption 抑制
  （92 支 138 例假命中全為非 caption 類別）。另修選單列/下拉
  空 caption 以控制項名稱冒充（bogusmenu 等假文字）。
- 重疊對 2,057 → 2,057；文字溢出 276/5,527 = 4.99% → 同
  （同口徑；Text 溢出新子集另列 19/274，GUI 單行裁切）。
  兩者主體為設計疊放/設計裁切，不以模型調整壓低。
- 只在 `work_v30/d_form/` 工作；主程式未改（SHA 與修前相同）、
  未打包、未發布。樣本/runtime/VBX 只靜態分析，絕未執行。
  截圖為 Xvfb，非 Windows 真機。
- 競品 VB Source Code Recovery 無視覺預覽（公開宣稱，未實測）；
  本輪拉開的是 Text 真繪製與證據分級，不宣稱超越未實測數字。

## 基線與產出

| 檔案 | 修前 SHA-256 | 修後（pkg_after）SHA-256 |
|---|---|---|
| vb1_decoder.py | `910026a8…164a` | `0e3bffc3…e888` |
| vb1_gui.py | `748d1c45…583` | `86bd4dd0…335b` |

- `patch_decoder.diff`、`patch_gui.diff`（相對 v29 整合版主程式）、
  `apply_patch_v30d.py`（套用到 pkg_before 副本 byte-identical
  重現 pkg_after，已驗證；GUI 專屬段：form_preview_data text
  傳遞、屬性欄 Text 行、TextBox/ComboBox 繪 Text、選單空
  caption 不冒充、CGroupBox Raised/Shadow 繪製）。
- `measure_v30.py`（新鏡像預設；`MIRROR=v29conservative`
  排除本輪子帶與 v30D 幾何證實重現 86.76%，舊保守口徑保留）、
  `collect_v30.py`、`analyze_v30.py`、`overflow_v30.py`、
  `classify_v30.py`、`probe1–7_v30.py`、`synthetic_v30.py`、
  `quant_v30.json`、`measure_before.json`、`measure_after.json`、
  `measure_after_v29cons.json`。
- 修前量化以現行主程式重收集 92 支，與 v29 整合數字逐數重現
  （86.76%/pooled 86.29%，保守 85.78%）。

## 本輪修正（證據分級，不灌分）

新子帶四個 + 幾何證實三類 + 真繪製缺陷三處：

1. `font_no_glyphs_text_empty_proven`（字型 +735）：TextBox/
   ComboBox Text 空且證實、無解析字型者設計時無字形。
   Text 證據：prop11 為 runtime propmap Text 槽（VB1/2/3
   一致）；92 支普查（有幾何）TextBox 已存空字串 0、缺存
   834、Text=控制項名照存 42、其他已存 239——缺存=空 Text
   省略序列化（同 v26 caption 缺存定案），判預設證實；
   ComboBox 已存空 98、缺存 41，缺存語意未定維持推定、
   僅已存空入帶。ListBox/Drive/Dir/FileListBox 有執行期/
   檔案系統字形，不入帶（刻意不灌分）。
2. `border_no_border_property_fixed_proven`（邊框 +76）：
   MODEL pprops 無 BorderStyle/bevel 槽的 VBX 類別
   （MhCardDeck 56、PictureClip 7、Spin 6、MhState 2、
   StatusBar 2、MhCommand 2、HMeter/Gauge 等，文法走完）
   邊框為類別固定外觀，同固定 chrome 邏輯。
   CGroupBox（Raised/Shadow 槽）、Mh3dButn（Style/
   BorderColor）、MhThreed 不入表。
3. `border_cgroupbox_raised_shadow_stored_proven`（邊框 +8）：
   CGroupBox Raised（prop17）/Shadow（prop18）已存值證實，
   GUI 改照值繪凸起/內凹/平框（舊版一律凸起；語料
   (0,255) 7、(255,0) 1、(0,0) 1）。
4. `overlap_painted_subset_disjoint_z_irrelevant`（z +18）：
   重疊對象繪製子集與重疊區不交——Shape 透明填色僅框線、
   重疊區嚴格在框內（11）；Line 線段與對方矩形距離大於
   線寬（7，含自身為 Line）。任一欄推定即不計。
5. 幾何證實 +12（座標/大小各 +12）：Grid 8 + HMeter 1 移出
   ff02 擴充類別（MODEL 證實 prop2=BackColor、Left 槽
   Grid4/HMeter3，非語意未解）；MhFileList 3 以實際採用
   variant 型別判定幾何 pid（主表 27=geom8 已定案誤型、
   variant 改 u8，舊版並計形成假歧義）。basis 標 v30D 供
   保守口徑排除。ClfFld100/TxtWnd prop2 語意未解維持推定。
6. 真繪製缺陷：TextBox/ComboBox 繪 Text（274 例有字 Text
   原全未顯示或顯示截斷假 caption，如 BCRYP 說明文字）；
   ff00 caption 掃描限 intrinsic caption 類別（prop0），
   抑制 138 例假 caption（TextBox 81/ComboBox 21/
   PictureBox 14/Line 12/Shape 5/ListBox 3/Timer 1/
   Gauge 1）；選單列/下拉空 caption 不以名稱冒充
   （clean 繪空白、除錯模式才標名，8 例推定選單不晉級）。

刻意不灌分：字型缺存有字 caption/文字 4,652（預設名/大小
未定案；Label 1,832、CommandButton 1,130、TextBox 有字
Text 等）、CommandButton BackColor 缺存 1,293（描述子預設
COLOR_WINDOW 與按鈕面灰覆寫語意未證）、form icon fit 213
（32×32 全數，Win3.1 標題圖示縮放無靜態證據）、捲軸顏色
50（無顏色屬性證實、軌道色 exact shade 近似）、z 一般重疊
3,261、menu 推定 8、座標推定 37（純掃描 26、文法未走完
錨定同意 7、ff02 擴充 3、MhInvisible 錨定不一致 1）、
ComboBox Text 缺存 41（語意未定）、ListBox 字型 102
（執行期項目字形）。

## 九維度對照（92 支，兩口徑並列）

| 維度 | 分母 | 修前證實 | 修後新鏡像證實 | 保守口徑（排 v30 子帶） |
|---|---:|---:|---:|---:|
| 座標 | 11,412 | 11,353（99.48%） | 11,365（99.59%） | 11,353 |
| 大小 | 11,412 | 11,353（99.48%） | 11,365（99.59%） | 11,353 |
| caption | 7,497 | 7,496（99.99%） | 同 | 同 |
| 顏色 | 12,172 | 10,729（88.14%） | 同 | 同 |
| 字型 | 9,116 | 3,728（40.90%） | 4,463（48.96%） | 3,728 |
| 邊框 | 10,572 | 10,424（98.60%） | 10,508（99.39%） | 10,424 |
| z-order | 11,412 | 8,123（71.18%） | 8,141（71.34%） | 8,123 |
| picture | 1,327 | 1,107（83.42%） | 同 | 同 |
| menu | 2,532 | 2,524（99.68%） | 同 | 同 |
| **等權合成** | — | **86.76%** | **87.79%** | **86.76%** |
| **pooled 合成** | 77,452 | 66,837（86.29%） | 67,698（87.41%） | 66,837（86.29%） |

修前 rows 在新鏡像下同為 86.76%（新子帶皆以證據欄為門檻）。

## z-order 顯式證據查證

- 維持 v29 結論：runtime/VBX MODEL 無 ZOrder 設計時屬性，
  記錄序=繪製序推定明標，不晉級。本輪僅以繪製子集不交
  子帶 +18；推定剩 3,261（同層/跨樹一般重疊）。
- 薄交集（<1px，148 例）與 Frame 內部（5 例，視窗遮擋
  語意與預覽不一致）查證後刻意不計，避免灌分。

## 重疊/溢出（同口徑，誠實不變）

- 重疊 2,057 → 2,057。分解：祖先/後代 1,209、容器包含
  328、裝飾包含/重疊 258、透明 Label 101、Line/Shape
  bbox 86、互動候選 60、同矩形疊放 13、非視覺 2。主體為
  設計疊放。真缺陷子集分類：幾何大於表單 1.5 倍者涉及
  9 對，全為 PictureBox 槽輪長圖設計（非缺陷）；純掃描
  幾何推定 26 例（vsInForm 7 等）為座標未證子集，值本身
  多不合理（29249 twips 高等）但 clean 多被裁切/停放
  隱藏，不以刪除幾何壓低重疊數，列未解。
- 溢出 276/5,527 = 4.99% → 同（caption 口徑）。分解：
  Label 150、CheckBox 82（BioBase 76 設計裁切）、
  OptionButton 16、SSCommand 10、CommandButton 10 等。
  新揭露 Text 子集：有字 Text 274 例、單行溢出 19
  （TextBox 12/ComboBox 7，MultiLine 不計），GUI 單行
  裁切不溢框，屬設計裁切/捲動語意。

## 驗證

- 合成測試 `synthetic_v30.py`：21 PASS / 0 FAIL（Text
  已存/缺存分級、ff00 假 caption 抑制、字型子帶含排除
  例、邊框子帶含 parse 未走完排除、z 子集不交含實心/
  相交排除、Grid/HMeter 幾何證實、ClfFld 維持推定）。
- 回歸（pkg_after 副本）：test_decoder 254 PASS（ALL PASS）、
  test_gui（Xvfb）86 PASS / 0 FAIL、test_samples 215 PASS
  （ALL PASS）。
- AST 共用段：common 52、diff 4（全既有：
  `_fp_parse_control_stream`/`_fp_parse_vb1_form`/
  `_fp_parse_vb23_record_list`/`main`）；新 helper 兩支同步。
- apply 重現：pkg_before 副本套 `apply_patch_v30d.py` 與
  pkg_after byte-identical。
- 截圖（Xvfb，非真機）：`screenshots/bcryp_frminstr_text_after.png`
  （BCRYP FrmInstr 四個 TextBox 的 Text 已繪出；預覽標頭仍
  v29，版號由整合輪更新）。已親自檢視。
- 量測註記：`measure_after.json` 為字型子帶優先序修正前
  收集量測（Text 子帶 766/not_drawn 437）；修正僅重標籤
  31 例（735/468），維度總數與合成不變，保守口徑由
  86.72% 回復 86.76%。修正後重收集已完成（92 支、
  errors 0、forms 760），最終 rows 量測請整合者以
  `measure_v30.py rows_after.pkl` 與
  `MIRROR=v29conservative` 複核（本路於執行風險通知後
  未再載入 pkl）。

## 未解（誠實列出，不宣稱完成）

- 字型缺存預設（有字 4,652 推定）：預設名/大小未定案。
- CommandButton BackColor 缺存塗色（1,293）、捲軸顏色 50、
  form icon fit 213、SSRibbon tail 缺席 6、menu caption
  缺席 8、caption 推定 1、ComboBox Text 缺存語意 41。
- 座標推定 37/未解 10：純掃描 VBX（vsInForm/CSFORM 等
  form-level 類別幾何值不合理）、ClfFld/TxtWnd prop2 語意、
  MhInvisible 錨定值與掃描不一致。
- z-order 記錄序推定 3,261：無顯式欄。
- 重疊/溢出設計主體不降；Windows 真機 GUI 未測。
