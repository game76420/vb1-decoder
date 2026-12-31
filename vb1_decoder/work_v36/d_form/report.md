# 第三十六輪 D 路報告：表單九維度

日期：2026-12-31。工作目錄 `work_v36/d_form/`；主程式
`vb1_decoder.py`/`vb1_gui.py` 未改（SHA-256 與 pkg_before
相同，見驗證段）。樣本/runtime/VBX 只靜態分析，絕不執行。

## 結論

九維度等權證實 **88.88% → 88.90%**（新鏡像）；保守口徑
（`MIRROR=v35conservative`，排除本輪新子帶與文法連帶）
**88.88%**，與修前逐維度重現（僅座標推定/未解分布移動
1 例，見下）。兩口徑並列不擇高。pooled 證實
71,544/81,147（88.17%）→ **71,568/81,147（88.20%）**，
保守口徑 71,544/81,147（88.17%）。分母不變：92 支、
780 表單、14,890 實例、visual 11,984、menus 2,758、
pictures 1,428，收集 errors 0。

增量構成（+24 pooled）：z-order +22（新子帶裁切/對齊/
橢圓角 17、有字平塗 2、文法連帶 ancestor 3）、座標 +1、
大小 +1（MhInvisible 幾何 pid 唯一化）。其餘維度證實數
不變；文法走完新增 9 例（CSFORM 3、vsInForm 5、
CSPict 1），字型欄位推定→證實 5 例（未跨維度門檻）。

## 九維度量化（證實/分母，推定/未解）

| 維度 | 修前 | 修後（新鏡像） | 保守口徑 |
|---|---|---|---|
| 座標 | 11,954/11,984（99.75%，推定22/未解8） | **11,955**（99.76%，推定22/未解7） | 11,954（推定23/未解7） |
| 大小 | 同座標 | **11,955**（99.76%，推定22/未解7） | 11,954（推定23/未解7） |
| caption | 7,742/7,742（100%） | 7,742（100%） | 7,742 |
| 顏色 | 11,391/12,764（89.24%，推定1,364/未解9） | 11,391（89.24%，推定1,365/未解8） | 11,391 |
| 字型 | 4,737/9,456（50.10%，推定4,718/未解1） | 4,737（50.10%，推定4,718/未解1） | 4,737 |
| 邊框 | 11,020/11,047（99.76%，推定19/未解8） | 11,020（99.76%，推定20/未解7） | 11,020 |
| z-order | 8,726/11,984（72.81%，推定3,250/未解8） | **8,748**（73.00%，推定3,229/未解7） | 8,726（72.81%） |
| picture | 1,266/1,428（88.66%，推定162） | 1,266（88.66%，推定162） | 1,266 |
| menu | 2,754/2,758（99.85%，推定4） | 2,754（99.85%，推定4） | 2,754 |
| **等權** | **88.88%** | **88.90%** | **88.88%** |
| pooled | 71,544/81,147（88.17%） | **71,568/81,147（88.20%）** | 71,544/81,147（88.17%） |

保守口徑座標推定 23/未解 7（修前 22/8）：Mh3dCalendar
幾何由無幾何未解變錨定推定，屬真缺陷修正的分布移動，
無法以欄位標記排除，明標於此；證實數與等權/pooled
皆與修前一致。

同口徑對照：重疊對 2,247 → 2,245（analyze_v36）；
文字溢出 349/5,713 = 6.11% 不變（overflow_v36）。

## 本輪修正（證據與普查）

全部改動在共用 `_fp_` 段，`apply_patch_v36d.py` 同步套
`vb1_decoder.py` 與 `vb1_gui.py`（20 處編輯/支，錨點
逐處 assert 恰命中一次；GUI 呼叫端變數名不同，1 處
per-file）。patch 檔：`patch_decoder.diff` 套
`vb1_decoder.py`、`patch_gui.diff` 套 `vb1_gui.py`
（各 463 行）。

### 1. 長尾 VBX 文法補齊（MODEL pprops 靜態解析，probe10/11）

