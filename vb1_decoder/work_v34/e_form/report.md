# 第三十四輪 E 路報告（表單九維度與預覽品質續攻）

## 結論

- 九維度新鏡像等權證實率 **88.81%**（修前 87.43%，+1.38 個百分點）；
  pooled **71,483/81,147 = 88.09%**（修前 71,121/81,147 = 87.64%，
  證實 +362）。
- 保守口徑（`MIRROR=v33conservative`，排除本輪新子帶與文法補齊
  連帶；GUI magic 真缺陷修正無法以欄位標記排除、保守口徑含該
  修正）等權 **88.19%**、pooled 71,270/81,147 = 87.83%。
  保守口徑比修前 +149 pooled，即 magic 修正效應；新子帶＋文法
  連帶 +213。兩口徑並列不擇高。
- 分母不變：92 支、780 表單、14,890 實例、visual 11,984、
  menus 2,758、pictures 1,428；收集 errors 0。
  註：v33 B 路收錄 0x80 型表單後分母由 v32 的 760 表單增至
  780，等權由 v32 的 88.23% 降至修前 87.43%（新增表單圖片
  payload 缺失為主因，見下）；本輪修後 88.81% 已超過 v32。
- 重疊對 2,305 → **2,249**（analyze 同口徑；祖先/後代 1,209、
  容器包含 407、裝飾包含 152、裝飾重疊 109、透明 Label 102、
  Line/Shape bbox 195、互動候選 60、同矩形疊放 13、非視覺 2）。
  主體仍為設計疊放，不以模型調整壓低。
- 文字溢出 350/5,714 = 6.13% → **349/5,713 = 6.11%**
  （overflow 同模型；CheckBox 155→154，其餘不變，BioBase 81、
  TurboThought 72 為主，設計裁切）。analyze 口徑 261→260。
- 主程式未改（根目錄 SHA-256 與 pkg_before 相同：decoder
  `0e23540f…b985`、gui `ef961aa9…eeca`）、未打包、未上傳；
  樣本/runtime/VBX 只靜態分析，絕未執行。Windows 真機未測。

## 逐維度對照（修前 → 修後新鏡像；保守口徑 pooled 71,270）

| 維度 | 分母 | 修前證實 | 修後證實 | 增量 | 修後推定/未解 |
|---|---|---|---|---|---|
| 座標 | 11,984 | 11,925（99.51%） | 11,949（99.71%） | +24 | 24 / 11 |
| 大小 | 11,984 | 11,925（99.51%） | 11,949（99.71%） | +24 | 24 / 11 |
| caption | 7,742 | 7,740（99.97%） | 7,742（100.00%） | +2 | 0 / 0 |
| 顏色 | 12,764 | 11,345（88.88%） | 11,369（89.07%） | +24 | 1,383 / 12 |
| 字型 | 9,456 | 4,712（49.83%） | 4,736（50.08%） | +24 | 4,718 / 2 |
| 邊框 | 11,047 | 10,994（99.52%） | 11,016（99.72%） | +22 | 20 / 11 |
| z-order | 11,984 | 8,613（71.87%） | 8,704（72.63%） | +91 | 3,269 / 11 |
| picture | 1,428 | 1,113（77.94%） | 1,264（88.52%） | +151 | 163 / 1 |
| menu | 2,758 | 2,754（99.85%） | 2,754（99.85%） | 0 | 4 / 0 |

增量合計 +362（pooled 口徑）。

## 本輪修正（證據與普查）

1. **GUI 表單 magic 0x80 型漏改（真缺陷，picture +89 連帶多維）**：
   v33 B 路 decoder 三處 magic 判斷已收第 4 byte 0x00/0x80 兩型，
   但 GUI `form_preview_data` 仍只收 0x00 型。92 支中 6 支樣本
   20 張 0x80 型表單（BubbleChart 3、Infothek 6、
   WindowsMailManager 4、TurboThought 2、StockQuest 2、
   MapDraw 3）退回報告 fallback：Image 圖片 payload 缺失
   89 例、表單 Icon payload 缺失 12 例（picture 未解 102 例
   主因）、幾何/外觀非串流解析。修正後串流解析走通：
   picture 證實 +89（Image stretch/crop 證實 277→366）、
   caption +2（100%）、字型 +22（not_drawn 478→499、解析字型
   2,313→2,315）、z +13（祖先/後代 2,082→2,101 等）、
   邊框 +22、顏色 +1（保守口徑差異）。截圖
   `shots/infothek_editform.png`：工具列箭頭/勾選/紅叉圖片
   已繪出（修前 payload 缺失不繪）。
2. **0x80 型表單文法補齊（座標/大小各 +24，連帶顏色/字型/z）**：
   - TextBox41 DataSource=str：Infothek Editform 20 例皆
     `'Datacontrol'`、整鏈走完（候選型別試走 str 20/20、
     u8 0/20，probe7）。prop42 DataField 型別仍未證（1 例
     非文字串），不補。
   - CheckBox23 TabStop=bool：runtime propmap 序號，
     BubbleChart 2 例值 0 後接 ff 事件尾段整鏈走完。
   - FileListBox16 ReadOnly=bool：runtime propmap 序號，1 例。
   - GRAPH51 (Help)=u8：Infothek Graphform 1 例值 0 後接
     prop61 i32 整鏈走完。
   連帶：座標/大小推定 48→24、顏色 approx 46→24、
   字型解析 +2（CheckBox 已存字型）、z 文法連帶。
