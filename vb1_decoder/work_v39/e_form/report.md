# VB 解碼器第三十九輪 E 路報告（表單九維度）

日期：2026-12-31。工作區 `work_v39/e_form/`（前一棒半成品盤點：
`collect/measure/analyze/diff_rows` 腳本與 `pkg_before/pkg_after`
已複製、殘餘盤點 `probe_residual.log` 可用，續用之）。樣本、
runtime、VBX 只靜態分析，絕不執行。未直接改主程式；產出 patch，
GUI 繪製段另外標明。主目錄原檔未動（`vb1_decoder.py` SHA-256
`ec398775…0090`、`vb1_gui.py` `8c0d25c8…78aa2e4`，與 pkg_before
相同）。

## 結論先講

- 同分母（92 支、780 表單、14,890 實例、visual 11,984、
  menus 2,758、pictures 1,428）：
  - 修前基線（v38 整合主程式實測重收集）：等權證實 **88.99%**，
    pooled **71,645/81,147（88.29%）**，恰重現 v38 整合數字。
  - 修後：等權證實 **89.01%**（+0.02pp），pooled
    **71,667/81,147（88.32%）**，**+22**。
  - 保守口徑（`MIRROR=v38conservative`，排除本輪顏色對映／
    無顏色無邊框補列／設計圖示幾何組裝連帶）：等權 **88.99%**、
    pooled **71,645/81,147**，逐維度恰重現修前基線。兩口徑
    並列，不擇高。
- 座標／大小未解 7→3（CSFORM3、CSPict1 設計圖示組裝轉推定）；
  顏色證實 +16、邊框證實 +5、z-order 證實 +1。
- 選單 unknown_tail 249→4（prop11/12 文法補齊，證實數不變、
  證據完整性提升）；假選單 4 例維持推定不硬救。
- 撤銷一處誤對映：GRAPH back_color=36 實為 RandomData enum，
  非 Color 槽（見下），原計推定、撤銷不影響證實數。
- 無證實→推定／未解退步（diff_rows 全表，LOSS 0）。

## 量化（同分母，逐維度）

| 維度 | 分母 | 修前證實 | 修後證實 | 增量 | 修後推定 | 修後未解 |
|---|---:|---:|---:|---:|---:|---:|
| 座標 | 11,984 | 11,966（99.85%） | 11,966（99.85%） | 0 | 15 | 3 |
| 大小 | 11,984 | 11,966（99.85%） | 11,966（99.85%） | 0 | 15 | 3 |
| caption | 7,742 | 7,742（100%） | 7,742（100%） | 0 | 0 | 0 |
| 顏色 | 12,764 | 11,420（89.47%） | 11,436（89.60%） | +16 | 1,324 | 4 |
| 字型 | 9,456 | 4,737（50.10%） | 4,737（50.10%） | 0 | 4,718 | 1 |
| 邊框 | 11,047 | 11,036（99.90%） | 11,041（99.95%） | +5 | 3 | 3 |
| z-order | 11,984 | 8,756（73.06%） | 8,757（73.07%） | +1 | 3,224 | 3 |
| picture | 1,428 | 1,268（88.80%） | 1,268（88.80%） | 0 | 160 | 0 |
| menu | 2,758 | 2,754（99.85%） | 2,754（99.85%） | 0 | 4 | 0 |
| 合計 pooled | 81,147 | 71,645（88.29%） | 71,667（88.32%） | +22 | — | — |
| 等權證實 | — | 88.99% | 89.01% | +0.02pp | — | — |

保守口徑逐維度與修前相同（`measure_conservative.log`）。
腳本/json：`collect_v39.py`、`measure_v39.py`、
`measure_before/after/conservative.json`、`diff_rows_v39.py`。

## 本輪實作（證據分級）

證據來源：隨包 VBX MODEL＋PROPINFO 靜態解析
（`probe_model_v39.py`／`probe_model.log`：GSV/GS/CSFORM/
CSPICT/MHAD200/VBASCROL/MHGCAL/VBMSG/MSGBLAST/GRAPH）＋
runtime Menu 屬性表＋控制項原始串流整鏈試走。推定不計證實。

