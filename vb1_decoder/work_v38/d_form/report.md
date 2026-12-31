# VB 解碼器第三十八輪 D 路報告（表單九維度）

日期：2026-12-31。工作區 `work_v38/d_form/`。樣本、runtime、VBX 只靜態分析，絕不執行。未直接改主程式；產出 patch 檔，GUI 段另外標明（見下）。

## 結論先講

- 同分母（92 支、780 表單、14,890 實例、visual 11,984、menus 2,758、pictures 1,428）：
  - 修前基線（現行 v37 整合主程式實測）：等權證實 **88.92%**，pooled **71,590/81,147（88.22%）**。
  - 修後新鏡像：等權證實 **88.99%**，pooled **71,645/81,147（88.29%）**，**+55**。
  - 保守口徑（`MIRROR=v37conservative`，排除本輪文法補齊／誤型修正連帶）：等權 **88.92%**，pooled **71,590/81,147**，逐維度恰重現修前基線。兩口徑並列，不擇高。
- 表單 parse_fail **23 → 0**；控制項 parse_fail **22 → 5**（剩 TextBox prop42 1 例＋假選單 Menu 4 例，皆維持推定／未解，不硬救）。
- 無證實→推定／未解退步（diff_rows 全表比對，LOSS 0）。

### 基線與交辦數字差異（誠實揭露）

交辦現況為 v37 等權 88.93%（保守 88.90%）。本輪以現行整合主程式重收集實測為 88.92%／pooled 71,590，比 v37 D 路修後少 6 pooled 分。差異集中在 SimpleLauncher `NPMForm2` 的 TextBox `Text2`：v37 D 路 pkg_after 中 parse_ok，現行整合基線 parse_fail（`unknown TextBox prop 42 @17`）。查原始串流後判定 v37 該例以 variant `{42:"str"}` 把事件尾段 `ff0c` 當字串長度讀入二進位垃圾、整鏈巧合走完，屬假證實；runtime 屬性表 prop42=DataField、prop41=DataSource，語料 prop42 無真實已存例。本輪**不硬救回**，保守口徑以實測基線 88.92% 為準。此為撤銷假證實，不是整合退步。

## 量化（同分母，逐維度）

| 維度 | 分母 | 修前證實 | 修後證實 | 增量 | 修後推定 | 修後未解 |
|---|---:|---:|---:|---:|---:|---:|
| 座標 | 11,984 | 11,958（99.78%） | 11,966（99.85%） | +8 | 11 | 7 |
| 大小 | 11,984 | 11,958（99.78%） | 11,966（99.85%） | +8 | 11 | 7 |
| caption | 7,742 | 7,742（100%） | 7,742（100%） | 0 | 0 | 0 |
| 顏色 | 12,764 | 11,393（89.26%） | 11,420（89.47%） | +27 | 1,336 | 8 |
| 字型 | 9,456 | 4,737（50.10%） | 4,737（50.10%） | 0 | 4,718 | 1 |
| 邊框 | 11,047 | 11,028（99.83%） | 11,036（99.90%） | +8 | 4 | 7 |
| z-order | 11,984 | 8,754（73.05%） | 8,756（73.06%） | +2 | 3,221 | 7 |
| picture | 1,428 | 1,266（88.66%） | 1,268（88.80%） | +2 | 160 | 0 |
| menu | 2,758 | 2,754（99.85%） | 2,754（99.85%） | 0 | 4 | 0 |
| 合計 pooled | 81,147 | 71,590（88.22%） | 71,645（88.29%） | +55 | — | — |
| 等權證實 | — | 88.92% | 88.99% | +0.07pp | — | — |

保守口徑逐維度與修前相同（見 `measure_conservative.log`）。鏡像本身另有一處修正：`BORDER_STYLE_CLASSES` 補列 Mh3dCalendar（其 BorderStyle28=2 已存證實、舊鏡像漏列）；新鏡像套在修前 rows 會使邊框 +1，保守口徑已排除此項，故保守數字仍恰重現基線。

## 本輪實作（證據分級）

證據來源：隨包 VBX/DLL 的 MODEL＋PROPINFO 靜態解析（`analyze_vbx_bytes`，補上先前 finder 漏失的 CMDIALOG、GS、CSFORM、VBGP、LABSTAT1/3、QPRO 等 MODEL）＋控制項／表單原始串流整鏈試走。推定不計證實。

### 解析器新文法型別（雙檔共用段）