- 幾何槽（common-6 合併 geom8）：MhTool 3、VBMsg 2、
  VideoSoftIndexTab 2、vsPrinter 5、Mh3dCalendar 15。
  連帶型別/對映：MhTool BackColor40/FillColor41/
  Caption48/BorderStyle47（邊框對映，預設未定案不入
  預設表）/Icon49/PictureUp-Down-Disabled 32-34 等；
  IndexTab Tag11/Caption12/FrontTabColor27 等；
  vsPrinter FontName14/HdrFontName19（font 型別，
  `_FP_FONT_PROP` 補 14）；Mh3dCalendar BackColor2/
  Caption3/FontName9（`_FP_FONT_PROP` 補）/ForeColor13/
  BorderStyle28 等；VBMsg (About)9/MessageTypes11/
  MessageList12。
  實測：五類幾何皆錨定同意，但串流後段仍有未走完處
  （MhTool PictureUp 陣列圖、VBMsg 尾端零填充、
  vsPrinter/IndexTab/Mh3dCalendar 後段槽），座標維持
  推定不灌分；Mh3dCalendar 由未解→推定，z 連帶 +1。
- MhInvisible 幾何 pid 唯一化：MHIV200.VBX MODEL
  pprops 證實 pid4=common-21（Parent）、pid5=common-6
  （Left），舊表 pid4 誤列 geom8 形成雙 pid 歧義；
  覆寫 pid4=u16。ICICLE 1 例座標/大小推定→證實（+2）。
- vsInForm 錯位修正：GSV.VBX MODEL 證實 OnTop16、
  FrameWidth28=u16、FrameColor29/FrameColorInactive30
  =color（舊 i32 誤型使 0xc0 色位元組錯位成 unknown
  prop192）、Min/MaxWidth-Height 31-34=i32、
  CapMultiLine40/CapStyle41/CapAlign42/CapColor43-44/
  ButtonsLeft-Right 45-46/PictLeft-Right 47-52。
  QDialer 7 例中 5 例整鏈走完（parse_ok False→True）；
  幾何仍為 i32 分開槽（common-37/38），座標維持推定。
- CSFORM/CSPict：Left/Top common-37/38=i32 及後續槽
  （ScrollBars、Large/SmallChange、VirtualWidth/Height
  等；值為 Single 位元組，型別表無 single 以 i32 走鏈，
  明標）。CSFORM 3 例、CSPict 1 例整鏈走完；幾何組裝
  計法未定案，座標維持未解不硬湊。
- Form32 AutoRedraw=bool（runtime Form propmap 序號）。
- GRAPH Background36=color（GRAPH.VBX MODEL 名表）。
  Foreground51 與 v34 定案 (Help)=u8 衝突：試改 color
  使 Graphcontrol 整鏈中斷（parse_ok True→False，
  五維度各 -1），已還原維持 u8，明標否證。

### 2. z-order 新子帶（保守口徑可排除）

- `overlap_painted_subset_disjoint_v36_z_irrelevant`
  （+17）：重疊區全在表單 client 外或父容器矩形外
  （裁切不繪）、透明 Label 對齊水平界外（已存字型
  證實、單行、WordWrap=False 證實/預設證實、字寬
  1.2em/字元保守上界、依 Alignment 判定）、Shape
  橢圓/圓透明填色角落（最近點橢圓方程 >1.05）。
  `_fp_painted_subset_disjoint` 回傳碼 4 標記；
  `_fp_zorder_evidence(controls, form_geom)` 新增表單
  幾何參數（VB1 路徑傳 `geometry`、VB2/3 路徑傳
  `form_geom`，decoder/gui 各兩處呼叫端）。
- `overlap_flat_interior_v36_same_color_z_irrelevant`
  （+2）：`_fp_flat_paint_color_at(ctl, inter, ext=True)`
  有字控制項重疊區避開字形帶的平塗（Label/Frame/
  SSPanel/CheckBox/OptionButton/TextBox/CommandButton，
  字形帶 1.5em 保守上界、欄位全證實才入帶）與 Shape
  橢圓/圓 FillStyle0 實心內部（四角在內縮橢圓內）。

### 3. 查證後否證/刻意不灌分

- 字型缺存預設（推定 4,718）：VBRUN100/200/300 資料段
  LOGFONT 模板（lfFaceName="System"）經反組譯證實
  複製後被字型物件欄位覆寫 height/weight/face 等，
  不是預設字型證據；已存字型分布亦顯示序列化非單純
  等值省略。維持推定（probe3-6,9）。
- 字型同色不可見：細查多為透明 Label 白字在彩色底上
  可見，不成立，捨棄（probe2,7）。
