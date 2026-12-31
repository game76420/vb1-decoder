# v40 E 路報告：表單九維度＋VBX 殘餘＋VB4 表單預覽

## 結論先講

- **92 支同分母九維度等權證實 89.01%（修前 89.01%），pooled
  71,667/81,147 → 71,669/81,147（88.32%）**；保守口徑
  （排除本輪新帶）重現修前 71,667/81,147，兩口徑並列不擇高。
  本輪實質證實增量只有 **+2**（顏色 +1、邊框 +1），等權四捨五入
  不變——誠實講：VB1–VB3 九維度已接近靜態證據天花板，殘餘
  （字型缺存 4,718、CommandButton 底色 1,318、z 記錄序 3,224、
  form icon fit 160）無新靜態證據可升級，硬升就是灌分，本輪不做。
- **VB4 表單預覽是本輪主增量**：11 支另列分母，預覽可繪控制項
  1,061 → 1,099（Line 38 支全救回）、caption 939 → 981、
  back_color 0 → 1,019、fore_color 0 → 862、border_style
  0 → 486、font 已存 403＋預設推定 612、visible_false 106。
  VB4 九維度等權證實 52.02%、覆蓋（證實＋推定）99.39%
  （修前同腳本 21.22%／66.13%，但修前顏色/字型/邊框欄位根本
  不存在，屬欄位新增造成的口徑差，見 VB4 節明標）。
- 主程式未改（雜湊與 backup_v39 相同，見末節）、未打包、
  未發布、未改版號。樣本/runtime/VBX 只靜態分析，絕未執行。

## 92 支九維度同分母對照

分母：92 支、780 表單、17,377 控制項、visual 11,984、
menus 2,758、pictures 1,428（修前修後相同，errors 0）。

| 維度 | 分母 | 修前證實 | 修後證實 | 推定 | 未解 |
|---|---:|---:|---:|---:|---:|
| 座標 | 11,984 | 11,966 | 11,966 | 15 | 3 |
| 大小 | 11,984 | 11,966 | 11,966 | 15 | 3 |
| caption | 7,742 | 7,742 | 7,742 | 0 | 0 |
| 顏色 | 12,764 | 11,436 | **11,437** | 1,323 | 4 |
| 字型 | 9,456 | 4,737 | 4,737 | 4,718 | 1 |
| 邊框 | 11,047 | 11,041 | **11,042** | 2 | 3 |
| z-order | 11,984 | 8,757 | 8,757 | 3,224 | 3 |
| picture | 1,428 | 1,268 | 1,268 | 160 | 0 |
| menu | 2,758 | 2,754 | 2,754 | 4 | 0 |

- 等權證實 89.01% → 89.01%；pooled 71,667 → 71,669/81,147。
- 保守口徑 `MIRROR=v39conservative`（排除 CSPict 邊框帶與
  Mh3dCalendar 顏色增量）：71,667/81,147，等權 89.01%，
  恰重現修前，證明增量全來自本輪新帶、無其他漂移。
- 量化 JSON：`measure_before.json`、`measure_after.json`、
  `measure_conservative.json`。
- **收集方式明標**：修前全量 collect 完成；修後全量 collect
  兩次因共用 CPU 負載逾時（20 分鐘 timeout 一次、41 分鐘
  主動中止一次），改用拼接收集 `splice_after_v40.py`：只以
  pkg_after 重收含本輪量測相關類別（Mh3dCalendar/CSPict/GRAPH）
  的 5 支（WINTRIV.EXE、Infothek、InvestorsToolkit、
  VirtualElectronicScorebook、MultiLabel），其餘沿用修前 rows。
  依據：本輪 VB1–VB3 量測相關改動僅此三類別；font_default
  擴充 conf=預設推定，measure 字型證實需預設證實，不影響分級；
  `_fp_appearance` 重構為等價搬移，另重收 rodent 對照
  evidence 欄位差異 0。拼接後總數 92/780/17,377 與修前相同。
  整合時若 CPU 允許，建議全量重收一次複核（預期數字不變）。

## 本輪實作（證據分級）

### 共用段（decoder＋GUI 雙檔同步）

1. `_fp_appearance` 拆分：新增
   `_fp_appearance_from_props(props, class_name, ok, err,
   font_override=None, tier_cap=None)`，原函式改 wrapper。
   VB4 得以共用顏色/字型/邊框/Visible 衍生段。
   `tier_cap="推定"` 把證實降推定、預設證實降預設推定
   （VB4 pid 語意未靜態證實，不灌分）；`font_override`
   的 Font 物件字面儲存維持證實，font_style 推定。