- `f32`：Single。
- `bytearr`：i32 位元組數＋資料（負長度／overrun 拒絕，synthetic 反例驗證）。
- `picarr`：Rows×Cols 張圖串接，每張 i32 長度＋資料。
- `i32pair`：兩 i32。
- `fixed510`：固定 510 bytes 槽位區塊。
- `formscale`：Form ScaleMode25，mode=0 時再讀 18B scale 區塊（ScaleLeft/Top/Width/Height 四 f32＋2B 旗標）。

### 文法補齊／誤型修正（整鏈走完為據）

1. **Form ScaleMode0 scale 區塊**：22 張 ScaleMode0 表單全整鏈走完；另 MapDraw Plotter Form prop96=u8 整鏈走完。表單 parse_fail 23→0，顏色 +23 張表單底色證實、picture +2（controlbox 不繪證實）。
2. **CurTimeCtl**（QPRO.DLL MODEL 19 props）：整鏈走完，BackColor2、geometry、Border14=1 等錨定。
3. **MhInput common-28 = Text**：串流 `1c 05 'Text3'` 定案，整鏈走完；Text28 提取，stored 時 text_source=`prop28-seq`，缺存不判空。common-25 語意仍未解。
4. **vsPrinter 誤型修正**：Index4、Tag11、FontName14、HdrFontName19 改 str/common，FontSize15 改 f32，字型組裝（name+size+bold/italic/underline）。vsPrinter[99] 舊版 props 只有 prop4 垃圾 font tuple 卻 parse_ok，屬假走完；新文法錨定 geometry、Visible=False、Index99。vsPrinter1 字型 Times New Roman 11.0。
5. **VideoSoftAwk**：MODEL 全表，整鏈走完（FS10=',' 等）。無一般幾何槽；現行 scan geometry 仍為垃圾推定，未改採用方式。
6. **MhSpread**：全表；RowHeight30、ColumnWidth31、CellBackColor43、CellForeColor45、CellAlignment74 序列化為 bytearr（i32 長度＋資料），非 MODEL 表面單一 Long/Color。整鏈走完，BorderStyle79=1、Caption85、Icon86 錨定。**bytearr 逐格內容未解碼進 GUI 繪製**，只作整鏈與欄位存在證據。
7. **MHChart**：全表；XScale27/YScale31/LScale39 為 f32（皆 10.0），XLabel30/YLabel38/LLabel42/DataFillColor65 為 bytearr，DataSide66/DataTop67/DataValue68 與 Lbl*71..87 在此樣本為 i32 佔位值序列，以 i32 整鏈走完至 Fill89/Text90/Grid91/Border92/Legend93。**陣列佔位槽語意未解**，只宣稱單一樣本整鏈寬度證據。geometry `[120,120,6135,4455]` 錨定（舊 scan 垃圾 `[19720,17256,24936,29810]` 廢棄）。
8. **MhTool picarr+bytearr**：PictureUp32/PictureDown33 為 Rows×Cols 張圖串接（Style 6 張、Category 7 張），PictureDisabled34 全 len0；StateTool36/ToolEnabled37/Value38/Group39 為 bytearr。整鏈走完，BorderStyle47=1 錨定。**picarr 圖片未抽入 pictures 欄位、未做 GUI 工具列繪製**，picture 維度無增量。
9. **VBMsg fixed510**：MessageList12 後固定 510B=255×u16 槽位（前兩值 22、165，其餘零），MessageCount13=2 吻合，整鏈走完。**固定槽位語意含推定成分**（單一樣本）。
10. **CommonDialog**：全表；prop28 空名 Long 槽實為兩 i32 設計圖示座標。語料 9 例全整鏈走完（原 parse_fail 9 例全解）。nonvisual，不入九維度分母，屬 VBX 完整性。
11. **CSFORM/CSPict 誤型修正**：Single 槽改 f32、BackGroundBrush 改 pic、hInstance 等改 u16。值語意改善，不直接加分；幾何組裝仍未解。
12. **VideoSoftIndexTab BorderWidth47**：MODEL 無 BorderStyle，邊框由 BorderWidth47（default0）與 TabOutlineColor46 決定；納入 bevel 欄位，修正 border_width 後段覆寫。
13. **邊框預設 KeyError 守衛**：類別在 `_FP_BORDER_MAP` 但不在 `_FP_BORDER_DEFAULT`（MhTool、Mh3dCalendar）且槽缺存時維持未解。
14. **字型證據欄修正**：不繪者字型無效應與有無解析字型無關（vsPrinter1 字型新解析後證據欄曾由證實降推定）。font_evidence 推定→證實 232 例，屬證據欄修正；字型維度分母內數字不變（解析字型本已證實／非 text-bearing）。