- CommandButton BackColor 缺存（推定 1,318）：runtime
  按鈕面覆寫語意未靜態證實，維持推定。
- form icon fit（推定 162）、menu 假選單 4、MsgBlaster
  2（無幾何屬性、runtime 不可見，分母口徑不改）：
  維持歷輪定案。
- TextBox42 DataField=str：整鏈未走完，型別未證，
  不補（維持推定）。

## 驗證

- 合成測試 `synthetic_v36.py`：37 PASS / 0 FAIL
  （decoder+gui 雙份：文法型別表、裁切/對齊/橢圓角
  子集含推定欄位反例、有字平塗含帶內/無 ext 反例）。
- 回歸（pkg_after 副本，測試檔路徑調整不入 patch）：
  test_decoder 254 PASS、test_samples 215 PASS、
  test_gui（Xvfb）86 PASS，FAIL 0，與 v35 基線相同。
- apply 驗證：`apply_patch_v36d.py pkg_before verify_pkg`
  產出與 pkg_after 逐位元組相同（cmp 通過）。
- rows 差異（diff_rows_v36.py）：證據分級無任何
  證實→推定/未解退步；parse_ok False→True 9 例；
  z 推定→證實 22 例（v36 子集 17、v36 平塗 2、
  ancestor 3）；幾何推定→證實 1、未解→推定 1。
- 截圖（Xvfb，非真機；預覽標頭版號仍 v35，版號由
  整合輪更新）：逐張親看，畫面正常無崩潰——
  `shots/typefacial_typeface.png`（Typeface，MhTool
  工具列在右緣）、`shots/qdialer.png`（QDialer，
  IndexTab A|B|…|all 標籤列可見）、
  `shots/ves_score_book.png`（Score_Book，Mh3dCalendar
  月曆格右上）、`shots/icicle.png`（Icicle 綠桌布）。
- 主程式未改：`vb1_decoder.py` SHA-256
  `278348c7…ef320`、`vb1_gui.py` `4780f086…3c91`，
  與 pkg_before 相同。pkg_after SHA-256：
  decoder `a8bd6ba5…791f`、gui `129dd731…d657`。
- Windows 真機 GUI 未測（歷輪慣例，明標）；未打包、
  未上傳。

## 產出清單（皆在 work_v36/d_form/）

- `apply_patch_v36d.py`：patch 套用器（共用段套兩支）。
- `patch_decoder.diff`（套 vb1_decoder.py）、
  `patch_gui.diff`（套 vb1_gui.py）。
- `pkg_before/`（v35 主程式副本）、`pkg_after/`（套用後）。
- `report.md`（本檔）。
- 量化：`collect_v36.py`/`measure_v36.py`（含
  `MIRROR=v35conservative` 保守口徑）、
  `rows_before.pkl`/`rows_after.pkl`、
  `measure_before.log`/`measure_after.log`/
  `measure_after_cons.log`（+ .json）、
  `analyze_after.log`、`overflow_after.log`、
  `diff_rows_v36.py`/`diff_rows.log`。
- 探針：`probe1-13_v36.py` + `.log`（字型模板否證、
  MODEL 解析、z 候選模擬）、`probe12b_after.py/.log`
  （目標樣本整鏈驗證）。
- 驗證：`synthetic_v36.py/.log`、`test_decoder.log`、
  `test_samples.log`、`test_gui.log`、`shots/`（4 張）。

## 未解

- 字型缺存預設 4,718、z 記錄序 3,229、CommandButton
  底色 1,318、picture icon fit 162：證據不足，維持
  推定（見否證段）。
- 座標推定 22：vsInForm 7（i32 分開槽幾何組裝未定案）、
  MhTool 2（PictureUp 陣列圖格式）、VBMsg 1（尾端零
  填充）、IndexTab 1、vsPrinter 2（[99] 內嵌 blob）、
  Mh3dCalendar 1（後段槽）、TxtWnd/MhSpread/MHChart/
  VideoSoftAwk/CurTimeCtl/VBAScroll/CGroupBox 等長尾。
- 座標未解 7：CSFORM 3、CSPict 1（整鏈已走完，幾何
  組裝計法未定案）、MsgBlaster 2、CGroupBox 1。
- menu 推定 4（unknown_tail 假選單，歷輪定案）。