2. `font_default` 類別擴充：新增 Label、CheckBox、
   OptionButton、Frame、TextBox、ComboBox、PictureBox、
   VBX:SSCommand/SSCheck/SSOption/SSFrame/Label3D。
   修前盤點此 12 類 font 未解 6,135 例；5 支重收實測
   font conf 未解→預設推定 +719。**只改善預覽，不計證實**
   （缺存預設 MS Sans Serif 8.25 語料有 262 例已存同值，
   序列化非等值省略，預設值無新證據，維持推定）。
3. Mh3dCalendar 顏色：MODEL 名表證實 TextColor33/FillColor29
   等 Color 槽。ForeColor 缺存且 TextColor 已存 → fore_color
   取 TextColor，**證實**（顏色 +1 即此例，Score_Book/
   calGameDate）；BackColor 缺存取 FillColor29 僅語意
   **推定**。另輸出 border/light/shadow/high/high_back 顏色。
4. GRAPH palette：`GRAPH.VBX` 靜態字串提取 enum 名稱
   （0 Black … 15 White、Foreground 16 Undefined），
   MODEL 預設 Background=15、Foreground=16。名稱證實，
   實際 RGB 只能 VGA palette 近似 → back/fore 填近似 hex、
   conf **推定**，不計證實（3 例 stored_inferred_used）。
   Foreground=16 不填色。
5. CSPict BorderEffect29：MODEL＋enum 字串證實
   0 None/1 Pop/2 Drop，預設 0。已存→證實、缺存文法走完
   →預設證實；新增邊框證據帶
   `border_cspict_effect_stored_proven`（邊框 +1 即此例）。
6. GUI 繪製段（另標）：VBX:MhTool 依 picarr32 張數與
   prop15/16 列欄繪工具列按鈕格線（格內不冒充圖示；
   picarr 圖片陣列 6/7 張未抽入 pictures 分母，明標未解）；
   VBX:CSPict 依 BorderEffect 繪框。

### VB4 段（decoder）

1. `_VB4_FONT_PIDS` 依 11 支普查更正（Form64、Label37、
   Frame27、CommandButton29、CheckBox32、OptionButton29、
   TextBox46、ListBox39、PictureBox57、Drive30、Dir31、
   File41；ComboBox 無已存例不列，結構偵測仍走）。
2. 已知類別 appearance 以 `_fp_appearance_from_props(...,
   font_override, tier_cap="推定")` 衍生；未知類別 0xff
   1 例維持最小 appearance。表單 appearance 同法。
3. Line 正規化：`line_points=[x1,y1,x2,y2]`，geometry 改
   `[minx,miny,|dx|,|dy|]` 同 VB1–VB3（修前 38 支全被預覽丟棄）。
4. Menu dict 富集：has_children、separator、visible/enabled/
   checked/shortcut/window_list/help_context_id、
   caption_absent、unknown_tail；狀態 conf 推定/預設推定。
5. geometry_evidence：有幾何證實（vb4-geom-pid）、無幾何未解。
6. GUI VB4 預覽完整化：caption 缺存 42 例以名稱作預覽標籤
   （source 明標推定）、geometry_abs 容器累加、parent_name、
   outside_form、menu/z/font/render evidence 全接上。

## VBX 殘餘逐項（未解明標，不硬救）

- 字型推定 4,718（Label 1,836、CommandButton 1,143 等）：
  缺存預設無新證據，維持推定。
- 顏色推定 1,323：CommandButton 底色缺存 1,318（按鈕面
  覆寫語意未靜態證實）、GRAPH palette 近似 3、TxtWnd 1、
  TextBox42 1；未解 4。
- z-order 推定 3,224：記錄序；重疊多為同類 sibling 設計
  疊放。曾探到「重疊對象全不繪」28 例，查證為 rows 剝除
  picture payload 的假陽性，**已否證不採用**。
- picture 推定 160：form icon fit，縮放無新證據。
- menu 推定 4：假選單裸 `ff` 尾段（HoundsJackals Status、
  MultiLabel bogusmenu/notathing/labelmen），語意未查清。
- 幾何未解 3：MsgBlaster 2（無 Left/Top 槽）、CGroupBox 1
  （ChgNames 缺 prop6/prop15，僅 prop16=131 可推寬約 1572，
  其餘未知，不能組裝，明標新證據但維持未解）。
- TxtWnd（無隨包 MODEL、prop2 語意未解）、TextBox42
  （v38 已撤銷假證實）：不硬救。
- MhTool picarr 圖片陣列未抽入 pictures（會改分母與模式
  分級），只繪格線，明標。

## VB4 九維度（另列分母，不混入 92 支）

11 支同 v39 清單，56 表單、1,260 控制項、visual 1,104、
menus 148。`measure_vb4_before.json` / `measure_vb4_after.json`。

