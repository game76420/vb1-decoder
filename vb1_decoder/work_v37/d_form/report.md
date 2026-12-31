# 第三十七輪 D 路（表單九維度）報告

日期：2026-12-31。工作目錄 `work_v37/d_form/`，基線
`work_v37/backup_v36_decoder.py`／`backup_v36_gui.py`
（SHA-256 decoder `c22411e6…ce44f`、gui `c4739aa9…ab7e`，
與根目錄主程式逐位元組相同；本輪未改根目錄、未打包、
未上傳；樣本／runtime／VBX 只靜態分析、絕不執行）。

## 結論（兩口徑並列，不擇高）

同 92 支分母（780 表單、14,890 實例、visual 11,984、
menus 2,758、pictures 1,428，收集 errors 0）：

| 口徑 | 等權證實 | pooled 證實 |
|---|---|---|
| 修前（v36 重現） | 88.90% | 71,568/81,147（88.20%） |
| 修後新鏡像 | **88.93%** | **71,596/81,147（88.23%）** |
| 修後保守（排除本輪子帶與文法連帶） | 88.90% | 71,568/81,147（88.20%） |

保守口徑恰重現修前數字（逐維度亦逐項相同），證明增量
全部來自本輪證據、無灌分、無證實→推定／未解退步
（diff_rows 全表比對，見 `diff_rows.log`）。推定不計證實。

## 九維度（證實／分母，修前→修後）

| 維度 | 修前 | 修後 | 增量 |
|---|---|---|---|
| 座標 | 11,955/11,984（99.76%） | 11,959（99.79%） | +4 |
| 大小 | 11,955/11,984（99.76%） | 11,959（99.79%） | +4 |
| caption | 7,742/7,742（100%） | 7,742（100%） | 0 |
| 顏色 | 11,391/12,764（89.24%） | 11,394（89.27%） | +3 |
| 字型 | 4,737/9,456（50.10%） | 4,738（50.11%） | +1 |
| 邊框 | 11,020/11,047（99.76%） | 11,029（99.84%） | +9 |
| z-order | 8,748/11,984（73.00%） | 8,755（73.06%） | +7 |
| picture | 1,266/1,428（88.66%） | 1,266（88.66%） | 0 |
| menu | 2,754/2,758（99.85%） | 2,754（99.85%） | 0 |

pooled 增量 +28 = 座標4＋大小4＋顏色3＋字型1＋邊框9＋z7。
重疊對 2,245（analyze 同口徑，修前修後不變）；文字溢出
349/5,713＝6.11%（overflow 同模型，修前修後不變；
交辦提及的「重疊 2062、溢出 3.54%」為整合輪另一口徑，
本路同模型前後對照如上）。

## 增量構成與證據

### 1. VBX 文法補齊／誤型修正（MODEL PROPINFO 靜態證據）

以隨包 VBX 的 MODEL＋PROPINFO 型別表靜態解析
（probe12/12b/13；型別碼 1=str／2=u16／3=i32／4=bool／
5=color／6=enum(u8)／12=pic），修正舊表誤型與缺槽：

- **MhInput**（MHIN200）：全表補齊、幾何 15=common-6
  （舊缺幾何槽，幾何原為亂數）、PassChar23=str、
  FontName8 入字型槽表、common 槽（TabIndex25=u16 等）。
  幾何由亂數修正為 [600,240,1335,255] 錨定值，
  z 由記錄序推定升 ancestor 證實；串流仍卡 prop28
  （型別未證，不猜）未走完。
- **Mh3dCalendar**（MHGCAL）：34–81 型別補齊，
  BevelSizeDate37=u16（舊 u8 誤型致 unknown prop0）、
  Picture35=pic、Year56=u16 等後段。parse_ok False→True，
  座標／大小 +1。
- **IndexTab**（GSV）：BorderWidth47=u16／MultiRow52=bool
  （舊 color 誤型致 unknown prop84，值 3211265／
  1125269247 明顯非顏色）、46/51=color、42/48/49/63=bool、
  43=str、45/59=u8、57/60=i32、62=vsblob11。
  parse_ok→True，座標／大小／顏色 +1。
- **vsPrinter**（GS）：FontUnderline18=bool（舊缺槽）、
  Port67=str（舊 u16 誤指，DPI=71）、ConvInfo89=vsblob11
  （舊 u8）、38/48/50/51/83=u16、41/42=str、
  43–47/52–54=i32、49/84/86/88=u8、74/75/82/85=color、
  15=i32、16/17/21/22/23/26/72/87=bool、20=u16。
  parse_ok→True，座標／大小／顏色／邊框／字型／z
  連帶證實（not_drawn 類）。
- **vsInForm**（GS）：ButtonsLeft45／ButtonsRight46=u8 enum
  （舊 str 誤型致 unknown prop90/102，值 '/'／'2' 明顯
  誤讀）、FrameButtons54=bool。2 例 parse_ok→True
  （共 7 例全走完），字型 conf 推定→證實 2 例。
- **Variant 整鏈守衛**（僅整鏈走完才採，不入主表）：
  TextBox {42:str}（DataField，41 DataSource=str 已定案、
  42 型別未證）、Timer {5:u8/u16/i32/str}。
  各 1 例 parse_ok→True（SimpleLauncher Text2、
  GAPS Timer1），TextBox 連帶座標／大小／顏色／邊框／
  字型／z 證實。
- **VBMsg 零填充尾段**：`_fp_parse_props_once` 已有 props
  且餘段全零（或零＋ff 尾）計走完，**僅限 VBMsg 類**
  （通用零尾實測會誤走 MhThreed ff 尾、使既有測試
  caption 未解判定翻轉，已收窄並回歸通過）。
  語料 VBMsg1 尾段非此型，仍 parse_fail，明標未解。

