# v41 E 路報告：表單九維度＋VB4 pid 語意證實＋重疊/溢出

## 結論先講

- **VB4 預覽九維度等權證實 52.02% → 75.12%**（11 支另列分母，
  覆蓋維持 99.39%）；保守口徑（排除本輪新證實）重現修前
  52.02%，兩口徑並列不擇高。增量全來自新靜態證據：
  **VB40016.DLL seg50 類別 propmap 完整提取**（共通碼表
  61 碼＋22 類別 header/prop table，index＝串流 pid），
  顏色 0 → 1,113/1,160 證實、邊框 0 → 813/814 證實、
  z-order 424 → 558/1,104 證實（Visible 證實後
  not_drawn/子集帶生效）。
- **92 支九維度等權證實 89.01% → 89.03%**，pooled
  71,669 → 71,691/81,147（+22：font +11、z +11）。
  增量來自更正 Dir/Drive/File Enabled/Visible pid
  （舊 (9,10) 誤讀，正確 (8,9)）：12 例 Visible=False
  原誤繪，修後 not_drawn 帶生效。保守口徑＝修前 89.01%。
- 主程式未改、未打包、未發布、未改版號。樣本/runtime
  只靜態分析，絕未執行。

## VB40016 propmap 證據（本輪核心）

VB40016.DLL（935,632 B，SHA-256 `c4f54f9e…b1d0`）seg50
（資料段）結構與 VBRUN200/300 同形並擴充：

- 共通描述子表 @seg50:0x112c，共 61 碼（code −1…−61，
  index＝−code−1），描述子 `[name_off][flags][…]
  [default i32 @+8]`。關鍵碼：−4 BackColor 預設
  0x80000005（COLOR_WINDOW）、**−59 BackColor 預設
  0x8000000f（COLOR_BTNFACE）**、−5 ForeColor
  0x80000008、**−60 ForeColor 0x80000012
  （COLOR_BTNTEXT）**、−24 BorderStyle 預設 0、
  −29 BorderStyle 預設 1、−48 Font、**−57 Appearance
  預設 1**、−10 Enabled/−11 Visible 預設 −1。
- 22 類別 header `[name_off][winclass][prop_table]
  [event_table]`（Form 0x218a、Label 0x22f4、TextBox
  0x1dce、PictureBox 0x2976、CommandButton 0x2b52、
  CheckBox 0x19b4、OptionButton 0x2832、ComboBox
  0x1b46、ListBox 0x24b8、Frame 0x2206、Image 0x2386、
  Menu 0x278c、Timer 0x2ef4、Shape 0x2e92、Line
  0x2548、Data 0x2c8e、MDIForm 0x26c4、H/VScrollBar、
  Drive/Dir/FileListBox），prop table u16 陣列
  index＝串流 pid，負值＝共通碼、正值＝inline 描述子
  offset，0 結尾。提取腳本 `probe_vb4_propmap.py`、
  `probe_vb4_propmap2.py`，原始表 `vb4_propmap.json`。
- 與 VB3 名表逐 pid 對照：既有 pid 序幾乎全同，VB4
  尾端追加 MouseIcon/Font/WhatsThisHelpID/Appearance/
  Container 等；**Font pid 全表證實**（補 ComboBox 38、
  Data 33，v40 無已存例未列）；Appearance pid 逐類
  證實（Form 65、Label 39、CommandButton 31、
  PictureBox 59、TextBox 48 等 16 類）。
- appearance 對映驗證 83 項（顏色/邊框/對齊/EV）：
  80 項吻合，3 類 EV 不符即下述 Dir/Drive/File 更正。
- VBRUN200/300 同法提取對照（`probe_vbrun_propmap.py`）：
  共通表僅 30 碼、無 −59/−60，VB1–3 顏色預設全為
  window/windowtext，現行 VB1–3 預設正確不動；
  VB4 btnface 類（Form/PictureBox/Label/Frame/
  CommandButton/CheckBox/OptionButton）改 −59/−60 套。