| 維度 | 分母 | 修後證實 | 推定 | 未解 | 證實% | 覆蓋% |
|---|---:|---:|---:|---:|---:|---:|
| 座標 | 1,104 | 1,099 | 0 | 5 | 99.55 | 99.55 |
| 大小 | 1,104 | 1,099 | 0 | 5 | 99.55 | 99.55 |
| caption | 839 | 797 | 42 | 0 | 94.99 | 100.0 |
| 顏色 | 1,160 | 0 | 1,113 | 47 | 0.0 | 95.95 |
| 字型 | 1,015 | 403 | 612 | 0 | 39.70 | 100.0 |
| 邊框 | 814 | 0 | 813 | 1 | 0.0 | 99.88 |
| z-order | 1,104 | 424 | 675 | 5 | 38.41 | 99.55 |
| picture | 79 | 0 | 79 | 0 | 0.0 | 100.0 |
| menu | 148 | 142 | 6 | 0 | 95.95 | 100.0 |

- 等權證實 52.02%、覆蓋 99.39%。顏色/邊框證實 0 是刻意的：
  VB4 pid 語意靠 VB3 同序＋值分布，屬推定，不灌證實。
  字型證實 403 為 Font 物件字面儲存；幾何/caption 已存證實。
- 口徑差明標：修前同腳本等權證實 21.22%／覆蓋 66.13%，
  主因修前 appearance 無顏色/字型/邊框衍生欄位（全計未解）、
  無 geometry_evidence（座標證實計 0；v39 鏡像以
  geometry_source 計 1,098/1,104）。字型分母 1,015 含
  PictureBox，v39 為 906 不含，分母不同不可直接比等權。
  z 修前無 evidence 全計推定（v39 鏡像無重疊證實 302/1,104
  另列對照；修後 evidence 證實 424）。
- 預覽計數前後：geometry 1,061→1,099、geometry_abs
  0→1,099、caption 939→981、back 0→1,019、fore 0→862、
  border 0→486、font 已存 403、font_default 0→612、
  visible_false 0→106、drawable 1,061→1,099。
- 顏色未解 47（Image 等無顏色槽類別）、邊框未解 1
  （未知類別 0xff）。

## 測試與回歸

- synthetic `test_synthetic_v40.py`：**17 PASS / 0 FAIL**
  （VB4 appearance 降級、font_override 證實、font_default
  擴充、Mh3dCalendar、GRAPH palette、CSPict 邊框帶、
  VB4 font pid 表、假選單維持未解）。
- `test_decoder.py`：**ALL PASS（255 PASS）**。跑法：複製
  pkg_after 雙檔＋測試檔到與專案同深度的暫存目錄
  （測試以相對路徑找 rodent/work_v6），`python3 test_decoder.py`。
- `test_gui.py`：**86 PASS / 0 FAIL**。跑法：
  `xvfb-run -a python3 test_gui.py`（含 UI 建構/流程；
  無 Xvfb 只跑邏輯段）。Windows 真機 GUI **未測**，明標。
- diff_rows（修前 vs 拼接修後）：controls 17,377=17,377，
  證實→推定/未解 LOSS **0**；變化僅 font conf +719
  （5 支內）、back_color +5、fore_color +2（1 證實）、
  border_evidence 推定→證實 1。
- VB4 匯出相容：QUOTEDAY analyze 後 JSON 可序列化
  （360,425 B），appearance 新欄位未破壞消費者形狀。
- patch 套用驗證：`make_patches_v40.sh` 將兩 patch 套到
  backup_v39 副本，與 pkg_after 逐位元相同（cmp OK）。

## 交付檔案與雜湊

- `patch_decoder.diff`（16,429 B，SHA-256
  `c1b6347fd732bd0679de1ba35f4aed6cd16f58305383b79ee21e8f2fd7dd994e`）
- `patch_gui.diff`（15,109 B，SHA-256
  `be8932736e9362799ce71f2c0ce060b10493e2a9ea26c661f8c30fb13d6962cf`）
  兩者相對 `work_v40/backup_v39_*.py`，`patch -p1` 可套。
- pkg_after：decoder SHA-256
  `7ea2891fbf9b0bcdf3cdcc1f2b11113352608e4b4c4eb45e5bfd7094746df6a9`；
  gui `9d39d59fbc0fb092dbfb6d96010213291623e65421322a3dfb488dabce1c3b60`。
- 量化 JSON：measure_before/after/conservative、
  measure_vb4_before/after；腳本 collect/measure/diff_rows/
  splice/measure_vb4/test_synthetic 皆在 `work_v40/e_form/`。
- 主程式未改：`vb1_decoder.py` SHA-256 `bdb7b3ec…da9cc`、
  `vb1_gui.py` `e2485da1…8e7d`，與 backup_v39 逐一相同。
- 未打包、未發布、未改版號；真機/IDE 未測不宣稱。