### GUI 段 patch（另外標明，僅 `patch_gui.diff` 繪製段）

`apply_gui_patch_v38.py` 四處，皆在 `_draw_control`：

- MhInput Text28 繪出（label 改取 text）。
- MhSpread/MHChart/Mh3dCalendar 底色／邊框照解析有效值（舊版寫死白底黑框）。
- VideoSoftIndexTab 外框線寬照 BorderWidth47（0 不畫框）。
- CurTimeCtl 外框照 Border14。

其餘 patch 內容為雙檔共用段（解析器、語意對映、證據欄），decoder 與 GUI 兩份同步；原有雙檔差異（如 `_FP_FONT_PROP` decoder 版另有 Threed11、Input8）保留未動。

### 刻意不做／查證後維持推定

- **字型缺存預設 4,718 推定**：透明 Label 同色候選普查 268 例中 fore 與 form back 同色者 0 例；先前 31 例白字 Label 實際 form back 為 #c0c0c0、fore #ffffff，非同色。v36 已否證 LOGFONT 模板證據，不重提灌分。
- **CommandButton 底色缺存 1,318 推定**：描述子預設 COLOR_WINDOW 與按鈕面灰覆寫語意未靜態證實。
- **form icon fit 162 推定**：全 32×32、decode_ok，但標題列縮放無靜態證據。
- **menu 假選單 4 推定**：`13ffff00`／`13ffff01xxxx` 記錄分類未查清，不判空 caption 證實。
- **TextBox42**：見基線差異段，不硬救。
- form-level 幾何（CSFORM/CSPict/vsInForm/VBAScroll/MsgBlaster/CGroupBox）與 vsInForm、VBAScroll、VideoSoftAwk 的 scan 垃圾幾何未改口徑，列未解。

## 驗證

- synthetic：`test_synthetic_v38.py` **15 PASS / 0 FAIL**（含 bytearr overrun 反例、TextBox42 不假走完、Form scale 非零不誤走）。
- 既有測試（pkg_after 副本，`test_run/`）：`test_decoder.py` **235 PASS / ALL PASS**；`test_gui.py` Xvfb **62 PASS / 0 FAIL**。Windows 真機 GUI 未測。
- diff_rows 全表：controls 17,377=17,377；parse_ok False→True 17 例、True→False 0；證據 LOSS 0。
- analyze（all92）：overflow 260/5,625 → 260/5,627（shown +2 為新錨定文字控制項，溢出數不變）；z 證實 8,754→8,756 與量測一致。
- overflow 模型：shown 5,713、overflow 349（6.11%）前後相同。
- patch 套用驗證：`make_patch_v38.py` 以 `patch -p1` 套到 pkg_before 副本，雙檔與 pkg_after 逐位元組相同。
- 根目錄主程式未動：`vb1_decoder.py` SHA-256 `e9c7d2b1…a706`、`vb1_gui.py` `8a310f8a…bc26`，與 pkg_before 相同。

## Patch 檔

- `patch_decoder.diff`（17,162 B，SHA-256 `ed436b26936eb0256f6d1b83570d7bba7e9e7ac224abe8d526e2a2294faa74c4`）
- `patch_gui.diff`（20,696 B，SHA-256 `2b7bdee13c87fcf612827b47a218d4401efc23a8c25c694a80204fa690134741`；含上述 GUI 繪製段四處，其餘為共用段同步）
- pkg_after：`vb1_decoder.py` SHA-256 `3bb87c3e…3098`，`vb1_gui.py` `6c55efac…024`。

## 未解事項

- 字型缺存預設推定 4,718；CommandButton 底色缺存推定 1,318；z-order record_order 推定 3,221；form icon fit 推定 162；menu 假選單推定 4。
- 座標／大小推定 11、未解 7（CSFORM3、CSPict1、MsgBlaster2、CGroupBox1 幾何組裝未解）；邊框推定 4（TxtWnd 無 VBX 本體／MODEL、TextBox Text2、其餘見量測）；顏色未解 8。
- TextBox42 DataField 型別未證；TxtWnd prop2 語意未解。
- vsInForm／VBAScroll／VideoSoftAwk scan 垃圾幾何未修；CSFORM/CSPict 幾何組裝未解；CGroupBox 缺存幾何不可組裝。
- MhSpread bytearr 逐格內容、MHChart 陣列佔位槽、MhTool picarr 圖片抽取與 GUI 繪製、VBMsg fixed510 固定槽位語意未完全解碼。
- Shape 圓角矩形半徑、Mh3dCalendar 顏色適用等舊未解仍在。
- Windows 真機 GUI、IDE 實開未測。