1. **選單 prop11/12 文法補齊**：Menu 屬性表 prop11=WindowList
   （bool）、prop12=HelpContextID（i32）。92 支普查 unknown_tail
   249 例中 247 例為 `0c <i32> ff01/ff00`、2 例 `0b ff ff00`
   （QDialer mnu0），補齊後全整鏈走完、event 正確解析，
   新增 `window_list`／`help_context_id` 欄位。剩 4 例
   `ff ff01 <event>`／`ff ff00`（bogusmenu/notathing/labelmen/
   Status，caption 缺存）裸 ff 語意未查清，維持推定不硬救。
2. **顏色對映補齊（MODEL 名表）**：ImageMan BackColor2（舊註解
   已定案但漏入對映表，1 例已存白）、vsInForm BarColor38／
   CapColor43（7 例全已存）、MhTool FillColor41（2 例已存，
   GUI 繪製段以 FillColor 填色，見下）。顏色 stored 證實 +10。
3. **GRAPH 誤對映撤銷（假證實預防）**：GRAPH.VBX MODEL
   index36=RandomData（enum）、35=Background／51=Foreground
   為 palette enum（預設 15/16），無 Back/ForeColor 槽。舊
   `back_color=36`＋文法 `36=color`（寬度 4）為誤型：若串流
   存 RandomData（u8）將錯位。改 `36=u8` 並移除對映；palette
   enum→實際顏色無靜態證據，GRAPH 顏色維持推定（3 例）。
4. **無顏色／無邊框 MODEL 類別補列**：VBMsg、VideoSoftAwk、
   MsgBlaster、CSFORM、CSPict 的 MODEL 無 Back/ForeColor 槽
   （顏色固定外觀，+6）；VBMsg、VideoSoftAwk、MsgBlaster、
   CSFORM 無 BorderStyle 槽（邊框固定，+5；CSPict 有
   BorderEffect29 不入表）。
5. **設計圖示幾何組裝（推定）**：vsInForm/VideoSoftAwk/
   CSFORM/CSPict/VBAScroll 的 MODEL 僅 std-37/-38 Left/Top
   i32、無 Width/Height 槽，舊掃描幾何為垃圾值
   （vsInForm `[975,0,1287,29249]` 等 9 例）。以已存 Left/Top
   ＋設計圖示尺寸 336×336（VBMsg/Init 已存 geom8 實測）
   組裝，分級推定不計證實；CSFORM/CSPict 由無幾何轉推定，
   連帶顏色／邊框／z 證據可判（z 祖先子帶 +1）。MsgBlaster
   MODEL 無任何幾何槽、CGroupBox 缺存幾何槽，維持未解。

### GUI 段 patch（另外標明，僅 `patch_gui.diff` 繪製段）

- `_draw_control`：MhTool back 缺存時以 FillColor41 已存值填色。
其餘 patch 為雙檔共用段（選單文法、顏色對映、證據欄、幾何
組裝），decoder 與 GUI 同步。

### 逐維度殘餘盤點（查證後維持推定／未解）

- **字型推定 4,718**：缺存預設（MS Sans Serif 8.25 標推定）
  與有字 caption 為主；同色不可見候選普查僅 Label 透明
  35 例（背景不可判）不入帶。字型預設無新靜態證據，不灌分。
- **z-order 推定 3,224**：真重疊為主（Label/SSPanel/Image
  對組合最多）；Visible=False 推定 19 例（runtime 不可見
  類別）不升級 not_drawn 證實。
- **顏色推定 1,324**：CommandButton 等底色缺存 1,318
  （按鈕面覆寫語意未靜態證實）＋GRAPH palette 3＋TxtWnd/
  TextBox42/Mh3dCalendar 等 3。
- **picture 推定 160**：form icon fit（標題列縮放無靜態證據）；
  MhTool picarr 圖片未抽入 pictures 欄位（抽入將改變分母，
  維持 v38 口徑揭露）。
- **VBX Enabled/Visible 殘餘**：PictureClip/CommonDialog/
  vsInForm/CSFORM/MsgBlaster/SSMenu/VBMsg/Init/VideoSoftAwk/
  CSPict 等 MODEL 無 Visible 槽者 visible=False 推定
  （runtime 不可見）或不適用，維持原分級；MhInvisible/
  VBMailslots 同。