3. **Form Icon ControlBox 不繪（picture +62）**：appearance 新增
   max_button38/min_button39/control_box40 欄位（runtime
   propmap 序號；stored 值全語料僅 0，363/780 表單存
   ControlBox=0；缺存判 None 未解、不假設預設 True）。
   ControlBox=False 已存證實或 BorderStyle=0 已存證實時
   標題列無系統選單圖示，GUI 不繪 Icon（舊版一律繪製，
   62/225 例誤繪），計證實子帶
   `form_icon_controlbox_not_drawn_proven` +62。
   BorderStyle=3（Fixed Dialog）是否恆無圖示無靜態證據，
   不採用（維持推定 163 例中的 bs3 子集）。
4. **z 同色平塗子帶（z +54）**：
   `overlap_flat_same_color_z_irrelevant`：本體與全部重疊
   對象皆證實單色平塗且同色者（空 caption 證實＋BackStyle
   不透明＋BorderStyle 0 證實/預設證實＋底色 stored/預設
   證實的 Label；無圖＋BorderStyle 0 的 PictureBox；
   任一欄推定不入帶），重疊區繪製結果與疊放次序無關。
   普查上界 26 例（v32 rows 代理）→ 實際 +54（含 0x80
   表單串流解析後新增平塗對象與連帶分類移動）。

## 刻意不灌分（查證後維持推定）

- 字型缺存預設（有字 4,718 推定）：runtime 無 font default
  證據、form 字型繼承未證（v26–v32 定案不變）。ListBox/
  Drive/Dir/FileListBox 執行期字形不入無字形帶。
- CommandButton BackColor 缺存 1,318：描述子預設與按鈕面灰
  覆寫語意未靜態證實（WM_CTLCOLOR 路徑本輪未取得證據）。
- Form icon fit 163：ControlBox 缺存（預設推定）與
  BorderStyle=3 子集，Win3.1 標題圖示縮放無靜態證據。
- z 一般重疊 3,269：無顯式 z 欄，記錄序推定。透明 Label
  水平字形帶全覆蓋候選普查 0 例、重疊區全在表單 client
  外 0 例，負結果不實作。
- 座標長尾 24：vsInForm7（MODEL 無幾何槽、表單級框，
  掃描幾何為垃圾值；改表單矩形會使全表單控制項 z 連帶
  降級且繪製子集證據不足，維持推定明標）、MhSpread/
  MHChart 自訂陣列、MhInput prop23、MhTool 圖片陣列、
  vsPrinter/VideoSoftAwk/IndexTab、TxtWnd（無 MODEL）、
  TextBox42 DataField、MhInvisible 錨定不一致等。
- Menu 推定 4：unknown_tail 非空假選單，維持推定。
- 文字溢出主體 BioBase/TurboThought 設計裁切，不以字族
  替代模型調整壓低。

## 驗證

- 合成測試 `synthetic_v34.py`：20 PASS / 0 FAIL（真串流
  TextBox41/CheckBox23 在 decoder+gui 皆 parse_ok；
  ControlBox stored 證實/缺存未解；z 平塗同色證實、異色/
  有字/透明排除；GUI magic 與 icon skip 原始碼檢查）。
- 回歸（pkg_after 副本）：test_decoder 254 PASS / 0 FAIL；
  test_samples 215 PASS、test_gui（Xvfb）86 PASS，FAIL 0。
- `apply_patch_v34e.py` 套用到 pkg_before 副本與 pkg_after
  byte-identical（cmp 驗證）；decoder 共用段 6 處、gui
  共用段 6 處＋GUI 專屬 3 處（magic、icon 繪製）。
- 截圖（Xvfb，非 Windows 真機）：`shots/infothek_editform.png`
  （0x80 型表單工具列圖片已繪、選單列、Visible=False 50 個
  隱藏提示；預覽標頭仍 v33，版號由整合輪更新）。第二張
  ControlBox=False 截圖因解碼逾時未取得，明標。

## 產出

- `patch_decoder.diff`（139 行，相對 v33 主程式）
- `patch_gui.diff`（183 行，相對 v33 主程式；含 GUI 專屬
  magic/icon 修正）
- `apply_patch_v34e.py`、`measure_v34.py`（含 v33 保守鏡像）、
  `collect_v34.py`、`synthetic_v34.py`、`overflow_v34.py`、
  `analyze_v34.py`、`screenshot_v34.py`、probe1–7 與 logs、
  rows/measure/analyze/overflow logs、shots/

## 未解

字型預設、CommandButton 底色、form icon fit（163）、z 一般
重疊（3,269）、座標長尾 24（vsInForm 等，見上）、menu 4；
Windows 真機 GUI 未測、IDE 實開未測（整合輪事項）。
