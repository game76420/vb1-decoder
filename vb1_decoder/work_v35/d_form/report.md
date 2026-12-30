# 第三十五輪 D 路報告（表單九維度殘項）

## 結論

- 九維度新鏡像等權證實率 **88.88%**（修前 88.81%，+0.07 個百分點）；
  pooled **71,544/81,147 = 88.17%**（修前 71,483/81,147 = 88.09%，
  證實 +61）。分母不變：92 支、780 表單、14,890 實例、
  visual 11,984、menus 2,758、pictures 1,428；收集 errors 0。
- 保守口徑（`MIRROR=v34conservative`，排除本輪新子帶與
  Form48/Data 文法連帶）等權 **88.83%**、pooled
  71,497/81,147 = 88.11%。保守口徑比修前 +14 pooled：
  Line 端點錨定覆寫（coord/size 各 +1）、錨定救援連帶
  （z 祖先/無重疊分類移動 +11、picture +1）無法以欄位
  標記排除、含於保守口徑，明標不擇高。兩口徑並列。
- 重疊對 2,249 → **2,247**（analyze 同口徑；Line bbox
  195→193，其餘分類不變）。文字溢出 349/5,713 = 6.11%
  不變（overflow 同模型）。
- 主程式未改（根目錄 SHA-256 與 pkg_before 相同：decoder
  `1239653e…a51c2`、gui `45d421b4…7049`）、未打包、未上傳；
  樣本/runtime/VBX 只靜態分析，絕未執行。Windows 真機未測。

## 逐維度對照（修前 → 修後新鏡像）

| 維度 | 分母 | 修前證實 | 修後證實 | 增量 | 修後推定/未解 |
|---|---|---|---|---|---|
| 座標 | 11,984 | 11,949（99.71%） | 11,954（99.75%） | +5 | 22 / 8 |
| 大小 | 11,984 | 11,949（99.71%） | 11,954（99.75%） | +5 | 22 / 8 |
| caption | 7,742 | 7,742（100.00%） | 7,742（100.00%） | 0 | 0 / 0 |
| 顏色 | 12,764 | 11,369（89.07%） | 11,391（89.24%） | +22 | 1,364 / 9 |
| 字型 | 9,456 | 4,736（50.08%） | 4,737（50.10%） | +1 | 4,718 / 1 |
| 邊框 | 11,047 | 11,016（99.72%） | 11,020（99.76%） | +4 | 19 / 8 |
| z-order | 11,984 | 8,704（72.63%） | 8,726（72.81%） | +22 | 3,250 / 8 |
| picture | 1,428 | 1,264（88.52%） | 1,266（88.66%） | +2 | 162 / 0 |
| menu | 2,758 | 2,754（99.85%） | 2,754（99.85%） | 0 | 4 / 0 |

增量合計 +61（pooled 口徑）。

## 本輪修正（證據與普查）

1. **Form prop48 MDIChild=bool（顏色 +18 連帶 picture +1）**：
   VB2/VB3 Form propmap 序號 48；92 支含 prop48 表單值 255、
   整鏈走完至 ff 尾段（u16/i32/str 試走失敗或值不合理，
   probe8）。舊漏型使 0x80 型等表單 appearance parse_fail，
   BackColor prop3 已存值漏讀（form approx 30→10、已存證實
   424→437、預設證實 314→319）；ControlBox 已存 0 連帶
   證實使 form icon 不繪 +1（62→63）。
2. **Data 類別碼 0x25（座標/大小/顏色/邊框/z 各 +1）**：
   Infothek Editform Datacontrol 串流 `25 ff02 geom8` 後
   prop7/18/19/22/23/24 u8、25 Caption str 'Data'、27 u16，
   整鏈走完且與 VB3 runtime Data propmap 吻合（probe4）。
   補類別碼、幾何 prop2、槽位型別、Caption25、Back/Fore
   Color28/29 對映。Visible=False 已存證實，clean 不繪。
3. **錨定幾何救援放寬 + finish 保留（座標/大小各 +3 連帶
   顏色 +2、字型 +1、邊框 +2、z 連帶、picture +1）**：
   掃描合理性 left/top ≥ -3000 為假候選過濾、非證據門檻；
   文法走完+pid 唯一+尺寸正值的已存幾何即使停放左側
   -7320 仍是還原值（MDIChild/Frame/PictureBox 各 1 例，
   舊判無幾何）。GUI `_fp_finish_control` 同步保留錨定
   證實幾何（舊版救援採用後在此被丟棄）；預覽裁切遮罩
   範圍加大（巨大 Frame 溢出舊遮罩，截圖親看修正）。