parse_ok False→True 共 **7 例**（Timer、TextBox、
vsPrinter、vsInForm×2、IndexTab、Mh3dCalendar）；
座標推定 22→18、未解 7 不變（CSFORM 3／CSPict 1／
MsgBlaster 2／CGroupBox 1，幾何組裝證據不足不動）。

### 2. z-order v37 子帶 `overlap_v37_z_irrelevant`（+4）

新 helper `_fp_flat_paint_color_at_v37`（平塗區判定：
PictureBox 圖外平塗、Label 不透明字形矩形外、Frame
字形右側、SSPanel 九宮格字形矩形外且 FloodType=0、
SSCommand 面色 #c0c0c0、Check/Option 方框＋字形外、
TextBox 單行字形外；字形界 1.2em/字元×1.5em 帶、
欄位全證實才入）＋`_fp_painted_subset_disjoint_v37`
（SSCheck/SSOption 方框＋字形子集、SSFrame 內部子集）；
逐重疊對象組合判定（ancestor／nothing／舊子集／
v37 子集／v37 同色平塗混合皆可）。命中 4 例：
SSOption 1、OptionButton 2、PictureBox 1。
z 推定 3,229→3,222（另 not_drawn +2、ancestor +1
為文法連帶；1 例 no_overlap→ancestor 為分布移動，
MhInput 幾何修正後父 MhSpread 判定改類，總數不變）。

### 3. 邊框子帶 `border_vsinform_frame_stored_proven`（+7）

vsInForm FrameWidth28＋FrameColor29 已存且 parse_ok
（7/7 例）→邊框證實。邊框推定 20→11（另文法連帶
not_drawn／default +2）。

### 4. 字型子帶 `font_same_color_invisible_proven`（語料 +0）

Label 不透明（BackStyle=1）且 fore==back 皆證實／
預設證實、caption 非空、無解析字型→字型無效應證實。
語料候選 10 例（WinCraps cscreen）全已由
font_not_drawn_irrelevant 證實，子帶實際增量 0，
誠實明標；合成測試含反例（透明同色排除）通過。
字型 +1 來自 vsPrinter 文法連帶 not_drawn。
字型缺存預設推定 4,718→4,717 維持推定
（v36 已否證 LOGFONT 模板證據，不重提）。

### 刻意不做（證據不足，明標未解／推定）

- CommandButton 底色缺存推定 1,318：runtime 按鈕面
  覆寫語意未靜態證實，維持推定；CB 面色平塗 z 子帶
  模擬無增益且證據較弱，不做。
- form icon fit 推定 162、menu 假選單推定 4
  （caption None）：證據不足不動。
- CommonDialog 文法：MODEL 定位到（pprops 38 項）但
  串流 pid 對映存疑且非視覺不入分母，不動。
- MhSpread／MHChart／VideoSoftAwk／CurTimeCtl／MhTool
  陣列圖：無隨包 VBX MODEL 或證據不足，不動。
- Shape 圓角矩形半徑、CSFORM/CSPict 幾何組裝、
  Mh3dCalendar 顏色適用（面板覆寫疑慮）：不動。
- 剩餘 parse_fail 8 例：MhSpread、MhInput（prop28）、
  MHChart、VideoSoftAwk、CurTimeCtl、MhTool×2、VBMsg。

## 驗證

- 合成測試 `synthetic_v37.py`：46 PASS／0 FAIL
  （decoder＋gui 雙份，含反例：推定欄位排除、透明
  同色排除、parse_fail 排除、非零尾段不走完）。
- `test_decoder.py`（pkg_after 副本，路徑調整不入
  patch）：**254 PASS／0 FAIL**（與修前基線相同；
  過程中零尾通用版曾致 1 FAIL，收窄 VBMsg 後修復）。
- `test_gui.py`（Xvfb）：**86 PASS／0 FAIL**。
- apply 驗證：`apply_patch_v37d.py pkg_before verify_pkg`
  與 pkg_after 逐位元組相同（cmp OK，16 處編輯/支，
  錨點 assert 恰命中一次，decoder/gui 雙份同步）。
- 修後 pkg_after SHA-256：decoder
  `8826d40a…f2184`、gui `7945bbb3…e20f`（零尾收窄前
  雜湊已作廢，以此為準；最終收集以此版重跑確認）。
- 根目錄主程式 SHA 未變（見首段）；Windows 真機
  GUI 未測，明標。

## 產出清單（work_v37/d_form/）

- `patch_decoder.diff`／`patch_gui.diff`（各 465 行，
  相對 backup_v36；diff 檔頭為 pkg_before/pkg_after
  路徑，整合時請調整標籤或用 apply 腳本）
- `apply_patch_v37d.py`（可重現套用）、`pkg_before/`、
  `pkg_after/`、`verify_pkg/`
- 量測：`collect_v37.py`、`measure_v37.py`（含保守
  口徑 CONS_V37）、`rows_before.pkl`、`rows_after.pkl`、
  `measure_before.log/json`、`measure_after.log/json`、
  `measure_after_cons.log/json`、`collect_before/after.log`
- 分析：`diff_rows_v37.py/log`、`analyze_v37.py`、
  `analyze_after.log/json`、`overflow_v37.py`、
  `overflow_before/after.log`
- 探針：`probe1–18_v37.py` 與對應 `.log`
  （probe12b 長尾 MODEL、probe13 PROPINFO 型別表、
  probe9 模擬增益、probe16 字型同色未計原因、
  probe18 z band 明細）
- 測試：`synthetic_v37.py/log`、`test_decoder.log`、
  `test_decoder_before.log`、`test_gui.log`
- 本報告 `report.md`