- **邊框推定 3**：TxtWnd（無 VBX 本體）、TextBox Text2
  （prop42 未解）、CSPict BorderEffect。
- **座標／大小未解 3**：MsgBlaster2（無幾何槽）、CGroupBox1
  （幾何槽缺存、預設未定案）。

## VB4 表單維度評估（另列分母，不混算）

`measure_vb4_v39.py`／`measure_vb4_v39.json`：11 支、56 表單、
1,260 實例、visual 1,104、menus 148（v38 基線 decoder 量測；
B 路 v39 已深化 appearance/Font/圖片，整合後須重測，本路
不重複實作）。

| 維度 | 分母 | 證實 | 證實% | 備註 |
|---|---:|---:|---:|---|
| 座標 | 1,104 | 1,098 | 99.46% | 未解 6 |
| 大小 | 1,104 | 1,060 | 96.01% | Line/Shape 零尺寸推定 38 |
| caption | 839 | 793 | 94.52% | 未解 46 |
| 顏色 | 1,160 | 0 | 0% | v38 appearance 未解析 |
| 字型 | 906 | 0 | 0% | v38 font 未解析 |
| 邊框 | 814 | 0 | 0% | v38 appearance 未解析 |
| z-order | 1,104 | 302 | 27.36% | 無重疊證實；記錄序推定 796 |
| picture | 0 | — | — | v38 pictures 未提取 |
| menu | 148 | 142 | 95.95% | 未解 6 |
| 等權（8 維） | — | — | 51.66% | 與 92 支口徑不可混算 |

納入評估結論：VB4 座標/caption/menu 已接近 VB1–VB3 水準；
顏色/字型/邊框/picture 在 v38 基線為未解析（非推定），
B 路整合後應以同鏡像重測再決定是否併入九維度分母。

## 驗證

- synthetic：`test_synthetic_v39.py` **8 PASS / 0 FAIL**
  （含假選單 ff 維持未解、GRAPH36 撤銷）。
- 既有測試（pkg_after 副本，`test_run/`）：`test_decoder.py`
  **254 PASS / ALL PASS**；`test_gui.py` Xvfb **86 PASS /
  0 FAIL**。Windows 真機 GUI 未測。
- diff_rows 全表：controls 17,377=17,377；證據 LOSS 0；
  back_color 未解→證實 8、fore_color 7、color_evidence
  推定→證實 6、border_evidence 5、geometry 未解→推定 4、
  z 推定→證實 1。
- patch 套用驗證：`patch -p1` 套到 pkg_before 副本，雙檔與
  pkg_after 逐位元組相同（`verify_apply/`）。

## Patch 檔

- `patch_decoder.diff`（7,567 B，SHA-256
  `c5e2b8da6670b1f54930d89806cd6cf2b9bbc4d8b942f69746ad4f52d692bb97`）
- `patch_gui.diff`（8,034 B，SHA-256
  `5f5594beaba65fbec64e910aae3ada0e50721eb1b2a5e9d4b23f8112f961c3b4`；
  含上述 GUI 繪製段一處，其餘為共用段同步）
- pkg_after：`vb1_decoder.py` SHA-256 `8bfc739d…f816`，
  `vb1_gui.py` `84d75115…d513d`。

## 未解事項

- 字型缺存預設推定 4,718；CommandButton 底色缺存推定 1,318；
  z-order record_order 推定 3,224；form icon fit 推定 160；
  menu 假選單（裸 ff）推定 4。
- MsgBlaster 無幾何槽、CGroupBox 缺存幾何、TxtWnd prop2、
  TextBox42 DataField、CSPict BorderEffect 語意未解。
- GRAPH Background/Foreground palette enum→顏色對映未解；
  Mh3dCalendar 顏色適用、MhTool picarr 圖片抽取與 GUI
  工具列繪製未做。
- VB4 顏色/字型/邊框/picture 待 B 路整合後同鏡像重測。
- Windows 真機 GUI、IDE 實開未測。