## 本輪實作（證據分級）

### 共用段（decoder＋GUI 雙檔同步）

1. `_fp_appearance_from_props` 參數 `tier_cap` 改
   `vb4`：VB4 不再整體降級（pid 語意 propmap 證實）；
   vb4 時 btnface 類顏色預設改 0x8000000f/0x80000012
   （raw 證實、hex 系統色近似明標）、新增
   `appearance_style` 欄位（stored 證實／缺存預設 1
   預設證實；VB1–3 不適用）。
2. `_FP_EV_MAP` Dir/Drive/File 更正 (9,10) → (8,9)
   （VBRUN200/300＋VB40016 propmap 三方一致）。
3. VB4 有 Font 槽類別 font_default 擴充（Form/Data）；
   字型缺存預設仍計推定（描述子無字型預設欄，
   FontName/FontSize 描述子 8B 無 default，
   MS Sans Serif 8.25 無新證據不晉級）。

### VB4 段（decoder）

1. 呼叫端改 `vb4=True`（控制項＋表單 head）。
2. `_VB4_FONT_PIDS` 補 ComboBox 38/Data 33；
   `_VB4_PROP_NAMES` 全表嵌入，`_vb4_prop_name` 改查
   證實表（表外 pid 如 PictureBox 66/98/99 持久化
   保留槽回 None，明標未解）。
3. Menu 狀態分級升級：Visible/Enabled/Checked/
   Shortcut 串流走完時證實/預設證實（描述子預設
   −1/−1/0/0），補 window_list/help_context_id 預設
   0、negotiate_position pid13。

### GUI 繪製段

- Appearance=0 Flat：CommandButton 去斜邊；
  Appearance=1＋BorderStyle=1：TextBox/List/Combo/
  Dir/Drive/File 內凹 3D 框（舊版一律單線）。
  11 支 Appearance stored 全為 0（215 例，稀疏序列化
  與預設 1 吻合），預覽 appearance 證實 1,046 例。

## 量化（同分母 before/after）

### VB4 11 支另列（56 表單、1,260 控制項、visual 1,104）

| 維度 | 分母 | 修前證實 | 修後證實 | 推定 | 未解 |
|---|---:|---:|---:|---:|---:|
| 座標 | 1,104 | 1,099 | 1,099 | 0 | 5 |
| 大小 | 1,104 | 1,099 | 1,099 | 0 | 5 |
| caption | 839 | 797 | 797 | 42 | 0 |
| 顏色 | 1,160 | 0 | **1,113** | 0 | 47 |
| 字型 | 1,015 | 403 | 403 | 612 | 0 |
| 邊框 | 814 | 0 | **813** | 0 | 1 |
| z-order | 1,104 | 424 | **558** | 541 | 5 |
| picture | 79 | 0 | 0 | 79 | 0 |
| menu | 148 | 142 | 142 | 6 | 0 |

- 等權證實 52.02% → **75.12%**、覆蓋 99.39% 不變；
  保守口徑 `MIRROR=v40conservative`（顏色/邊框/z
  新帶排除）重現 52.02%/99.39%，證明增量全來自本輪
  證據、無其他漂移。z 新帶明細：not_drawn 2 → 106、
  overlap_nothing_self +13、子集帶 +15（Visible/
  邊框/顏色 conf 證實後既有帶生效，非新帶灌分）。
- 顏色未解 47（Image/捲軸等無顏色槽類別，propmap
  證實無此屬性；量測分母口徑不變不硬改）、邊框未解
  1（未知類別 0xff）、字型推定 612（缺存預設）、
  picture 推定 79（fit 模式無新證據）、caption 推定
  42（缺存以名稱標籤）。
- 量化 JSON：`measure_vb4_before/after/conservative.json`、
  總表 `quant_v41_e.json`。

### 92 支 VB1–VB3（780 表單、17,377 控制項、visual 11,984）

全量 collect（92 支 errors 0）同分母：