4. **Line 端點錨定覆寫（座標/大小各 +1）**：TurboThought
   LineWWW[5] 掃描 X2 誤取 512、錨定 props3-6 =
   670/0/670/840 整鏈走完，真缺陷修正。
5. **錯位掃描採用錨定（MhInvisible 1 例，分級維持推定）**：
   掃描值前三 = 錨定值後三（marker 落幾何 span 內錯一欄）
   時採用錨定值 [1032,564,480,684]（舊 [564,480,684,1036]）。
6. **z 內部平塗子帶（z +7）**：
   `overlap_flat_interior_same_color_z_irrelevant`：本體與
   全部重疊對象在各自重疊區皆證實單色且同色者（Label/
   PictureBox BorderStyle1 內縮、Shape 矩形實心填色、
   TextBox 空 Text、Frame/SSPanel 空 caption 內縮、
   CheckBox/OptionButton 字形盒右側、CommandButton 空
   caption 底色已存證實內縮；任一欄推定不入帶），
   重疊區繪製結果與疊放次序無關。
7. **ControlBox/MaxButton/MinButton 描述子預設（外觀正確性，
   picture 不晉級）**：三者描述子 default=-1（VBRUN100/200/
   300 靜態探針一致、Form 陣列鄰居指紋，probe5），缺存且
   文法走完判 True 預設證實（同 Visible/Enabled v25 標準）。
   Icon fit 縮放仍推定 162 例，不因 ControlBox 證實灌分。

## 刻意不灌分（查證後維持推定）

- 字型缺存預設（有字 4,718 推定）：FontName/FontSize 無
  描述子預設（probe5 三版皆無），runtime 無 font default
  證據，維持 v26–v34 定案。
- CommandButton BackColor 缺存 1,318：描述子預設為共通
  0x80000005、按鈕面灰覆寫語意未靜態證實，維持推定。
- Form icon fit 162：ControlBox 預設已證實但標題圖示
  32→16 縮放無靜態證據，維持推定。
- z 一般重疊 3,250：無顯式 z 欄，記錄序推定。
- 座標長尾 22 推定 + 8 未解：vsInForm7、MhSpread/MHChart/
  MhInput 自訂陣列、TextBox42 DataField（1 例串流
  `2a ff0c` 尾段型別未證，probe4）、TxtWnd prop2、
  CSFORM/CSPict/MsgBlaster/Mh3dCalendar/CGroupBox 無幾何等。
- Menu 推定 4：unknown_tail 非空假選單，維持推定。
- 顏色 approx 23 + form approx 10：vsInForm/GRAPH/MhTool
  等文法未走完或無顏色槽未證；邊框 approx 19 同源。

## 驗證

- 合成測試 `synthetic_v35.py`：21 PASS / 0 FAIL（Data 真
  串流、Form48 整鏈、ControlBox 預設/已存、Line 端點、
  Frame 救援、MhInvisible 錯位、z 內部平塗證實/異色/
  有字排除；decoder+gui 雙份）。
- 回歸（pkg_after 副本）：test_decoder 254 PASS / 0 FAIL；
  test_samples 215 PASS、test_gui（Xvfb）86 PASS，FAIL 0。
- `apply_patch_v35d.py` 套用到 pkg_before 副本與 pkg_after
  byte-identical（cmp 驗證）；共用段 16 處、GUI 專屬
  2 處（finish 保留、裁切遮罩）。
- 截圖（Xvfb，非 Windows 真機，逐張分開已親看）：
  `shots/infothek_editform_v35.png`（表單底色 #c0c0c0 已繪、
  工具列圖片、Visible=False 51 個隱含 Data）、
  `shots/turbothought_formlout_v35.png`（巨大 Frame 裁切
  於表單 client 內、無溢出）。預覽標頭仍 v34，版號由
  整合輪更新。

## 產出

- `patch_decoder.diff`（311 行）、`patch_gui.diff`（352 行，
  相對 v34 主程式；含 GUI 專屬 finish/遮罩修正）
- `apply_patch_v35d.py`、`measure_v35.py`（含 v34 保守鏡像）、
  `collect_v35.py`、`synthetic_v35.py`、`overflow_v35.py`、
  `analyze_v35.py`、`screenshot_v35.py`、probe1–8 與 logs、
  rows/measure/analyze/overflow logs、shots/、
  `backup_v34_decoder.py`、`backup_v34_gui.py`

## 未解

字型預設、CommandButton 底色、form icon fit（162）、
z 一般重疊（3,250）、座標長尾 22+8（vsInForm 等，見上）、
menu 4；Windows 真機 GUI 未測、IDE 實開未測（整合輪事項）。