| 維度 | 分母 | 修前證實 | 修後證實 |
|---|---:|---:|---:|
| 座標/大小 | 11,984 | 11,966 | 11,966 |
| caption | 7,742 | 7,742 | 7,742 |
| 顏色 | 12,764 | 11,437 | 11,437 |
| 字型 | 9,456 | 4,737 | **4,748** |
| 邊框 | 11,047 | 11,042 | 11,042 |
| z-order | 11,984 | 8,757 | **8,768** |
| picture | 1,428 | 1,268 | 1,268 |
| menu | 2,758 | 2,754 | 2,754 |

- 等權 89.01% → **89.03%**、pooled 71,669 →
  **71,691/81,147**（88.32% → 88.35%）、覆蓋 99.98%。
  font not_drawn +11、z not_drawn +12/ancestor +5/
  no_overlap −6 淨 +11，皆 EV 更正衍生（12 例
  Visible=False：Filer 1、BBRRW 2、WINWIS 1、
  WindowsMailManager 3、cBase 1、FontMonster 4）。
- 殘餘未證實維持明標不硬救：字型推定 4,707（缺存
  預設無描述子證據）、CommandButton 底色推定 1,318
  （按鈕面覆寫語意未靜態證實；已存色 172 例多為
  非預設值，繪製是否套用無新證據）、z 推定 3,213
  （記錄序；重疊裁切帶普查 92 支 0 例、VB4 溢出
  部分超出 22 例重疊區仍在表單內，不成立新帶）、
  picture 推定 160（form icon fit）、menu 推定 4
  （假選單裸 ff 尾段）、幾何未解 3（MsgBlaster 2、
  CGroupBox 1）。
- 量化 JSON：`measure_before.json`（v40 rows 同分母）、
  `measure_after.json`（全量重收）。

## 重疊/溢出普查

- 92 支 z 推定者重疊區全在表單/容器裁切外者 0 例，
  裁切帶不成立不實作（避免假帶）。
- VB4 部分超出表單 22 例（Line 12、PictureBox 6、
  Label 2、ListBox 2）、全外 2 例（TextBox 停放）；
  clean 模式既有表單 client 裁切遮罩涵蓋，屬性文字
  已標「部分超出表單（runtime 裁切）」，本輪不改
  繪製口徑。VB4 z 證實增量來自 Visible 證實，非
  溢出新帶，明標區分。

## 測試與回歸

- synthetic `test_synthetic_v41.py`：**22 PASS / 0 FAIL**
  （VB4 btnface/window 預設分套、Appearance stored/
  預設、EV 更正三類、prop 名表、Font pid）。
- `test_decoder.py`：**ALL PASS**（254 PASS 計數）；
  `test_gui.py` Xvfb：**86 PASS / 0 FAIL**。Windows
  真機 GUI 未測，明標。
- VB4 QUOTEDAY analyze JSON 可序列化（329,069 B），
  新欄位未破壞消費者形狀。
- patch 套用驗證：`make_patches_v41.sh` 套到
  backup_v40 副本與本目錄雙檔逐位元相同（cmp OK）。

## 交付檔案與雜湊

- `patch_decoder.diff`（21,388 B，SHA-256
  `5aa3b611b271899189ebd618af5f4fbcfc3a58a0d99d1c714132339cf941d032`）
- `patch_gui.diff`（8,520 B，SHA-256
  `fa34db4d3acb5b035a5e09fe10d57d431813e999dc62f293ede03124f10e7be5`）
  兩者相對 `work_v41/backup_v40_*.py`，`patch -p1` 可套。
- 本目錄雙檔：decoder SHA-256 `7c461445…b90e`、
  gui `18afc76d…bdbfdb`。
- 量化：`quant_v41_e.json`、`measure_*.json`、
  `measure_vb4_*.json`；證據：`vb4_propmap.json`、
  `probe_vb4_propmap*.py`、`probe_vbrun_propmap.py`、
  `probe_vb4_census.py/.log`。
- 未打包、未發布、未改版號；真機/IDE 未測不宣稱。
